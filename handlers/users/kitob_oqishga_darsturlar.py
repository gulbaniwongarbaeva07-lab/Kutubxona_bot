from loader import dp
from aiogram import types
from keyboards.default.kit_button import kit_button


@dp.message_handler(text= "📥 Kitob o'qish uchun dasturlar")
async def answer(message: types.Message):
    text="Tanlang! 👇"
    await message.answer(text,reply_markup=kit_button)