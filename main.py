import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, F, types
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

TOKEN = "8620356784:AAG1rInHwSt-ZZBhH1KnNkoyNtUNNesoZYs"

dp = Dispatcher()


def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Restoran menyusi")],
            [KeyboardButton(text="Boglanish")]
        ],
        resize_keyboard=True
    )


class Order(StatesGroup):
    salat = State()
    fast = State()
    hot = State()


@dp.message(CommandStart())
async def start(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer("👋 Xush kelibsiz!", reply_markup=main_menu())


@dp.message(F.text == "Bekor qilish")
async def cancel(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer("Bekor qilindi", reply_markup=main_menu())


@dp.message(F.text == "Tasdiqlash")
async def confirm(message: types.Message, state: FSMContext):
    data = await state.get_data()

    text = " Sizning zakazingiz:\n"
    for key, value in data.items():
        text += f"• {value}\n"

    await state.clear()
    await message.answer(text + "\n Zakaz qabul qilindi!", reply_markup=main_menu())


@dp.message(F.text == "Restoran menyusi")
async def menu(message: types.Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Salatlar")],
            [KeyboardButton(text="Fast Food")],
            [KeyboardButton(text="Issiq taomlar")]
        ],
        resize_keyboard=True
    )
    await message.answer("Kerakli bo‘limni tanlang:", reply_markup=kb)


@dp.message(F.text == "Salatlar")
async def salat_menu(message: types.Message, state: FSMContext):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Sezar"), KeyboardButton(text="Olivye")],
            [KeyboardButton(text="Bekor qilish")]
        ],
        resize_keyboard=True
    )
    await state.set_state(Order.salat)
    await message.answer("Salatni tanlang:", reply_markup=kb)


@dp.message(Order.salat)
async def salat_chosen(message: types.Message, state: FSMContext):
    await state.update_data(salat=message.text)

    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Tasdiqlash")],
            [KeyboardButton(text="Bekor qilish")]
        ],
        resize_keyboard=True
    )

    await message.answer(f"Siz tanladingiz: {message.text}", reply_markup=kb)


@dp.message(F.text == "Fast Food")
async def fast_menu(message: types.Message, state: FSMContext):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Burger"), KeyboardButton(text="Hot-dog")],
            [KeyboardButton(text="Bekor qilish")]
        ],
        resize_keyboard=True
    )
    await state.set_state(Order.fast)
    await message.answer("Fast food tanlang:", reply_markup=kb)


@dp.message(Order.fast)
async def fast_chosen(message: types.Message, state: FSMContext):
    await state.update_data(fast=message.text)

    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Tasdiqlash")],
            [KeyboardButton(text="Bekor qilish")]
        ],
        resize_keyboard=True
    )

    await message.answer(f"Siz tanladingiz: {message.text}", reply_markup=kb)


@dp.message(F.text == "Issiq taomlar")
async def hot_menu(message: types.Message, state: FSMContext):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Osh"), KeyboardButton(text="Sho‘rva")],
            [KeyboardButton(text="Bekor qilish")]
        ],
        resize_keyboard=True
    )
    await state.set_state(Order.hot)
    await message.answer("Issiq taom tanlang:", reply_markup=kb)


@dp.message(Order.hot)
async def hot_chosen(message: types.Message, state: FSMContext):
    await state.update_data(hot=message.text)

    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Tasdiqlash")],
            [KeyboardButton(text="Bekor qilish")]
        ],
        resize_keyboard=True
    )

    await message.answer(f"Siz tanladingiz: {message.text}", reply_markup=kb)


@dp.message(F.text == "Boglanish")
async def contact(message: types.Message):
    await message.answer(" Telefon: +998901234567")


async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())











