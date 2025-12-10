
from loader import dp
from aiogram import types
from keyboards.default.mum_button import mum_button

@dp.message_handler(text= "📚 Mumtoz adabiyot")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=mum_button)