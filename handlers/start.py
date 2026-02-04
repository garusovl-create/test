from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

@router.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "👋 Привет!\n\n"
        "Я бот для изучения слов.\n\n"
        "📌 Команды:\n"
        "/start — приветствие\n"
        "/help — помощь\n"
        "/stats — твой прогресс\n"
        "/reset — сброс прогресса"
    )
