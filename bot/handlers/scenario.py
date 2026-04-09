from aiogram import Router, F, types

from bot.utils import get_or_create_user, create_session
from bot.keyboards.inline import start_session_keyboard

scenario_router = Router()


@scenario_router.callback_query(F.data.startswith("select_"))
async def show_scenario_info(callback: types.CallbackQuery):
    scenario_id = int(callback.data.split("_")[1])

    user = await get_or_create_user(
        telegram_id=callback.from_user.id,
        username=callback.from_user.username,
        full_name=callback.from_user.full_name
    )

    session = await create_session(user, scenario_id)

    text = (
        f"📍 **Ssenariy:** {session.scenario.title}\n\n"
        f"📝 **Vazifa:** {session.scenario.description}\n\n"
        "Tayyor bo'lsangiz, 'Boshladik' tugmasini bosing va muloqotni ingliz tilida boshlang!"
    )

    await callback.message.edit_text(
        text,
        reply_markup=start_session_keyboard(session.id),
        parse_mode="Markdown"
    )