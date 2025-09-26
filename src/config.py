# src/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr

class Settings(BaseSettings):
    # این کلاس تمام متغیرهای محیطی را از فایل .env می‌خواند
    
    # --- تنظیمات ربات ---
    BOT_TOKEN: SecretStr
    
    # --- تنظیمات دیتابیس (مطابق با فایل .env) ---
    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: SecretStr
    
    # تنظیمات Pydantic برای خواندن از فایل .env
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')

# یک نمونه (instance) از کلاس Settings ایجاد می‌کنیم که در کل پروژه استفاده خواهد شد
settings = Settings()