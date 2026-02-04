from aiogram import Router, F
from aiogram.types import CallbackQuery
from db.database import get_progress

router = Router()

@router.callback_query(F.data == "progress")
async def progress(cb: CallbackQuery):
    xp, streak, level = get_progress(cb.from_user.id)
    await cb.message.answer(
        f"⭐ Уровень: {level}\n"
        f"🔥 Стрик: {streak}\n"
        f"🧠 XP: {xp}"
    )
    await cb.answer()
