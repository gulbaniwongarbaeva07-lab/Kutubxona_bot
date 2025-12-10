from loader import dp
from aiogram import types
@dp.message_handler(text= "🤖 Botni guruhga qo'shish")
async def answer(message: types.Message):
    text="""Botni guruhga qo'shish:\n
Botni guruhga qo'shish uchun quyidagi link ustiga bosing va botni qo'shmoqchi bo'lgan guruhingizni tanlang. Guruhga qo'shganingizdan so'ng bot ishlashi uchun admin qiling.\n
LINK: http://t.me/Elektron_kutubxona_kitoblarbot?startgroup=ru"""
    await message.answer(text)