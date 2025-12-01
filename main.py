import os
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands="start")
async def start(m: types.Message):
    await m.answer("Бот знакомств по #хештегам запущен ✅")

@dp.message_handler()
async def echo(m: types.Message):
    await m.answer("Ты написал: " + (m.text or "фото/гео"))

if __name__ == "__main__":
    print("Бот запущен и работает 24/7")
    executor.start_polling(dp, skip_updates=True)
