# src/bot/handlers/sales_handlers.py

from aiogram import Router, F, types

sales_router = Router()

@sales_router.callback_query(F.data == "sales:add")
async def add_sale_callback_handler(callback: types.CallbackQuery):
    """
    Handles the callback for the 'Add Sale/Purchase' inline button.
    It provides an initial response and prepares for the next step.
    """
    # Acknowledge the callback to remove the loading icon.
    await callback.answer("در حال آماده‌سازی فرم ثبت...")

    # Edit the original message to provide feedback.
    await callback.message.edit_text(
        text="این بخش در حال توسعه است. به زودی می‌توانید خرید و فروش خود را ثبت کنید. 🚀",
    )