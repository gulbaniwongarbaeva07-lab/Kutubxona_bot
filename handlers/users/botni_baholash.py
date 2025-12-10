from loader import dp
from aiogram import types
from keyboards.default.bah_button import bah_button

@dp.message_handler(text= "⭐ Botni baholash")
async def answer(message: types.Message):
    text="Bot faoliyatiga baho bering! 👇"
    await message.answer(text,reply_markup=bah_button)
@dp.message_handler(text= "⭐⭐⭐⭐⭐ | A'lo")
async def answer(message: types.Message):
    text1 = "Tayyor!"
    text2 = "@Manybot yordamida yaratilgan"
    await message.answer(text1)
    await message.answer(text2)
@dp.message_handler(text= "⭐⭐⭐⭐ | Yaxshi")
async def answer(message: types.Message):
    text1 = "Tayyor!"
    text2 = "@Manybot yordamida yaratilgan"
    await message.answer(text1)
    await message.answer(text2)
@dp.message_handler(text= "⭐⭐⭐ | O'rtacha")
async def answer(message: types.Message):
    text1 = "Tayyor!"
    text2 = "@Manybot yordamida yaratilgan"
    await message.answer(text1)
    await message.answer(text2)
@dp.message_handler(text= "⭐⭐ | Qoniqarli")
async def answer(message: types.Message):
    text1 = "Tayyor!"
    text2 = "@Manybot yordamida yaratilgan"
    await message.answer(text1)
    await message.answer(text2)
@dp.message_handler(text= "⭐ | Qoniqarsiz")
async def answer(message: types.Message):
    text1 = "Tayyor!"
    text2 = "@Manybot yordamida yaratilgan"
    await message.answer(text1)
    await message.answer(text2)
@dp.message_handler(text= "Bekor qilish")
async def answer(message: types.Message):
    text="Bekor qilindi."
    await message.answer(text)
