from loader import dp
from aiogram import types
from keyboards.default.mak_button import mak_button
from keyboards.default.mak_button import makozb_button
from keyboards.default.mak_button import sinf1_button
from keyboards.default.mak_button import fan1_button
from keyboards.default.mak_button import makrus_button
from keyboards.default.mak_button import sinf2_button

@dp.message_handler(text= "📚 Maktab darsliklari")
async def answer(message: types.Message):
    text="Sizga o'zbekcha darsliklar kerakmi yoki ruscha darsliklarmi? Tanlang! 👇"
    await message.answer(text,reply_markup=mak_button)


@dp.message_handler(text= "🇺🇿 O'zbekcha")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=makozb_button)


@dp.message_handler(text= "🔢 Sinflar bo'yicha")
async def answer(message: types.Message):
    text="Sizga qaysi sinf darsliklari kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=sinf1_button)

@dp.message_handler(text= "📔 Fanlar bo'yicha")
async def answer(message: types.Message):
    text="Sizga qaysi fan darsliklari kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=fan1_button)

@dp.message_handler(text="🇷🇺 Ruscha")
async def answer(message: types.Message):
    text = "Tanlang! 👇"
    await message.answer(text, reply_markup=makrus_button)

@dp.message_handler(text= "🔢 Sinflar bo'yicha 🇷🇺")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=sinf2_button)