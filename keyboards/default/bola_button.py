from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
bola_button= ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📚 Ertaklar")
        ],
        [
            KeyboardButton(text="🤓 Qiziqarli kitoblar | Bolalar ensiklopediyasi")
        ],
        [
            KeyboardButton(text="Go Back")
        ]
    ],
    resize_keyboard=True,
)
