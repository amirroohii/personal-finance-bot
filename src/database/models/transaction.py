# src/database/models/transaction.py

import enum
from datetime import date
from sqlalchemy import String, BigInteger, Date, Enum, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base
from .user import User 

# An Enum provides data integrity for the transaction type
class TransactionType(enum.Enum):
    SALE = "sale"
    PURCHASE = "purchase"

class Transaction(Base):
    __tablename__ = 'transactions'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    
    # Foreign key to link with the User table
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete="CASCADE"))
    
    type: Mapped[TransactionType] = mapped_column(Enum(TransactionType), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    amount: Mapped[int] = mapped_column(BigInteger, nullable=False)
    transaction_date: Mapped[date] = mapped_column(Date, nullable=False)

    # Automatically set the creation timestamp on the database side
    created_at: Mapped[date] = mapped_column(Date, server_default=func.now())

    # Establish a bidirectional relationship with the User model
    user: Mapped["User"] = relationship(back_populates="transactions")