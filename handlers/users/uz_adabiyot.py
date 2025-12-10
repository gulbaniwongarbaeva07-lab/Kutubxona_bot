from loader import dp
from aiogram import types
from keyboards.default.ozb_button import ozb_button



@dp.message_handler(text= "📚 O'zbek adabiyoti")
async def answer(message: types.Message):
    text="Sizga qaysi yozuvchining asarlari kerak?\n Tanlang! 👇"
    await message.answer(text,reply_markup=ozb_button)


@dp.message_handler(text="👤 Abdulla Qodiriy")
async def send_welcome(message: types.Message):
    image1 = open("static/O'tkan Kunlar (Abdulla Qodiriy).pdf", 'rb')
    # image2 = open('kitoblar/Abdulla Qodiriy. Jinlar bazmi (hikoyalar).pdf', 'rb')
    # image3 = open("kitoblar/Abdulla Qodiriy. Diyori bakr.pdf", 'rb')
    # image4 = open("kitoblar/[@Elektron_kutubxona_kitoblarbot] Baxtsiz kuyov.pdf", 'rb')
    # image5 = open("kitoblar/Abdulla Qodiriy. Mehrobdan chayon (roman).pdf", 'rb')
    # image6 = open("kitoblar/Jinlar bazmi(Abdulla Qodiriy).apk", 'rb')
    # image7 = open("kitoblar/Abdulla Qodiriy. Ijod mashaqqati.pdf", 'rb')
    await message.answer_document (document=image1)
    # await message.answer_document(document=image2)
    # await message.answer_document(document=image3)
    # await message.answer_document(document=image4)
    # await message.answer_document(document=image5)
    # await message.answer_document(document=image6)
    # await message.answer_document (document=image7)

@dp.message_handler(text="👤 Cho'lpon")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Cho'lpon. Kecha va kunduz (roman).pdf", 'rb')
    image2 = open('kitoblar/Kecha va kunduz (roman)_Sever.UZ.apk', 'rb')
    image3 = open("kitoblar/Abdulhamid Cho'lpon. Buloqlar quchog'ida.pdf", 'rb')
    image4 = open("kitoblar/[@Elektron_kutubxona_kitoblarbot] Cho lpon. Hikoyalar, tarji.pdf", 'rb')
    await message.answer_document(document=image1)
    await message.answer_document(document=image2)
    await message.answer_document(document=image3)
    await message.answer_document(document=image4)

@dp.message_handler(text="👤 Oybek")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Oybek. Bolalik (xotira-qissa).pdf", 'rb')
    image2 = open('kitoblar/Oybek. Bola Alisher (qissa).pdf', 'rb')
    image3 = open("kitoblar/Oybek. Quyosh qoraymas (roman).pdf", 'rb')
    image4 = open("kitoblar/[@Elektron_kutubxona_kitoblarbot] Oltin vodiydan shabadalar.pdf", 'rb')
    image5 = open("kitoblar/[@Elektron_kutubxona_kitoblarbot] Qutlug  qon.pdf", 'rb')
    image6 = open("kitoblar/Oybek. Ulug‘ yo‘l (roman).pdf", 'rb')
    await message.answer_document (document=image1)
    await message.answer_document(document=image2)
    await message.answer_document(document=image3)
    await message.answer_document(document=image4)
    await message.answer_document(document=image5)
    await message.answer_document (document=image6)



@dp.message_handler(text="👤 G'afur G'ulom")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/[@Elektron_kutubxona_kitoblarbot] Shum bola.pdf", 'rb')
    image2 = open('kitoblar/[@Elektron_kutubxona_kitoblarbot] Netay.pdf', 'rb')
    image3 = open("kitoblar/G'afur G'ulom. Muxbir sudi (pyesa).pdf", 'rb')
    image4 = open("kitoblar/G'afur G'ulom. Qayda baxt (komediya).pdf", 'rb')
    image5 = open("kitoblar/G'afur G'ulom. Yodgor (qissa).pdf", 'rb')
    image6 = open("kitoblar/G'afur G'ulom.pptx", 'rb')
    image7 = open("kitoblar/XX_asr_ozbek_sheriyati_Gafur_Gulom._Sherlar.avi", 'rb')
    await message.answer_document (document=image1)
    await message.answer_document(document=image2)
    await message.answer_document(document=image3)
    await message.answer_document(document=image4)
    await message.answer_document(document=image5)
    await message.answer_document(document=image6)
    await message.answer_document (document=image7)


