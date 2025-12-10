from loader import dp
from aiogram import types
from keyboards.default.lu_button import lu_button


@dp.message_handler(text= "🔍 Lug'atlar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=lu_button)