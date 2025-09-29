# src/database/repositories/user_repo.py
import logging
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.database.models.user import User
from src.utils.text_cleaner import clean_input

logger = logging.getLogger(__name__)

class UserRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def ensure_user_exists(
        self,
        user_id: int, # این user_id، شناسه تلگرام کاربر است
        full_name: str,
        username: str | None
    ) -> User: # نوع بازگشتی را به User تغییر دهید
        """
        اطمینان حاصل می‌کند که رکورد کاربر با استفاده از UPSERT در دیتابیس وجود دارد.
        شیء User را برمی‌گرداند، چه جدید ایجاد شده باشد و چه از قبل وجود داشته باشد.
        """
        logger.info(f"Ensuring user {user_id} exists using UPSERT.")
        
        cleaned_full_name = clean_input(full_name)
        cleaned_username = clean_input(username) if username else None

        # ساخت دستور INSERT ... ON CONFLICT DO NOTHING
        insert_stmt = pg_insert(User).values(
            user_id=user_id, # این user_id تلگرام است که در ستون user_id جدول users ذخیره می‌شود
            full_name=cleaned_full_name,
            username=cleaned_username
        ).on_conflict_do_nothing(
            index_elements=['user_id'] # بر اساس user_id (شناسه تلگرام) بررسی تکراری بودن را انجام می‌دهد
        )
        
        # اجرای UPSERT. اگر کاربر با این user_id تلگرام وجود نداشته باشد، آن را درج می‌کند.
        await self.session.execute(insert_stmt)
        
        # اکنون، رکورد کاربر را با استفاده از user_id (شناسه تلگرام) منحصر به فردش واکشی می‌کنیم
        # تا 'id' (کلید اصلی دیتابیس) آن را بدست آوریم.
        # پس از UPSERT، کاربر قطعاً وجود دارد.
        select_stmt = select(User).where(User.user_id == user_id)
        result = await self.session.execute(select_stmt)
        user = result.scalar_one() # scalar_one() تضمین می‌کند که یک نتیجه برگردانده شود.
        
        logger.info(f"UPSERT و واکشی برای کاربر {user_id} تکمیل شد. کلید اصلی دیتابیس کاربر: {user.id}")
        return user # شیء User را برگردانید