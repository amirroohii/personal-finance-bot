# src/bot/keyboards/main_keyboard.py

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Button texts are defined as constants to be used in handlers for filtering.
SALES_MANAGEMENT = "🛍️ مدیریت خرید/فروش"
CREDIT_MANAGEMENT = "🧾 مدیریت نسیه"
REPORTS = "📊 آمار و گزارش‌گیری"
PRODUCT_MANAGEMENT = "📦 مدیریت کالاها"
SETTINGS = "⚙️ تنظیمات و هوشمندسازی"

def get_main_keyboard() -> ReplyKeyboardMarkup:
    """
    Creates and returns the main reply keyboard for the bot.
    """
    buttons = [
        [
            KeyboardButton(text=SALES_MANAGEMENT),
            KeyboardButton(text=CREDIT_MANAGEMENT)
        ],
        [
            KeyboardButton(text=REPORTS),
            KeyboardButton(text=PRODUCT_MANAGEMENT)
        ],
        [
            KeyboardButton(text=SETTINGS)
        ]
    ]
    
    main_keyboard = ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True,
        input_field_placeholder="از منوی زیر انتخاب کنید..."
    )
    
    return main_keyboard