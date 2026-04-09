from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

from transcription.models import Scenario


def scenarios_keyboard(scenarios: list[Scenario]):
    builder = InlineKeyboardBuilder()
    for s in scenarios:
        builder.row(
            InlineKeyboardButton(text=f"🎭 {s.title}", callback_data=f"select_{s.id}")
        )
    return builder.as_markup()


def start_session_keyboard(session_id: int):
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="Boshladik! 🚀", callback_data=f"start_{session_id}")
    )
    return builder.as_markup()