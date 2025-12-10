from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
she_button= ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="👤 Erkin Vohidov"),
            KeyboardButton(text="👤 Abdulla Oripov")
        ],
        [
            KeyboardButton(text="👤 Rauf Parfi"),
            KeyboardButton(text="👤 Shavkat Rahmon")
        ],
        [
            KeyboardButton(text="👤 Muhammad Yusuf")
        ],
        [
            KeyboardButton(text="Go Back")
        ]
    ],
    resize_keyboard=True,
)