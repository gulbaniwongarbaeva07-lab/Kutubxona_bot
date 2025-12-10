from loader import dp
from aiogram import types
from keyboards.default.aui_button import aui_button
from keyboards.default.aui_button import auiozb_button
from keyboards.default.aui_button import auijah_button
from keyboards.default.aui_button import rom1_button
from keyboards.default.aui_button import qis1_button
from keyboards.default.aui_button import rom2_button
from keyboards.default.aui_button import qis2_button



@dp.message_handler(text= "🎧 Audio kitoblar")
async def answer(message: types.Message):
    text="Sizga o'zbek adabiyotidan audio kitoblar kerakmi yoki jahon adabiyotidanmi? Tanlang! 👇"
    await message.answer(text,reply_markup=aui_button)

@dp.message_handler(text= "🇺🇿 O'zbek adabiyoti")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=auiozb_button)

@dp.message_handler(text= "Romanlar")
async def answer(message: types.Message):
    await message.answer("Tanlang! 👇",reply_markup=rom1_button)

@dp.message_handler(text="Go Back2")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? Tanlang! 👇"
    await message.answer(text, reply_markup=auiozb_button)
@dp.message_handler(text= "Qissalar")
async def answer(message: types.Message):
    await message.answer("Tanlang! 👇",reply_markup=qis1_button)

@dp.message_handler(text="Go Back2")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? Tanlang! 👇"
    await message.answer(text, reply_markup=auiozb_button)

@dp.message_handler(text= "Go Back1")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? \nTanlang! 👇"
    await message.answer(text,reply_markup=aui_button)

@dp.message_handler(text= "🌐 Jahon adabiyoti")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? Tanlang! 👇"
    await message.answer(text,reply_markup=auijah_button)

@dp.message_handler(text= "🌐 Romanlar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=rom2_button)

@dp.message_handler(text="Go Back3")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? Tanlang! 👇"
    await message.answer(text, reply_markup=auijah_button)

@dp.message_handler(text= "🌐 Qissalar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=qis2_button)

@dp.message_handler(text="Go Back3")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? Tanlang! 👇"
    await message.answer(text, reply_markup=auijah_button)

@dp.message_handler(text= "Go Back1")
async def answer(message: types.Message):
    text="Sizga qaysi janrdagi audio kitoblar kerak? \nTanlang! 👇"
    await message.answer(text,reply_markup=aui_button)

@dp.message_handler(text= "Go Back")
async def answer(message: types.Message):
    text="Sizga o'zbek adabiyotidan audio kitoblar kerakmi yoki jahon adabiyotidanmi? Tanlang! 👇"
    await message.answer(text)