# src/main.py
import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
# import جدید اضافه شد
from aiogram.client.default import DefaultBotProperties

# از ماژول config، توکن را وارد می‌کنیم
from src.config import BOT_TOKEN
# از پوشه handlers، روتر مربوط به start را وارد می‌کنیم
from src.bot.handlers import start

async def main() -> None:
    """
    نقطه ورود اصلی برنامه؛ ربات را راه‌اندازی می‌کند.
    """
    # نمونه‌سازی از Bot و Dispatcher
    # روش مقداردهی اولیه Bot برای نسخه‌های جدید aiogram اصلاح شد
    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()

    # روترها را به Dispatcher اصلی متصل می‌کنیم
    # تمام آپدیت‌هایی که با روتر start مطابقت دارند، توسط آن مدیریت می‌شوند
    dp.include_router(start.router)

    # قبل از شروع polling، وب‌هوک‌های قبلی را حذف می‌کنیم تا تداخلی پیش نیاید
    await bot.delete_webhook(drop_pending_updates=True)
    
    # شروع دریافت آپدیت‌ها از تلگرام
    await dp.start_polling(bot)


if __name__ == "__main__":
    # تنظیمات لاگینگ برای نمایش اطلاعات در ترمینال
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    
    try:
        # اجرای تابع main به صورت آسنکرون
        asyncio.run(main())
    except KeyboardInterrupt:
        print("ربات متوقف شد.")