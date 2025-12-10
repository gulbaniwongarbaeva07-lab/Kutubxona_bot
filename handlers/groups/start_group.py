from aiogram.types import Message
from loader import dp ,bot
from filters import IsGroup


@dp.message_handler(IsGroup(), commands="start")
async def start_group(message:Message):
    await message.answer(f"Assalawma aleykum!!!\n{message.from_user.full_name}\nSiz gruppadasiz!!!")