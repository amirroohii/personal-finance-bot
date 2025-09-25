# src/database/postgres_db.py
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base

from src.config import DB_URL

# ایجاد موتور آسنکرون برای اتصال به دیتابیس
# echo=True باعث می‌شود تمام کوئری‌های SQL در ترمینال لاگ شوند (برای دیباگ عالی است)
engine = create_async_engine(DB_URL, echo=True)

# ایجاد یک sessionmaker آسنکرون که برای تعامل با دیتابیس استفاده می‌شود
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

# Base class برای تمام مدل‌های SQLAlchemy ما
Base = declarative_base()

# یک تابع کمکی برای گرفتن session دیتابیس (Dependency Injection)
async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session