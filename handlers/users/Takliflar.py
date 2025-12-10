from keyboards.default.start_button import start_button
from loader import dp
from aiogram import types
from keyboards.default.tak_button import tak_button
from keyboards.default.start_button import start_button
@dp.message_handler(text= "♻️ Takliflar")
async def answer(message: types.Message):
    text="""Botni rivojlantirish uchun qanday takliflaringiz bor? Yozib qoldiring, takliflaringiz albatta ko'rib chiqiladi!\n
P/s: Taklifingizni yozib "Done" tugmasini bosishni unutmang aks holda taklifingiz bizga kelib tushmaydi."""
    await message.answer(text,reply_markup=tak_button)
@dp.message_handler(text= "Done")
async def answer(message: types.Message):
    text1 = "Tayyor!"
    text2 = "@Manybot yordamida yaratilgan"
    await message.answer(text1)
    await message.answer(text2, reply_markup=start_button)
@dp.message_handler(text= "Bekor qilish")
async def answer(message: types.Message):
    text="Bekor qilindi."
    await message.answer(text, reply_markup=start_button)