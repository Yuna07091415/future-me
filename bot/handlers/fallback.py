from aiogram import Router
from aiogram.types import Message
from keyboards import get_main_reply_keyboard

router = Router(name="fallback")


@router.message()
async def unknown_message_handler(message: Message) -> None:
    await message.answer(
        "🤔 Kechirasiz, bu buyruq yoki xabarni tushunmadim.\n\n"
        "Quyidagi asosiy menyu tugmalaridan birini tanlang yoki /start buyrug‘ini bosing:",
        reply_markup=get_main_reply_keyboard(),
    )
