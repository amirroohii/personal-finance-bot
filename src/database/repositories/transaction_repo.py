# src/database/repositories/transaction_repo.py

from datetime import date
from sqlalchemy.ext.asyncio import AsyncSession

from src.database.models.transaction import Transaction, TransactionType

class TransactionRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add_transaction(
        self,
        user_id: int,
        type: TransactionType,
        title: str,
        amount: int,
        transaction_date: date
    ) -> Transaction:
        """
        Creates a new transaction record in the database.
        """
        new_transaction = Transaction(
            user_id=user_id,
            type=type,
            title=title,
            amount=amount,
            transaction_date=transaction_date
        )
        self.session.add(new_transaction)
        # The commit will be handled by the middleware at the end of the request
        # for better transaction management. For now, we can flush to get the ID.
        await self.session.flush() 
        return new_transaction