# src/bot/states/sales_states.py

from aiogram.fsm.state import StatesGroup, State

class SaleForm(StatesGroup):
    """
    Defines the states for the multi-step process of adding a sale/purchase.
    """
    awaiting_title = State()  # State for waiting for the transaction title
    awaiting_amount = State() # State for waiting for the transaction amount
    awaiting_date = State()