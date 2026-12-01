import random
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.exceptions import TelegramBadRequest

from data import USEFUL_TIPS
from keyboards import BTN_TIPS, get_tips_keyboard

router = Router(name="tips")


def _format_tip_text(index: int) -> str:
    tip = USEFUL_TIPS[index]
    return (
        "📚 <b>Foydali Maslahat</b>\n\n"
        f"<b>{tip['title']}</b>\n\n"
        f"{tip['body']}\n\n"
        f"<i>({index + 1} / {len(USEFUL_TIPS)})</i>"
    )


@router.message(Command("tips"))
@router.message(F.text == BTN_TIPS)
async def show_tip_msg(message: Message) -> None:
    idx = random.randrange(len(USEFUL_TIPS))
    await message.answer(_format_tip_text(idx), reply_markup=get_tips_keyboard(idx))


@router.callback_query(F.data.startswith("tips:next:"))
async def next_tip_cb(callback: CallbackQuery) -> None:
    try:
        current_idx = int(callback.data.split(":")[2])
    except (IndexError, ValueError):
        current_idx = 0

    next_idx = (current_idx + 1) % len(USEFUL_TIPS)
    if callback.message:
        try:
            await callback.message.edit_text(
                _format_tip_text(next_idx),
                reply_markup=get_tips_keyboard(next_idx),
            )
        except TelegramBadRequest:
            await callback.message.answer(
                _format_tip_text(next_idx),
                reply_markup=get_tips_keyboard(next_idx),
            )
    await callback.answer()
