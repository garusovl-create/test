from aiogram import Router
from aiogram.types import Message
from db.database import get_progress
from aiogram.filters import Command


router = Router()

@router.message(Command("stats"))
async def stats_handler(message: Message):
    xp, streak, level = get_progress(message.from_user.id)

    text = (
        "📊 Твой прогресс:\n\n"
        f"🏅 Уровень: {level}\n"
        f"⭐ Опыт: {xp}\n"
        f"🔥 Серия дней: {streak}"
    )

    await message.answer(text)
