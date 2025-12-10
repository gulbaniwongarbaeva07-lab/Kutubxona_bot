from loader import dp
from aiogram import types
from keyboards.default.bola_button import bola_button



@dp.message_handler(text= "📚 Bolalar adabiyoti")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=bola_button)


