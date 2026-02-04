from aiogram import Router
from aiogram.types import Message
from db.database import reset_user
from aiogram.filters import Command


router = Router()

@router.message(Command("reset"))
async def reset_handler(message: Message):
    reset_user(message.from_user.id)
    await message.answer(
        "♻️ Прогресс сброшен.\n"
        "Уровень: A1\n"
        "Опыт: 0\n\n"
        "Можешь начинать заново 🚀"
    )
