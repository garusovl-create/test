from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command


router = Router()

@router.message(Command("help"))
async def help_handler(message: Message):
    await message.answer(
        "ℹ️ Справка по командам:\n\n"
        "/start — запуск бота\n"
        "/help — помощь\n"
        "/stats — твой прогресс\n"
        "/reset — сброс прогресса\n\n"
        "🎯 Daily task — ежедневное задание\n"
        "За правильные ответы ты получаешь опыт и повышаешь уровень."
    )
