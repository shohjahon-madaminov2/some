import os
from aiogram import Bot, types, Router, F

from transcription.models.messages import Message, VoiceMessage
from transcription.models.sessions import Session, SessionStatus
from bot.utils import get_or_create_user, speech_to_text, get_ai_response

voices_router = Router()


@voices_router.message(F.voice)
async def voice_handler(message: types.Message, bot: Bot):
    user = await get_or_create_user(
        telegram_id=message.from_user.id,
        username=message.from_user.username,
        full_name=message.from_user.full_name
    )

    session = await Session.objects.filter(
        user=user,
        status=SessionStatus.ACTIVE
    ).select_related("scenario").alast()

    if not session:
        await message.answer("Suhbatni boshlash uchun avval ssenariy tanlang: /start")
        return

    voice = message.voice
    file_info = await bot.get_file(voice.file_id)

    os.makedirs("media/voices", exist_ok=True)
    file_path = f"media/voices/{voice.file_id}.ogg"
    await bot.download_file(file_info.file_path, file_path)

    try:
        recognized_text = await speech_to_text(file_path)
        if not recognized_text:
            await message.answer("Ovozingizni tushunishda xatolik. Qaytadan urinib ko'ring.")
            return
        await message.answer(f"Siz: {recognized_text}")
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)

    await VoiceMessage.objects.acreate(
        user=user,
        username=message.from_user.username,
        voice_file_id=voice.file_id,
        text=recognized_text
    )

    await Message.objects.acreate(
        session=session,
        role="user",
        text=recognized_text
    )

    db_messages = [
        m async for m in Message.objects.filter(
            session=session
        ).order_by("-created_at")[:6]
    ]
    history = [
        {"role": m.role, "content": m.text}
        for m in reversed(db_messages)
    ]

    ai_response_text = await get_ai_response(history, session.scenario.system_prompt)

    await Message.objects.acreate(
        session=session,
        role="assistant",
        text=ai_response_text
    )

    await message.answer(f"🤖: {ai_response_text}")