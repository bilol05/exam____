from aiogram import types, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

from app.handles.Menu import main_menu
from main import dp


@dp.message(CommandStart())
async def start(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer(" Xush kelibsiz!", reply_markup=main_menu())

@dp.message(F.text == " Rad etish")
async def cancel(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer(" Bekor qilindi", reply_markup=main_menu())

@dp.message(F.text == " Zakaz berish")
async def confirm(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer(" Zakaz qabul qilindi!", reply_markup=main_menu())

@dp.message(F.text == "🛒 Mahsulotlar")
async def products(message: types.Message, state: FSMContext):
    await state.clear()
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="salatlar")],
            [KeyboardButton(text="fast food")],
            [KeyboardButton(text=" isiq taomlar")]
        ],
        resize_keyboard=True
    )
    await message.answer("Kerakli mahsulotni tanlang:", reply_markup=kb)
