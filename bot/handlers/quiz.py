from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.exceptions import TelegramBadRequest

from data import QUIZ_QUESTIONS, calculate_top_recommendations
from database import (
    ensure_user,
    save_quiz_progress,
    get_quiz_progress,
    clear_quiz_progress,
    save_quiz_result,
)
from keyboards import (
    BTN_QUIZ,
    get_quiz_question_keyboard,
    get_quiz_resume_keyboard,
    get_quiz_result_keyboard,
    get_back_to_main_inline,
)

router = Router(name="quiz")


def _format_question_text(q_index: int) -> str:
    q = QUIZ_QUESTIONS[q_index]
    total = len(QUIZ_QUESTIONS)
    filled = round(((q_index + 1) / total) * 10)
    bar = "🟪" * filled + "⬜" * (10 - filled)
    return (
        f"🎯 <b>Kasb Tanlash Testi</b>\n"
        f"📊 Savol: <b>{q_index + 1} / {total}</b>\n"
        f"{bar}\n\n"
        f"<b>{q['id']}. {q['question']}</b>\n\n"
        "<i>O‘zingizga eng mos variantni tanlang:</i>"
    )


def _format_results_text(top_3: list[dict]) -> str:
    medals = ["🥇", "🥈", "🥉"]
    lines = [
        "🎉 <b>Tabriklaymiz! Test muvaffaqiyatli yakunlandi!</b>\n",
        "Sizning javoblaringiz asosida eng mos kelishi mumkin bo‘lgan <b>3 ta kasb yo‘nalishi</b>:\n",
    ]
    for idx, item in enumerate(top_3):
        medal = medals[idx] if idx < len(medals) else "✨"
        lines.append(
            f"{medal} <b>{idx + 1}. {item['name']}</b> — <i>{item['match_pct']}% moslik</i>\n"
            f"   💼 <b>Kasblar:</b> {item['careers']}\n"
            f"   💡 <b>Nima uchun tavsiya qilindi:</b> {item['reason']}\n"
        )
    lines.append(
        "⚠️ <i>Eslatma: Ushbu natijalar aniq kasbiy tashxis emas, balki sizning hozirgi "
        "qiziqishlaringizga asoslangan taxminiy tavsiyadir. Yakuniy qarorni o‘z imkoniyatlaringiz "
        "va ustozlar maslahati bilan qabul qiling.</i>"
    )
    return "\n".join(lines)


async def _safe_edit_or_send(callback: CallbackQuery, text: str, reply_markup) -> None:
    if callback.message:
        try:
            await callback.message.edit_text(text, reply_markup=reply_markup)
        except TelegramBadRequest:
            await callback.message.answer(text, reply_markup=reply_markup)


@router.message(Command("test"))
@router.message(F.text == BTN_QUIZ)
async def start_quiz_entry(message: Message) -> None:
    user = message.from_user
    if not user:
        return
    ensure_user(user.id, user.full_name)

    progress = get_quiz_progress(user.id)
    if progress and progress["answers"]:
        answered = len(progress["answers"])
        total = len(QUIZ_QUESTIONS)
        await message.answer(
            f"⏸ Sizda yakunlanmagan test mavjud (<b>{answered} / {total}</b> savolga javob berilgan).\n\n"
            "Davom ettirasizmi yoki boshidan boshlaysizmi?",
            reply_markup=get_quiz_resume_keyboard(),
        )
        return

    save_quiz_progress(user.id, 0, {})
    await message.answer(
        _format_question_text(0),
        reply_markup=get_quiz_question_keyboard(0, QUIZ_QUESTIONS[0]["options"]),
    )


@router.callback_query(F.data == "quiz:resume")
async def resume_quiz_cb(callback: CallbackQuery) -> None:
    user = callback.from_user
    ensure_user(user.id, user.full_name)
    progress = get_quiz_progress(user.id)
    q_index = progress["current_index"] if progress else 0
    if q_index >= len(QUIZ_QUESTIONS):
        q_index = 0
    await _safe_edit_or_send(
        callback,
        _format_question_text(q_index),
        get_quiz_question_keyboard(q_index, QUIZ_QUESTIONS[q_index]["options"]),
    )
    await callback.answer()


@router.callback_query(F.data == "quiz:restart")
async def restart_quiz_cb(callback: CallbackQuery) -> None:
    user = callback.from_user
    ensure_user(user.id, user.full_name)
    save_quiz_progress(user.id, 0, {})
    await _safe_edit_or_send(
        callback,
        _format_question_text(0),
        get_quiz_question_keyboard(0, QUIZ_QUESTIONS[0]["options"]),
    )
    await callback.answer("Test yangidan boshlandi! 🎯")


@router.callback_query(F.data == "quiz:stop")
async def stop_quiz_cb(callback: CallbackQuery) -> None:
    clear_quiz_progress(callback.from_user.id)
    await _safe_edit_or_send(
        callback,
        "⏹ <b>Test to‘xtatildi.</b>\n"
        "Xohlagan vaqtingizda <b>«🎯 Kasb tanlash testi»</b> tugmasi orqali qaytadan boshlashingiz mumkin.",
        get_back_to_main_inline(),
    )
    await callback.answer("Test to‘xtatildi")


@router.callback_query(F.data.startswith("quiz:goto:"))
async def goto_question_cb(callback: CallbackQuery) -> None:
    try:
        q_index = int(callback.data.split(":")[2])
    except (IndexError, ValueError):
        await callback.answer("Xatolik yuz berdi", show_alert=True)
        return

    if not (0 <= q_index < len(QUIZ_QUESTIONS)):
        await callback.answer("Savol topilmadi", show_alert=True)
        return

    progress = get_quiz_progress(callback.from_user.id) or {"answers": {}}
    save_quiz_progress(callback.from_user.id, q_index, progress["answers"])
    await _safe_edit_or_send(
        callback,
        _format_question_text(q_index),
        get_quiz_question_keyboard(q_index, QUIZ_QUESTIONS[q_index]["options"]),
    )
    await callback.answer()


@router.callback_query(F.data.startswith("quiz:ans:"))
async def answer_question_cb(callback: CallbackQuery) -> None:
    parts = callback.data.split(":")
    try:
        q_index = int(parts[2])
        opt_index = int(parts[3])
    except (IndexError, ValueError):
        await callback.answer("Noto‘g‘ri tanlov", show_alert=True)
        return

    if not (0 <= q_index < len(QUIZ_QUESTIONS)):
        await callback.answer("Savol topilmadi", show_alert=True)
        return

    user = callback.from_user
    ensure_user(user.id, user.full_name)
    progress = get_quiz_progress(user.id) or {"current_index": q_index, "answers": {}}
    answers = progress["answers"]
    answers[str(QUIZ_QUESTIONS[q_index]["id"])] = opt_index

    next_index = q_index + 1
    if next_index < len(QUIZ_QUESTIONS):
        save_quiz_progress(user.id, next_index, answers)
        await _safe_edit_or_send(
            callback,
            _format_question_text(next_index),
            get_quiz_question_keyboard(next_index, QUIZ_QUESTIONS[next_index]["options"]),
        )
        await callback.answer()
    else:
        top_3, scores = calculate_top_recommendations(answers)
        save_quiz_result(user.id, answers, top_3, scores)
        await _safe_edit_or_send(
            callback,
            _format_results_text(top_3),
            get_quiz_result_keyboard(),
        )
        await callback.answer("Natijalar tayyor! 🎉")
