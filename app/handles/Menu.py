from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🛒 Mahsulotlar")],
            [KeyboardButton(text="🧺 Savat")],
            [KeyboardButton(text="📦 Zakazlar")]
        ],
        resize_keyboard=True
    )
