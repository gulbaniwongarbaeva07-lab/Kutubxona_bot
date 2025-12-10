from loader import dp
from aiogram import types
from keyboards.default.jah_button import jah_button






@dp.message_handler(text= "📚 Jahon adabiyoti")
async def answer(message: types.Message):
    text="Yozuvchini tanlang"
    await message.answer(text,reply_markup=jah_button)


@dp.message_handler(text="👤 Lev Tolstoy")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Lev Nikolayevic Tolstoy - Anna Karenina.pdf", 'rb')
    image2 = open('kitoblar/Lev_Tolstoy_Tanlangan_asarlar_1.pdf', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)

@dp.message_handler(text="👤 Aleksandr Pushkin")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Aleksandr Pushkin. Poema va ertaklar.pdf", 'rb')
    image2 = open('kitoblar/Aleksandr Pushkin. Kapitan qizi (qissa).pdf', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)

@dp.message_handler(text="👤 Fyodor Dostoyevskiy")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Fedor Dostoyevskiy. Qimorboz (roman).pdf", 'rb')
    image2 = open('kitoblar/Kulgili odamning tushi.apk', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 Mixail Bulgakov")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Mixail Bulgakov. Usta va Margarita (roman).pdf", 'rb')
    await message.answer_document (document=image1)

@dp.message_handler(text="👤 Chingiz Aytmatov")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Kassandra tamg‘asi (oxirzamon) - Chingiz Aytmatov.pdf", 'rb')
    image2 = open('kitoblar/Chingiz Aytmatov. Oqkema (qissa).pdf', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 Nodar Dumbadze")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Hislarimni qozgama.Nodar Dumbadze..pdf", 'rb')
    image2 = open('kitoblar/Kukaracha.pdf', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 Jek London")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Hayotga muhabbat (Jek London).pdf", 'rb')
    image2 = open('kitoblar/Jek London..doc', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)

@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)

@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)

@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)

@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 ")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/", 'rb')
    image2 = open('kitoblar/', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)
