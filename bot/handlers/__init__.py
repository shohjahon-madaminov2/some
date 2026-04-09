from aiogram import Router

from bot.handlers.commands import commands_router
from bot.handlers.voices import voices_router
from bot.handlers.scenario import scenario_router

def get_handlers_router() -> Router:
    main_router = Router()

    main_router.include_router(voices_router)
    main_router.include_router(commands_router)
    main_router.include_router(scenario_router)

    return main_router
