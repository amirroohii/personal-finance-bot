# src/bot/handlers/sales_handlers.py (نسخه نهایی با UPSERT)

import logging
import jdatetime
from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession

from src.bot.states.sales_states import SaleForm
from src.database.models.transaction import TransactionType
from src.database.repositories.transaction_repo import TransactionRepo
from src.database.repositories.user_repo import UserRepo
from src.utils.date_parser import parse_date_input
from src.utils.html import bold, escape

logger = logging.getLogger(__name__)
sales_router = Router()

# هندلرهای ۱، ۲ و ۳ بدون تغییر باقی می‌مانند
@sales_router.callback_query(F.data.startswith("transaction:add:"))
async def start_add_transaction_handler(callback: types.CallbackQuery, state: FSMContext):
    transaction_type = callback.data.split(':')[-1]
    await state.update_data(transaction_type=transaction_type)
    transaction_type_fa = "فروش" if transaction_type == "sale" else "خرید"
    await callback.answer()
    await callback.message.edit_text(f"لطفاً عنوان {bold(transaction_type_fa)} را وارد کنید:")
    await state.set_state(SaleForm.awaiting_title)

@sales_router.message(SaleForm.awaiting_title)
async def process_transaction_title_handler(message: types.Message, state: FSMContext):
    await state.update_data(title=message.text)
    await message.answer("عالی! حالا مبلغ را وارد کنید (فقط عدد به تومان):")
    await state.set_state(SaleForm.awaiting_amount)

@sales_router.message(SaleForm.awaiting_amount)
async def process_transaction_amount_handler(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("ورودی نامعتبر است. لطفاً مبلغ را فقط به صورت عدد وارد کنید:")
        return
    await state.update_data(amount=int(message.text))
    await message.answer(
        "خیلی هم خوب. حالا تاریخ را وارد کن.\n\n"
        f"می‌توانی بنویسی {bold('امروز')} یا تاریخ را به فرمت {bold('1403/07/08')} وارد کنی."
    )
    await state.set_state(SaleForm.awaiting_date)

# --- 4. Handler for Date and DB Saving (مهم‌ترین تغییر) ---

@sales_router.message(SaleForm.awaiting_date)
async def process_transaction_date_handler(message: types.Message, state: FSMContext, session: AsyncSession):
    parsed_date = parse_date_input(message.text)
    if not parsed_date:
        await message.answer("فرمت تاریخ نامعتبر است. لطفاً از کلمه 'امروز' یا فرمت 'YYYY/MM/DD' استفاده کن.")
        return
    await state.update_data(transaction_date=parsed_date)
    user_data = await state.get_data()
    telegram_user_id = message.from_user.id # شناسه تلگرام کاربر
    
    try:
        # --- 💡💡💡 راه حل قطعی: استفاده از UPSERT 💡💡💡 ---
        # 1. تضمین وجود کاربر در سطح دیتابیس و دریافت شیء کاربر
        user_repo = UserRepo(session)
        # فراخوانی ensure_user_exists برای دریافت شیء User، که شامل 'id' (کلید اصلی دیتابیس) است
        user_db_object = await user_repo.ensure_user_exists(
            user_id=telegram_user_id, # شناسه تلگرام
            full_name=message.from_user.full_name,
            username=message.from_user.username,
        )
        
        # 2. اضافه کردن تراکنش با استفاده از user_db_object.id (کلید اصلی جدول users)
        transaction_repo = TransactionRepo(session)
        await transaction_repo.add_transaction(
            user_id=user_db_object.id, # <--- تغییر حیاتی: از کلید اصلی دیتابیس ('id') استفاده کنید
            type=TransactionType(user_data.get("transaction_type")),
            title=user_data.get("title"),
            amount=user_data.get("amount"),
            transaction_date=user_data.get("transaction_date"),
        )
        
        # 3. کامیت کردن هر دو عملیات با هم
        await session.commit()
        # ----------------------------------------------------
        
        logger.info(f"Atomically committed transaction for user {telegram_user_id}.")
        # ... (بقیه کد برای پیام موفقیت)
        transaction_type_fa = "فروش" if user_data.get("transaction_type") == "sale" else "خرید"
        safe_title = escape(user_data.get("title", ""))
        formatted_amount = f"{user_data.get('amount', 0):,}"
        display_date = jdatetime.date.fromgregorian(date=parsed_date).strftime("%Y/%m/%d")
        await message.answer(
            f"✅ {bold(transaction_type_fa)} با موفقیت در سیستم ثبت شد.\n\n"
            f"- عنوان: {bold(safe_title)}\n"
            f"- مبلغ: {bold(f'{formatted_amount} تومان')}\n"
            f"- تاریخ: {bold(display_date)}"
        )
    except Exception as e:
        logger.error(f"Failed to save transaction for user {telegram_user_id}. Rolling back.", exc_info=True)
        await message.answer("خطایی در ذخیره اطلاعات رخ داد. لطفاً دوباره تلاش کنید.")
        await session.rollback()
    finally:
        await state.clear()