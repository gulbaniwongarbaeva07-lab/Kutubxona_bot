from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
kit_button= ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📒 Pdf kitoblar uchun")
        ],
        [
            KeyboardButton(text="📒 Djvu kitoblar uchun")
        ],
        [
            KeyboardButton(text="📒 Epub kitoblar uchun")
        ],
        [
            KeyboardButton(text="📒 Zip kitoblar uchun")
        ],
        [
            KeyboardButton(text="Go Back")
        ]
    ],
    resize_keyboard=True,
)