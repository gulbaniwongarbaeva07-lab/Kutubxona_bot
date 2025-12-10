from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
tak_button= ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Done")
        ],
        [
            KeyboardButton(text="Bekor qilish")
        ]
 ],
    resize_keyboard=True,
)