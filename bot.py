import logging
import os
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

API_TOKEN = 8368886272:AAHMMmfQcxZKWobgWXnjbGvMtb46oPvD5A4

logging.basicConfig(level=logging.INFO)

bot = Bot(token=8368886272:AAHMMmfQcxZKWobgWXnjbGvMtb46oPvD5A4)
dp = Dispatcher(bot)

# Главное меню
@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    buttons = [
        ["📰 Новости", "🎉 Афиша"],
        ["📞 Справочник", "📢 Реклама"],
        ["✉️ Сообщить новость"]
    ]
    keyboard.add(*buttons[0])
    keyboard.add(*buttons[1])
    keyboard.add(*buttons[2])
    await message.answer(
        "Добро пожаловать в бот «Ракитное 360°»!\n"
        "Выберите раздел 👇",
        reply_markup=keyboard
    )

# Кнопки
@dp.message_handler(lambda message: message.text == "📰 Новости")
async def news(message: types.Message):
    await message.answer("Последние новости 👉 https://t.me/rakitnoe_news")

@dp.message_handler(lambda message: message.text == "🎉 Афиша")
async def afisha(message: types.Message):
    await message.answer("🎉 Афиша событий:\n— В пятницу концерт в ДК\n— В субботу ярмарка на площади")

@dp.message_handler(lambda message: message.text == "📞 Справочник")
async def info(message: types.Message):
    await message.answer("📞 Полезные телефоны:\n🚑 Скорая помощь — 103\n🚒 Пожарная — 101\n👮 Полиция — 102")

@dp.message_handler(lambda message: message.text == "📢 Реклама")
async def ads(message: types.Message):
    await message.answer("📢 Разместить рекламу:\nПост — 350₽ (24ч в ленте)\nЗакреп — +100₽/час\n\nПишите 👉 @rakitnoe360")

@dp.message_handler(lambda message: message.text == "✉️ Сообщить новость")
async def contact(message: types.Message):
    await message.answer("Хотите поделиться новостью? Напишите 👉 @rakitnoe360")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
