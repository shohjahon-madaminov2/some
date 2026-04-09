import os
from aiogram import types, Router
from aiogram.filters import Command
# from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

from bot.utils import get_or_create_user

commands_router = Router()


@commands_router.message(Command("start"))
async def cmd_start(message: types.Message):
    await get_or_create_user(
        telegram_id=message.from_user.id,
        username=message.from_user.username,
        first_name=message.from_user.first_name,
        last_name=message.from_user.last_name
    )
    # webapp_url = os.environ.get("WEBAPP_URL")

    # keyboard = InlineKeyboardMarkup(inline_keyboard=[[
    #     InlineKeyboardButton(
    #         text="🚀 Mashqni boshlash",
    #         # web_app=WebAppInfo(url=webapp_url)
    #     )
    # ]])

    await message.answer(
        "Xush kelibsiz! 👋\n\nIngliz tilingizni real vaziyatlarda mashq qiling.",
        # reply_markup=keyboard
    )
    print('ishladi')