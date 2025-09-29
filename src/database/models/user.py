# src/database/models/user.py
from sqlalchemy import BigInteger, String
from sqlalchemy.orm import (
    Mapped, mapped_column,relationship
)
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .transaction import Transaction

from src.database.models.base import Base

class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(255))
    username: Mapped[str | None] = mapped_column(String(100))
    # A user can have many transactions.
    transactions: Mapped[list["Transaction"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )