# src/bot/handlers/sales_handlers.py (نسخه کامل و به‌روز شده)

from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext

from src.bot.states.sales_states import SaleForm
from src.utils.html import bold, escape

sales_router = Router()


# --- 1. Handler to START the FSM process (Now handles BOTH sale and purchase) ---
@sales_router.callback_query(F.data.startswith("transaction:add:"))
async def start_add_transaction_handler(callback: types.CallbackQuery, state: FSMContext):
    """
    Starts the process of adding a new transaction (sale or purchase).
    Saves the transaction type to the state and enters 'awaiting_title'.
    """
    # Extract transaction type ('sale' or 'purchase') from callback_data
    transaction_type = callback.data.split(':')[-1]
    
    # Save the type to state data for later use
    await state.update_data(transaction_type=transaction_type)
    
    transaction_type_fa = "فروش" if transaction_type == "sale" else "خرید"
    
    await callback.answer()
    await callback.message.edit_text(f"لطفاً عنوان {bold(transaction_type_fa)} را وارد کنید:")
    
    # Set the user's state to awaiting_title
    await state.set_state(SaleForm.awaiting_title)


# --- 2. Handler for the 'awaiting_title' state (No change needed) ---
@sales_router.message(SaleForm.awaiting_title)
async def process_transaction_title_handler(message: types.Message, state: FSMContext):
    """
    Processes the title and transitions to the 'awaiting_amount' state.
    """
    await state.update_data(title=message.text)
    await message.answer("عالی! حالا مبلغ را وارد کنید (فقط عدد به تومان):")
    await state.set_state(SaleForm.awaiting_amount)


# --- 3. Handler for the 'awaiting_amount' state (Final Step, updated summary) ---
@sales_router.message(SaleForm.awaiting_amount)
async def process_transaction_amount_handler(message: types.Message, state: FSMContext):
    """
    Processes the amount, shows a summary including transaction type, and clears the state.
    """
    if not message.text.isdigit():
        await message.answer("ورودی نامعتبر است. لطفاً مبلغ را فقط به صورت عدد وارد کنید:")
        return

    await state.update_data(amount=int(message.text))
    user_data = await state.get_data()
    
    # Get transaction type from state data
    transaction_type = user_data.get('transaction_type')
    transaction_type_fa = "فروش" if transaction_type == "sale" else "خرید"
    
    safe_title = escape(user_data.get('title', 'بدون عنوان'))
    formatted_amount = f"{user_data.get('amount', 0):,}"

    await message.answer(
        f"✅ ثبت موقت {bold(transaction_type_fa)} انجام شد:\n\n"
        f"- عنوان: {bold(safe_title)}\n"
        f"- مبلغ: {bold(f'{formatted_amount} تومان')}\n\n"
        f"در مرحله بعد، این اطلاعات در دیتابیس ذخیره خواهد شد."
    )
    
    await state.clear()