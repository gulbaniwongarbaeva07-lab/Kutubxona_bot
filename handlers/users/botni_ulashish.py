from loader import dp
from aiogram import types

@dp.message_handler(text= "↗️ Botni do'stlarga ulashish")
async def answer(message: types.Message):
    text="""Botni do'stlarga ulashish:\n
Botni ulashish uchun quyidagi link ustiga bosing va ulashmoqchi bo'lgan odamingizni tanlang:\n
LINK: http://telegram.me/share/url?url=https://telegram.me/Elektron_kutubxona_kitoblarbot"""
    await message.answer(text)