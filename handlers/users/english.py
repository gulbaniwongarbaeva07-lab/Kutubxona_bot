from loader import dp
from aiogram import types
from keyboards.default.eng_button import eng_button
from keyboards.default.start_button import start_button

@dp.message_handler(text= "🇬🇧 English")
async def answer(message: types.Message):
    await message.answer("Sizga ingliz tilidan grammatik kitoblar kerakmi yoki IELTS kitoblarimi? Tanlang! 👇", reply_markup=eng_button)


@dp.message_handler(text= "📚 Grammatika")
async def answer(message: types.Message):
    await message.answer("https://telegra.ph/Grammar-Books-11-04")

@dp.message_handler(text= "📚 IELTS")
async def answer(message: types.Message):
    await message.answer("https://telegra.ph/IELTS-Books-11-04")

@dp.message_handler(text= "📚 Vocabulary")
async def answer(message: types.Message):
    await message.answer("https://telegra.ph/Vocabulary-Books-11-04")

@dp.message_handler(text= "📚 Testlar")
async def answer(message: types.Message):
    await message.answer("https://telegra.ph/Test-Books-11-04")

@dp.message_handler(text= "📚 Fiction Books")
async def answer(message: types.Message):
    await message.answer("https://telegra.ph/Fiction-Books-12-24")

@dp.message_handler(text= "🇬🇧 Ingliz tilidan foydali kanallar")
async def answer(message: types.Message):
    await message.answer("""@English_books_new - Ushbu kanaldan ko'proq ingliz tili kitoblarini yuklab olishingiz mumkin. ✅\n
@shaxzodtorayev - IELTS 7.0, Reading 8.5 sohibining blogi! 🔥""")

@dp.message_handler(text= "Go Back")
async def answer(message: types.Message):
    await message.answer("Asosiy menyu",reply_markup=start_button)
