# src/main.py (نسخه نهایی با قابلیت ایجاد جداول)

import asyncio
import logging
from typing import Callable, Dict, Any, Awaitable

from aiogram import Bot, Dispatcher, BaseMiddleware
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import TelegramObject
from aiogram.client.default import DefaultBotProperties
from src.bot.handlers.sales_handler import sales_router
from src.config import settings
from src.database.postgres_db import engine, async_session_factory

# --- ایمپورت‌های جدید برای ایجاد جداول ---
from src.database.models.base import Base
# این خط تمام مدل‌های شما را به صورت ضمنی وارد می‌کند تا Base آنها را بشناسد
from src.database.models import user 
# ----------------------------------------

# Import routers from the new handler structure
from src.bot.handlers.start import start_router
from src.bot.handlers.general import general_router


class DbSessionMiddleware(BaseMiddleware):
    """
    This middleware provides each handler with a database session.
    """
    def __init__(self, session_pool):
        super().__init__()
        self.session_pool = session_pool

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        async with self.session_pool() as session:
            data["session"] = session
            return await handler(event, data)

# --- تابع جدید برای ایجاد جداول ---
async def create_tables():
    """
    Creates database tables based on SQLAlchemy models if they don't exist.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
# ------------------------------------

async def main():
    """Initializes and starts the bot."""
    
    # 0. Create database tables
    logging.info("Creating database tables...")
    await create_tables()
    logging.info("Tables created successfully.")

    # 1. Initialize Bot and Dispatcher
    bot = Bot(
        token=settings.BOT_TOKEN.get_secret_value(),
        default=DefaultBotProperties(parse_mode="HTML")
    )
    dp = Dispatcher(storage=MemoryStorage())

    # 2. Register middleware for providing database sessions to handlers
    dp.update.middleware(DbSessionMiddleware(session_pool=async_session_factory))

    # 3. Register all routers from the handlers package
    dp.include_router(start_router)
    dp.include_router(general_router)
    dp.include_router(sales_router)
    # ... other routers will be included here in the future

    # 4. Start the bot
    logging.info("Starting bot...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())