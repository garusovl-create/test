from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def answer_keyboard(options):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=opt, callback_data=f"answer_{i}")]
            for i, opt in enumerate(options)
        ]
    )
