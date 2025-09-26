# src/services/user_service.py
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.database.models.user import User

async def get_or_create_user(
    session: AsyncSession, 
    user_id: int, 
    full_name: str, 
    username: str | None
) -> tuple[User, bool]:
    """
Searches for a user by Telegram ID.
If it doesn't exist, creates a new user.
Returns a tuple containing the user object and a boolean (indicating whether the new user was created or not).
    """
    # 1. جستجو برای کاربر موجود
    stmt = select(User).where(User.user_id == user_id)
    result = await session.execute(stmt)
    user = result.scalar_one_or_none()
    
    if user is None:
        new_user = User(
            user_id=user_id,
            full_name=full_name,
            username=username
        )
        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)
        return new_user, True 
        
    return user, False 