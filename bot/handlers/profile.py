from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, CallbackQuery

from database import ensure_user, get_user_profile, update_user_profile
from keyboards import (
    BTN_PROFILE,
    get_profile_keyboard,
    get_age_skip_keyboard,
    get_main_reply_keyboard,
)

router = Router(name="profile")


class ProfileEditState(StatesGroup):
    waiting_name = State()
    waiting_age = State()
    waiting_interests = State()


def _format_profile_text(profile: dict) -> str:
    age_text = f"{profile['age']} yosh" if profile["age"] is not None else "Ko‘rsatilmagan"
    test_status = "✅ Topshirilgan" if profile["has_taken_test"] else "❌ Hali topshirilmagan"

    if profile["top_careers"]:
        results_lines = "\n".join(
            f"   {idx + 1}. <b>{item['name']}</b> ({item['match_pct']}%)"
            for idx, item in enumerate(profile["top_careers"])
        )
    else:
        results_lines = "   <i>Hali natija mavjud emas.</i>"

    return (
        "👤 <b>Mening Profilim</b>\n\n"
        f"🏷 <b>Ism:</b> {profile['full_name']}\n"
        f"🎂 <b>Yosh:</b> {age_text}\n"
        f"✨ <b>Qiziqishlar:</b> {profile['interests']}\n"
        f"📝 <b>Kasb tanlash testi:</b> {test_status}\n\n"
        f"🏆 <b>Test natijalari:</b>\n{results_lines}"
    )


@router.message(Command("profile"))
@router.message(F.text == BTN_PROFILE)
async def show_profile_msg(message: Message, state: FSMContext) -> None:
    await state.clear()
    user = message.from_user
    if not user:
        return
    ensure_user(user.id, user.full_name)
    profile = get_user_profile(user.id)
    await message.answer(
        _format_profile_text(profile),
        reply_markup=get_profile_keyboard(),
    )


@router.callback_query(F.data == "profile:edit_name")
async def edit_name_start(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(ProfileEditState.waiting_name)
    if callback.message:
        await callback.message.answer("✏️ Yangi ismingizni yozib yuboring:")
    await callback.answer()


@router.message(ProfileEditState.waiting_name)
async def edit_name_save(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()
    if len(text) < 2 or len(text) > 80:
        await message.answer("⚠️ Iltimos, to‘g‘ri ism kiriting (kamida 2 ta belgi).")
        return

    update_user_profile(message.from_user.id, full_name=text)
    await state.clear()
    profile = get_user_profile(message.from_user.id)
    await message.answer("✅ Ismingiz muvaffaqiyatli yangilandi!", reply_markup=get_main_reply_keyboard())
    await message.answer(_format_profile_text(profile), reply_markup=get_profile_keyboard())


@router.callback_query(F.data == "profile:edit_age")
async def edit_age_start(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(ProfileEditState.waiting_age)
    if callback.message:
        await callback.message.answer(
            "🎂 Yoshingizni raqamda kiriting (masalan: <code>17</code>):",
            reply_markup=get_age_skip_keyboard(),
        )
    await callback.answer()


@router.callback_query(F.data == "profile:skip_age")
async def edit_age_skip(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    update_user_profile(callback.from_user.id, age=None)
    profile = get_user_profile(callback.from_user.id)
    if callback.message:
        await callback.message.answer(
            _format_profile_text(profile),
            reply_markup=get_profile_keyboard(),
        )
    await callback.answer("Yosh maydoni bo‘sh qoldirildi")


@router.callback_query(F.data == "profile:cancel")
async def edit_cancel(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    if callback.message:
        await callback.message.answer("❌ Tahrirlash bekor qilindi.", reply_markup=get_main_reply_keyboard())
    await callback.answer()


@router.message(ProfileEditState.waiting_age)
async def edit_age_save(message: Message, state: FSMContext) -> None:
    raw = (message.text or "").strip()
    if not raw.isdigit() or not (7 <= int(raw) <= 99):
        await message.answer("⚠️ Iltimos, 7 dan 99 gacha bo‘lgan to‘g‘ri yosh kiriting.")
        return

    update_user_profile(message.from_user.id, age=int(raw))
    await state.clear()
    profile = get_user_profile(message.from_user.id)
    await message.answer("✅ Yoshingiz saqlandi!", reply_markup=get_main_reply_keyboard())
    await message.answer(_format_profile_text(profile), reply_markup=get_profile_keyboard())


@router.callback_query(F.data == "profile:edit_interests")
async def edit_interests_start(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(ProfileEditState.waiting_interests)
    if callback.message:
        await callback.message.answer(
            "✨ Qaysi sohalarga qiziqasiz? Yozib yuboring\n"
            "(Masalan: <i>Dasturlash, ingliz tili, dizayn</i>):"
        )
    await callback.answer()


@router.message(ProfileEditState.waiting_interests)
async def edit_interests_save(message: Message, state: FSMContext) -> None:
    text = (message.text or "").strip()
    if len(text) < 2 or len(text) > 200:
        await message.answer("⚠️ Iltimos, qiziqishlaringizni qisqacha yozing (2–200 belgi).")
        return

    update_user_profile(message.from_user.id, interests=text)
    await state.clear()
    profile = get_user_profile(message.from_user.id)
    await message.answer("✅ Qiziqishlaringiz yangilandi!", reply_markup=get_main_reply_keyboard())
    await message.answer(_format_profile_text(profile), reply_markup=get_profile_keyboard())
