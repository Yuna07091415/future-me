from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.exceptions import TelegramBadRequest

from data import get_category_by_id, get_career_by_id
from keyboards import (
    BTN_CAREERS,
    get_categories_keyboard,
    get_careers_in_category_keyboard,
    get_career_detail_keyboard,
)

router = Router(name="careers")


async def _safe_edit_or_send(callback: CallbackQuery, text: str, reply_markup) -> None:
    if callback.message:
        try:
            await callback.message.edit_text(text, reply_markup=reply_markup)
        except TelegramBadRequest:
            await callback.message.answer(text, reply_markup=reply_markup)


@router.message(Command("careers"))
@router.message(F.text == BTN_CAREERS)
async def show_categories_msg(message: Message) -> None:
    await message.answer(
        "💡 <b>Kasblar Katalogi</b>\n\n"
        "Qiziqtirgan yo‘nalishingizni tanlang va zamonaviy kasblar bilan tanishing:",
        reply_markup=get_categories_keyboard(),
    )


@router.callback_query(F.data == "careers:list")
async def show_categories_cb(callback: CallbackQuery) -> None:
    await _safe_edit_or_send(
        callback,
        "💡 <b>Kasblar Katalogi</b>\n\n"
        "Qiziqtirgan yo‘nalishingizni tanlang va zamonaviy kasblar bilan tanishing:",
        get_categories_keyboard(),
    )
    await callback.answer()


@router.callback_query(F.data.startswith("cat:"))
async def show_category_careers_cb(callback: CallbackQuery) -> None:
    cat_id = callback.data.split(":", 1)[1]
    category = get_category_by_id(cat_id)
    if not category:
        await callback.answer("Kategoriya topilmadi", show_alert=True)
        return

    text = (
        f"📂 <b>{category['name']}</b>\n\n"
        "Ushbu yo‘nalishdagi kasblardan birini tanlang:"
    )
    await _safe_edit_or_send(callback, text, get_careers_in_category_keyboard(category))
    await callback.answer()


@router.callback_query(F.data.startswith("career:"))
async def show_career_detail_cb(callback: CallbackQuery) -> None:
    career_id = callback.data.split(":", 1)[1]
    career = get_career_by_id(career_id)
    if not career:
        await callback.answer("Kasb ma'lumotlari topilmadi", show_alert=True)
        return

    text = (
        f"✨ <b>{career['name']}</b>\n"
        f"<i>Bo‘lim: {career['category_name']}</i>\n\n"
        f"📌 <b>Qisqacha ta'rifi:</b>\n{career['description']}\n\n"
        f"🛠 <b>Nimalar bilan shug‘ullanadi:</b>\n{career['tasks']}\n\n"
        f"🧠 <b>Kerakli bilim va ko‘nikmalar:</b>\n{career['skills']}\n\n"
        f"🎓 <b>Qayerda o‘rganish mumkin:</b>\n{career['where_to_learn']}\n\n"
        f"🚀 <b>Kelajakdagi imkoniyatlari:</b>\n{career['future_opportunities']}"
    )
    await _safe_edit_or_send(
        callback,
        text,
        get_career_detail_keyboard(career["category_id"]),
    )
    await callback.answer()