@dp.message_handler(text="👤 Abdulla Qahhor")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Abdulla Qahhor. Oltin yulduz (qissa).pdf", 'rb')
    image2 = open('kitoblar/Abdulla Qahhor. Sinchalak (qissa).pdf', 'rb')
    image3 = open("kitoblar/Abdulla Qahhor. O'tmishdan ertaklar (qissa).pdf", 'rb')
    image4 = open("kitoblar/Abdulla Qahhor. Sarob (roman).pdf", 'rb')
    image5 = open("kitoblar/Adabiyotimiz faxri (Abdulla Qahhor).pdf", 'rb')
    image6 = open("kitoblar/10.Abdulla Qahhor - Hikoyalar to'plami.pdf", 'rb')
    image7 = open("kitoblar/Abdulla Qahhor. Tanlangan asarlar. 4-jild.pdf", 'rb')
    image8 = open("kitoblar/Ozod Sharafiddinov. Abdulla Qahhor.pdf", 'rb')
    image9 = open('kitoblar/Abdulla Qahhor - Sarob (roman).pdf', 'rb')
    image10 = open("kitoblar/Abdulla Qahhor Asarlar 3-jild.pdf", 'rb')
    text="Keyingi sahifa: /abdullaqahhor__page2"
    await message.answer_document (document=image1)
    await message.answer_document(document=image2)
    await message.answer_document(document=image3)
    await message.answer_document(document=image4)
    await message.answer_document(document=image5)
    await message.answer_document(document=image6)
    await message.answer_document(document=image7)
    await message.answer_document(document=image8)
    await message.answer_document(document=image9)
    await message.answer_document (document=image10)
    await message.answer(text)



@dp.message_handler(text="/abdullaqahhor__page2")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Abdulla Qahhor Asarlar 2-jildlik.pdf", 'rb')
    image2 = open('kitoblar/abdulla qahhor hikoyalari.pdf', 'rb')
    image3 = open("kitoblar/Abdulla Qahhor. Ayajonlarim (pyesa).pdf", 'rb')
    image4 = open("kitoblar/Abdulla Qahhor. Dahshat (hikoya).pdf", 'rb')
    image5 = open("kitoblar/Abdulla Qahhor. Muhabbat (qissa).pdf", 'rb')
    image6 = open("kitoblar/Abdulla Qahhor. Og'riq tishlar (komediya).pdf", 'rb')
    image7 = open("kitoblar/Abdulla Qahhor. Oltin yulduz (qissa) (2).pdf", 'rb')
    text="Keyingi sahifa: /abdullaqahhor__page3"
    await message.answer_document (document=image1)
    await message.answer_document(document=image2)
    await message.answer_document(document=image3)
    await message.answer_document(document=image4)
    await message.answer_document(document=image5)
    await message.answer_document(document=image6)
    await message.answer_document (document=image7)
    await message.answer(text)


