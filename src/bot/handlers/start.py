# src/bot/handlers/start.py

from aiogram import Router, types
from aiogram.filters import CommandStart
from sqlalchemy.ext.asyncio import AsyncSession

from src.services.user_service import get_or_create_user
from src.bot.keyboards.main_keyboard import get_main_keyboard
from src.utils.clean import clean_input  # For cleaning invisible Unicode chars
from src.utils.html import escape, bold # For HTML escaping and formatting


start_router = Router()


@start_router.message(CommandStart())
async def start_handler(message: types.Message, session: AsyncSession):
    """
    Handles the /start command for a Personal Finance Management Bot.
    Displays a welcoming message with the user's name,
    safely sanitized and formatted with HTML.
    """
    # 1️⃣ Get user data — always assume it's untrusted
    full_name_raw = message.from_user.full_name or "کاربر ناشناخته"
    username_raw = message.from_user.username or ""

    # 2️⃣ CLEAN INPUT (Step 1: Remove invisible Unicode chars)
    # This ensures no hidden characters break Telegram's parsing.
    cleaned_full_name = clean_input(full_name_raw)
    cleaned_username = clean_input(username_raw)

    # 3️⃣ Get or create user in database
    # Store the cleaned (invisible chars removed) name in the database.
    user, created = await get_or_create_user(
        session=session,
        user_id=message.from_user.id,
        full_name=cleaned_full_name,
        username=cleaned_username
    )

    # 4️⃣ Prepare message text for HTML output
    # Step 2: HTML-escape the user's name to prevent 'Bad Request' errors
    # This is crucial because parse_mode="HTML" is active globally.
    escaped_full_name_for_display = escape(user.full_name) # Use user.full_name from DB, which is already cleaned

    # Step 3: Apply HTML formatting using your utility functions
    formatted_greeting_name = bold(escaped_full_name_for_display)

    if created:
        message_text = (
            f"خوش اومدی {formatted_greeting_name}!\n\n"
            f"به سیستم مدیریت حساب شخصی خوش آمدی 📊\n"
        )
    else:
        message_text = f"خوش برگشتی {formatted_greeting_name}!"

    # No need to specify parse_mode="HTML" here, as it's set as default in main.py
    await message.answer(message_text, reply_markup=get_main_keyboard())