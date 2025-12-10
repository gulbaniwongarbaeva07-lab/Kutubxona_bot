from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
lu_button= ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🗂 Pdf lug'atlar")
        ],
        [
            KeyboardButton(text="📲 Apk lug'atlar")
        ],
        [
            KeyboardButton(text="🌐 Google tarjimon")
        ],
        [
            KeyboardButton(text="Go Back")
        ]
    ],
    resize_keyboard=True,
)