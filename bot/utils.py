import os
from groq import AsyncGroq

from user.models import User
from transcription.models import Scenario, Session, SessionStatus

client = AsyncGroq(api_key=os.environ.get("AI_API_KEY"))


async def get_or_create_user(telegram_id: int, username: str, first_name: str, last_name: str = None):
    user, _ = await User.objects.aget_or_create(
        telegram_id=telegram_id,
        defaults={
            "first_name": first_name,
            "last_name": last_name,
            "username": username
        }
    )
    return user


async def get_active_scenarios():
    return [s async for s in Scenario.objects.filter(is_active=True)]


async def create_session(user, scenario_id: int):
    scenario = await Scenario.objects.aget(id=scenario_id)
    session = await Session.objects.acreate(
        user=user,
        scenario=scenario,
        status=SessionStatus.PENDING
    )
    session.scenario = scenario  # select_related o'rniga manually set - aget dan keyin
    return session


async def speech_to_text(file_path: str) -> str | None:
    try:
        with open(file_path, "rb") as audio_file:
            transcription = await client.audio.transcriptions.create(
                file=audio_file,
                model="whisper-large-v3",
                response_format="text"
            )
        return transcription
    except Exception as e:
        print(f"Groq STT xatosi: {e}")
        return None


async def get_ai_response(messages_history: list, system_prompt: str) -> str:
    full_messages = [
        {
            "role": "system",
            "content": f"{system_prompt}\n\nIMPORTANT: Stay in character. Speak only English."
        }
    ] + messages_history

    try:
        completion = await client.chat.completions.create(
            messages=full_messages,
            model="llama-3.1-8b-instant",
            temperature=0.7,
        )
        return completion.choices[0].message.content
    except Exception as e:
        print(f"AI xatosi: {e}")
        return "I'm sorry, I'm having trouble connecting right now. Can you repeat that?"