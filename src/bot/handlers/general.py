# src/bot/handlers/general.py

from aiogram import Router, F, types

from src.bot.keyboards import inline_keyboard as inline
from src.bot.keyboards import main_keyboard as main_kb

general_router = Router()

@general_router.message(F.text == main_kb.SALES_MANAGEMENT)
async def sales_management_handler(message: types.Message):
    """Handles the 'Manage Sales/Purchases' button click."""
    await message.answer(
        "گزینه مورد نظر را انتخاب کنید:",
        reply_markup=inline.get_sales_management_keyboard()
    )

@general_router.message(F.text == main_kb.CREDIT_MANAGEMENT)
async def credit_management_handler(message: types.Message):
    """Handles the 'Manage Credit' button click."""
    await message.answer(
        "گزینه مورد نظر را انتخاب کنید:",
        reply_markup=inline.get_credit_management_keyboard()
    )

@general_router.message(F.text == main_kb.REPORTS)
async def reports_handler(message: types.Message):
    """Handles the 'Statistics & Reports' button click."""
    await message.answer(
        "گزینه مورد نظر را انتخاب کنید:",
        reply_markup=inline.get_reports_keyboard()
    )

@general_router.message(F.text == main_kb.PRODUCT_MANAGEMENT)
async def product_management_handler(message: types.Message):
    """Handles the 'Manage Products' button click."""
    await message.answer(
        "گزینه مورد نظر را انتخاب کنید:",
        reply_markup=inline.get_product_management_keyboard()
    )

@general_router.message(F.text == main_kb.SETTINGS)
async def settings_handler(message: types.Message):
    """Handles the 'Settings & Automation' button click."""
    await message.answer(
        "گزینه مورد نظر را انتخاب کنید:",
        reply_markup=inline.get_settings_keyboard()
    )