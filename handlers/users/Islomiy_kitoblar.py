from loader import dp
from aiogram import types
from keyboards.default.isl_button import isl_button


@dp.message_handler(text= "📚 Islomiy kitoblar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=isl_button)