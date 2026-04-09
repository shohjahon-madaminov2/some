import os
import sys
import django
import asyncio

from aiogram import Bot, Dispatcher

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from handlers import get_handlers_router

TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')

bot = Bot(token=TOKEN)
dp = Dispatcher()

async def main():
    router = get_handlers_router()
    dp.include_router(router)
    
    await dp.start_polling(bot) 

if __name__ == '__main__':
    asyncio.run(main())
