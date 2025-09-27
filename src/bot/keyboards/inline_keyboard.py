# src/bot/keyboards/inline_keyboards.py

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

def get_sales_management_keyboard() -> InlineKeyboardMarkup:
    """Generates the inline keyboard for the Sales Management section."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="➕ ثبت فروش", callback_data="transaction:add:sale"),
        InlineKeyboardButton(text="➖ ثبت خرید", callback_data="transaction:add:purchase")
    )
    builder.row(InlineKeyboardButton(text="⬅️ بازگشت", callback_data="back_to_main_menu"))
    # The 'Reports' button can be added later
    # builder.row(InlineKeyboardButton(text="📊 گزارش‌ها", callback_data="sales:reports"))

    return builder.as_markup()

def get_credit_management_keyboard() -> InlineKeyboardMarkup:
    """Generates the inline keyboard for the Credit Management section."""
    buttons = [
        [InlineKeyboardButton(text="✍️ ثبت نسیه برای مشتری", callback_data="credit:add")],
        [InlineKeyboardButton(text="✅ تسویه نسیه (کلی/جزئی)", callback_data="credit:settle")],
        [InlineKeyboardButton(text="👤 مشاهده بدهی شخص", callback_data="credit:view_debt")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_reports_keyboard() -> InlineKeyboardMarkup:
    """Generates the inline keyboard for the Reports section."""
    buttons = [
        [InlineKeyboardButton(text="📈 آمار روزانه (فروش/سود)", callback_data="report:daily_stats")],
        [InlineKeyboardButton(text="📉 آمار کلی", callback_data="report:total_stats")],
        [InlineKeyboardButton(text="📄 خروجی PDF/Excel", callback_data="report:export")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_product_management_keyboard() -> InlineKeyboardMarkup:
    """Generates the inline keyboard for the Product Management section."""
    buttons = [
        [InlineKeyboardButton(text="🏷️ تعریف/ویرایش کالا", callback_data="product:define")],
        [InlineKeyboardButton(text="📉 موجودی و هشدار اتمام کالا", callback_data="product:inventory")],
        [InlineKeyboardButton(text="🏆 کالاهای پرسود/پرفروش", callback_data="product:top_products")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_settings_keyboard() -> InlineKeyboardMarkup:
    """Generates the inline keyboard for the Settings section."""
    buttons = [
        [InlineKeyboardButton(text="📦 تعیین حداقل موجودی کالا", callback_data="settings:min_stock")],
        [InlineKeyboardButton(text="🗓️ خلاصه عملکرد روزانه/هفتگی", callback_data="settings:summary")],
        [InlineKeyboardButton(text="📞 پشتیبان‌گیری و بازیابی", callback_data="settings:backup")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)