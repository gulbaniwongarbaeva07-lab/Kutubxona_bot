from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from keyboards.default import *
from loader import dp
from filters import IsPrivate
from data.config import ADMINS

@dp.message_handler(CommandStart(), IsPrivate())
async def send_welcome(message:types.Message):
    if str(message.from_user.id) in ADMINS:
        text="Assalomu aleykum botimizga xush kelibsiz!!!"
        await message.answer(text,reply_markup=start_button.start_button)
    else:
        await message.answer(f"Salom,{message.from_user.full_name}!")

@dp.message_handler(text= "📞 Aloqa")
async def answer(message: types.Message):
    await message.answer("""Savol va takliflaringiz bo'lsa, ushbu @Bizga_murojaatbot ga yozib qoldirishingiz mumkin (Biz uni albatta ko'rib chiqamiz)""")
@dp.message_handler(text= "✅ FOYDALI KANALLAR VA ULARDA REKLAMA")
async def answer(message: types.Message):
    await message.answer("""@English_books_new - Ingliz tilidan barcha turdagi (Grammatika, IELTS, vocabulary, test va badiiy) kitoblarini topishingiz mumkin!

@Tarix - Ushbu kanal orqali tarixni oson o'rganing!

Yuqoridagi kanallarga reklama berish shartlari bilan batafsi bu yerda tanishing 👇

https://t.me/joinchat/RoDr_1utiTbt9T7C

@Elektron_kutubxona_kitoblarbot botidan kelganingizni aytsangiz 10% chegirma bor""")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)