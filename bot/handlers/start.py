from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from config import SITE_URL
from database import ensure_user
from keyboards import (
    BTN_SITE,
    BTN_ABOUT,
    BTN_MAIN_MENU,
    get_main_reply_keyboard,
    get_site_inline_keyboard,
    get_back_to_main_inline,
)

router = Router(name="start")

WELCOME_TEXT = (
    "Assalomu alaykum! 💜\n"
    "<b>Future Me</b> botiga xush kelibsiz!\n"
    "Kelajagingizni kashf qilishni biz bilan boshlang."
)


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.clear()
    user = message.from_user
    if user:
        ensure_user(user.id, user.full_name)
    await message.answer(
        WELCOME_TEXT,
        reply_markup=get_main_reply_keyboard(),
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    text = (
        "📖 <b>Future Me Bot — Yordam</b>\n\n"
        "Quyidagi tugmalar orqali barcha bo‘limlardan foydalanishingiz mumkin:\n"
        "• 🎯 <b>Kasb tanlash testi</b> — 12 ta savoldan iborat interaktiv test\n"
        "• 💡 <b>Kasblar haqida</b> — 8 ta soha bo‘yicha batafsil katalog\n"
        "• 📚 <b>Foydali maslahatlar</b> — rivojlanish va ta'lim bo‘yicha tavsiyalar\n"
        "• 👤 <b>Mening profilim</b> — ism, yosh, qiziqishlar va test natijalari\n"
        "• 🌐 <b>Future Me saytiga o'tish</b> — 2030 yo‘l xaritasi va kengaytirilgan platforma"
    )
    await message.answer(text, reply_markup=get_back_to_main_inline())


@router.message(F.text == BTN_MAIN_MENU)
async def back_to_main_msg(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        "🏠 <b>Bosh menyuga qaytdingiz.</b>\nKerakli bo‘limni tanlang:",
        reply_markup=get_main_reply_keyboard(),
    )


@router.callback_query(F.data == "menu:main")
async def back_to_main_cb(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    if callback.message:
        await callback.message.answer(
            "🏠 <b>Bosh menyu</b>\nQuyidagi tugmalardan birini tanlang:",
            reply_markup=get_main_reply_keyboard(),
        )
    await callback.answer()


@router.message(F.text == BTN_SITE)
async def open_site_handler(message: Message) -> None:
    text = (
        "🌐 <b>Future Me — Rasmiy Veb-Platforma</b>\n\n"
        "Saytimizda siz:\n"
        "• 22+ zamonaviy kasblarning to‘liq katalogini ko‘rishingiz,\n"
        "• 7-vektorli kengaytirilgan test topshirishingiz,\n"
        "• <b>Future Vision 2030</b> (3 yillik yo‘l xaritasi) tuzishingiz,\n"
        "• Shaxsiy maqsadlaringizni belgilab borishingiz mumkin.\n\n"
        f"🔗 Havola: {SITE_URL}"
    )
    await message.answer(text, reply_markup=get_site_inline_keyboard())


@router.message(F.text == BTN_ABOUT)
async def about_project_handler(message: Message) -> None:
    text = (
        "ℹ️ <b>Future Me Loyihasi Haqida</b>\n\n"
        "💜 <b>Future Me</b> — yoshlar va o‘quvchilarga o‘z qiziqishlari, "
        "qobiliyatlari va kuchli tomonlarini aniqlab, 2030-yilga mos kelajak kasbini "
        "tanlashda yordam beruvchi innovatsion platforma.\n\n"
        "✨ <i>\"Your Future Starts With One Decision.\"</i>\n"
        "(O‘z kelajaging bitta qarordan boshlanadi.)\n\n"
        f"🌐 Rasmiy sayt: {SITE_URL}\n"
        "🤖 Telegram bot: @future_me7_bot"
    )
    await message.answer(text, reply_markup=get_site_inline_keyboard())
