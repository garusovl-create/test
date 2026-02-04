from aiogram import Router, F, types
from aiogram.types import CallbackQuery
from services.ai_tasks import generate_task
from db.database import (
    save_daily_task, get_daily_task, delete_daily_task,
    add_xp, update_streak, update_level, get_user_language, get_user_level
)
from keyboards.answers import answer_keyboard

router = Router()


@router.callback_query(F.data == "daily")
async def daily_task_handler(cb: CallbackQuery):
    user_id = cb.from_user.id
    lang = get_user_language(user_id)
    level = get_user_level(user_id)

    # Генерируем задание
    question, options, correct_index = await generate_task(user_id, lang, level)

    # Сохраняем задание в БД
    save_daily_task(user_id, question, options, correct_index)

    # Отправляем пользователю с клавиатурой
    await cb.message.answer(question, reply_markup=answer_keyboard(options))
    await cb.answer()


@router.callback_query(F.data.startswith("answer_"))
async def answer_handler(cb: CallbackQuery):
    user_id = cb.from_user.id
    task = get_daily_task(user_id)
    if not task:
        await cb.answer("Задание не найдено", show_alert=True)
        return

    question, options, correct_index = task
    selected_index = int(cb.data.split("_")[1])

    if selected_index == correct_index:
        add_xp(user_id, 10)
        update_streak(user_id)
        update_level(user_id)
        text = "✅ Верно!"
    else:
        text = f"❌ Неверно. Правильный ответ: {options[correct_index]}"

    # Удаляем задание после ответа
    delete_daily_task(user_id)
    await cb.message.answer(text)
    await cb.answer()