@dp.message_handler(text="/abdullaqahhor__page3")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Abdulla Qahhor. Yangi yer (Shohi so'zana).pdf", 'rb')
    image2 = open("kitoblar/Abdulla Qahhor. Qo'shchinor chiroqlari (roman).pdf", 'rb')
    image3 = open("kitoblar/Abdulla Qahhor. Tanlangan asarlar. 4-jild.pdf", 'rb')
    image4 = open("kitoblar/Abdulla Qahhor. So'nggi nusxalar (Tobutdan tovush).pdf", 'rb')
    image5 = open("kitoblar/Abdulla Qahhor. Paqir qo'mondonlari.pdf", 'rb')
    image6 = open("kitoblar/Abdulla Qahhor-ANOR.pdf", 'rb')
    image7 = open("kitoblar/[@Elektron_kutubxona_kitoblarbot] Cho l burguti.pdf", 'rb')
    await message.answer_document (document=image1)
    await message.answer_document(document=image2)
    await message.answer_document(document=image3)
    await message.answer_document(document=image4)
    await message.answer_document(document=image5)
    await message.answer_document(document=image6)
    await message.answer_document (document=image7)




@dp.message_handler(text="👤 Said Ahmad")
async def send_welcome(message: types.Message):
    image1 = open('kitoblar/UFQ.apk', 'rb')
    image2 = open('kitoblar/Said Ahmad. Sobiq o\'g\'ri (hikoyalar).pdf', 'rb')
    image3 = open("kitoblar/Said Ahmad. Ta'zim (hikoyalar).pdf", 'rb')
    image4 = open("kitoblar/Said Ahmad. Cho'l burguti (hikoyalar).pdf", 'rb')
    image5 = open("kitoblar/Said Ahmad. Jimjitlik (roman).pdf", 'rb')
    image6 = open("kitoblar/Kiprikda qolgan tong Java.UZ.apk", 'rb')
    image7 = open("kitoblar/Said Ahmad. Kiprikda qolgan tong (qissa).pdf", 'rb')
    text="Keyingi sahifa: /saidahmad__page2"
    await message.answer_document (document=image1)
    await message.answer_document(document=image2)
    await message.answer_document(document=image3)
    await message.answer_document(document=image4)
    await message.answer_document(document=image5)
    await message.answer_document(document=image6)
    await message.answer_document(document=image7)
    await message.answer (text)


@dp.message_handler(text="/saidahmad__page2")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Said Ahmad. Kelinlar qo'zg'oloni (komediya).pdf", 'rb')
    image2 = open('kitoblar/Said Ahmad. Zilzila (hikoya va esselar).pdf', 'rb')
    image3 = open("kitoblar/Said Ahmad. Tanlangan asarlar. 2-jild. Hajviyalar, pyesalar.pdf", 'rb')
    image4 = open("kitoblar/Said Ahmad. Tanlangan asarlar. 1-jild. Hikoyalar.pdf", 'rb')
    image5 = open("kitoblar/Said Ahmad. Umrim bayoni (qissa va hikoyalar).pdf", 'rb')
    image6 = open("kitoblar/Said Ahmad. Qorako'z Majnun (hikoyalar).pdf", 'rb')
    image7 = open("kitoblar/Said Ahmad. Qirq besh kun (roman).pdf", 'rb')
    await message.answer_document (document=image1)
    await message.answer_document(document=image2)
    await message.answer_document(document=image3)
    await message.answer_document(document=image4)
    await message.answer_document(document=image5)
    await message.answer_document(document=image6)
    await message.answer_document (document=image7)

@dp.message_handler(text="👤 O'tkir Hoshimov")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/O'tkir Hoshimov. Nur borki, soya bor (roman).pdf", 'rb')
    image2 = open('kitoblar/O\'tkir Hoshimov. Sevgi qissalari.pdf', 'rb')
    image3 = open("kitoblar/Dunyoning ishlari bestfayl.net.apk", 'rb')
    image4 = open("kitoblar/O'tkir Hoshimov .Ikki eshik orasi.pdf", 'rb')
    image5 = open("kitoblar/O'tkir Hoshimov Dunyoning ishlari.pdf", 'rb')
    image6 = open("kitoblar/O'tkir Hoshimov .Ikki eshik orasi.pdf", 'rb')
    image7 = open("kitoblar/O'tkir Hoshimov. Sevgi qissalari2.pdf", 'rb')
    await message.answer_document (document=image1)
    await message.answer_document(document=image2)
    await message.answer_document(document=image3)
    await message.answer_document(document=image4)
    await message.answer_document(document=image5)
    await message.answer_document(document=image6)
    await message.answer_document (document=image7)



@dp.message_handler(text="👤 Pirimqul Qodirov")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Pirimqul Qodirov. Erk (qissa).pdf", 'rb')
    image2 = open('kitoblar/Pirimqul Qodirov. Avlodlar dovoni (roman).pdf', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2, reply_markup=ozb_button)


@dp.message_handler(text="👤 Asqad Muxtor")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/(@KITOB) Asqad Muxtor - Chinor (Roman) 1-qisim.pdf", 'rb')
    image2 = open('kitoblar/Asqad Muxtor. Ildizlar (qissalar va hikoyalar).pdf', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


@dp.message_handler(text="👤 Odil Yoqubov")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Odil Yoqubov. Dastlabki qadam (hikoyalar).pdf", 'rb')
    image2 = open('kitoblar/Odil Yoqubov. Billur qandillar (qissa).pdf', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)



@dp.message_handler(text="👤 Tog'ay Murod")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Tog'ay Murod.pdf", 'rb')
    image2 = open('kitoblar/Tog\'ay Murod. Oydinda yurgan odamlar (qissa).pdf', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)



@dp.message_handler(text="👤 Tohir Malik")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Tohir Malik. Murdalar gapirmaydilar (qissa).pdf", 'rb')
    image2 = open('kitoblar/Tohir Malik.(@KITOB) Davron (qissa).pdf', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)



@dp.message_handler(text="👤 O'lmas Umarbekov")
async def send_welcome(message: types.Message):
    image1 = open("kitoblar/Odam bo'lish qiyin (O'lmas Umarbekov).apk", 'rb')
    image2 = open('kitoblar/O\'lmas Umarbekov hayoti va ijodi.pdf', 'rb')
    await message.answer_document (document=image1)
    await message.answer_document (document=image2)


