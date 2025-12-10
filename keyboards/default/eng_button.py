from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
eng_button = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📚 Grammatika"),
            KeyboardButton(text="📚 IELTS")
        ],
        [
            KeyboardButton(text="📚 Vocabulary"),
            KeyboardButton(text="📚 Testlar")
        ],
        [
            KeyboardButton(text="📚 Fiction Books")
        ],
        [
            KeyboardButton(text="🇬🇧 Ingliz tilidan foydali kanallar")
        ],
        [
            KeyboardButton(text="Go Back")
        ]
    ],
    resize_keyboard=True,
)
