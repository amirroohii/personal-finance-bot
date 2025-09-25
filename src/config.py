# src/config.py
import os
from dotenv import load_dotenv

# این تابع متغیرها را از فایل .env در محیط بارگذاری می‌کند
load_dotenv()

# توکن ربات را از متغیرهای محیطی می‌خوانیم
BOT_TOKEN = os.getenv("BOT_TOKEN")

# بررسی می‌کنیم که توکن حتماً تنظیم شده باشد
if not BOT_TOKEN:
    raise ValueError("خطا: توکن ربات (BOT_TOKEN) در فایل .env تعریف نشده است.")

# در آینده اطلاعات دیتابیس هم اینجا اضافه خواهد شد
DB_URL = os.getenv("DB_URL")
if not DB_URL:
    raise ValueError("خطا: آدرس اتصال به دیتابیس (DB_URL) در فایل .env تعریف نشده است.")