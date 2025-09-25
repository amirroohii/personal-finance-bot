# src/bot/handlers/start.py
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

# یک Router جدید ایجاد می‌کنیم. تمام هندلرها به یک روتر متصل می‌شوند
router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    """
    این هندلر به دستور /start پاسخ می‌دهد.
    """
    welcome_message = (
        f"سلام، {message.from_user.full_name}!\n"
        "به ربات مدیریت حساب شخصی خوش آمدید."
    )
    await message.answer(welcome_message)