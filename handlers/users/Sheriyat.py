from loader import dp
from aiogram import types
from keyboards.default.she_button import she_button


@dp.message_handler(text= "📝 She'riyat")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=she_button)