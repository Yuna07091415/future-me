from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from config import SITE_URL
from data.careers_data import CAREERS_CATALOG

# Reply keyboard tugma matnlari
BTN_QUIZ = "🎯 Kasb tanlash testi"
BTN_CAREERS = "💡 Kasblar haqida"
BTN_TIPS = "📚 Foydali maslahatlar"
BTN_SITE = "🌐 Future Me saytiga o'tish"
BTN_PROFILE = "👤 Mening profilim"
BTN_ABOUT = "ℹ️ Loyiha haqida"
BTN_MAIN_MENU = "⬅️ Bosh menyu"


def get_main_reply_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=BTN_QUIZ), KeyboardButton(text=BTN_CAREERS)],
            [KeyboardButton(text=BTN_TIPS), KeyboardButton(text=BTN_SITE)],
            [KeyboardButton(text=BTN_PROFILE), KeyboardButton(text=BTN_ABOUT)],
        ],
        resize_keyboard=True,
        input_field_placeholder="Bo‘limni tanlang...",
    )


def get_back_to_main_inline() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=BTN_MAIN_MENU, callback_data="menu:main")]
        ]
    )


def get_site_inline_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🌐 Future Me saytini ochish", url=SITE_URL)],
            [InlineKeyboardButton(text=BTN_MAIN_MENU, callback_data="menu:main")],
        ]
    )


def get_quiz_question_keyboard(q_index: int, options: list[dict]) -> InlineKeyboardMarkup:
    letters = ["A", "B", "C", "D"]
    rows = []
    for idx, opt in enumerate(options):
        letter = letters[idx] if idx < len(letters) else str(idx + 1)
        rows.append([
            InlineKeyboardButton(
                text=f"{letter}) {opt['text']}",
                callback_data=f"quiz:ans:{q_index}:{idx}",
            )
        ])

    control_row = []
    if q_index > 0:
        control_row.append(
            InlineKeyboardButton(text="⬅️ Oldingi", callback_data=f"quiz:goto:{q_index - 1}")
        )
    control_row.append(
        InlineKeyboardButton(text="🔄 Qayta boshlash", callback_data="quiz:restart")
    )
    rows.append(control_row)

    rows.append([
        InlineKeyboardButton(text="⏹ Testni to‘xtatish", callback_data="quiz:stop"),
        InlineKeyboardButton(text=BTN_MAIN_MENU, callback_data="menu:main"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def get_quiz_resume_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="▶️ Testni davom ettirish", callback_data="quiz:resume")],
            [InlineKeyboardButton(text="🔄 Qaytadan boshlash", callback_data="quiz:restart")],
            [InlineKeyboardButton(text=BTN_MAIN_MENU, callback_data="menu:main")],
        ]
    )


def get_quiz_result_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="💡 Kasblar katalogini ko‘rish", callback_data="careers:list")],
            [InlineKeyboardButton(text="🌐 Saytda 2030 Reja tuzish", url=f"{SITE_URL}/roadmap")],
            [InlineKeyboardButton(text="🔄 Testni qayta ishlash", callback_data="quiz:restart")],
            [InlineKeyboardButton(text=BTN_MAIN_MENU, callback_data="menu:main")],
        ]
    )


def get_categories_keyboard() -> InlineKeyboardMarkup:
    rows = []
    for i in range(0, len(CAREERS_CATALOG), 2):
        pair = CAREERS_CATALOG[i:i + 2]
        rows.append([
            InlineKeyboardButton(text=cat["name"], callback_data=f"cat:{cat['id']}")
            for cat in pair
        ])
    rows.append([InlineKeyboardButton(text=BTN_MAIN_MENU, callback_data="menu:main")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def get_careers_in_category_keyboard(category: dict) -> InlineKeyboardMarkup:
    rows = []
    for career in category["careers"]:
        rows.append([
            InlineKeyboardButton(
                text=f"✨ {career['name']}",
                callback_data=f"career:{career['id']}",
            )
        ])
    rows.append([
        InlineKeyboardButton(text="⬅️ Kategoriyalar", callback_data="careers:list"),
        InlineKeyboardButton(text=BTN_MAIN_MENU, callback_data="menu:main"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def get_career_detail_keyboard(category_id: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🌐 Saytda batafsil ko‘rish", url=f"{SITE_URL}/careers")],
            [
                InlineKeyboardButton(text="⬅️ Orqaga", callback_data=f"cat:{category_id}"),
                InlineKeyboardButton(text=BTN_MAIN_MENU, callback_data="menu:main"),
            ],
        ]
    )


def get_tips_keyboard(current_index: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🔄 Yana bir maslahat", callback_data=f"tips:next:{current_index}")],
            [InlineKeyboardButton(text="🌐 Saytga o'tish", url=SITE_URL)],
            [InlineKeyboardButton(text=BTN_MAIN_MENU, callback_data="menu:main")],
        ]
    )


def get_profile_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✏️ Ismni o‘zgartirish", callback_data="profile:edit_name"),
                InlineKeyboardButton(text="🎂 Yoshni kiritish", callback_data="profile:edit_age"),
            ],
            [InlineKeyboardButton(text="✨ Qiziqishlarni tahrirlash", callback_data="profile:edit_interests")],
            [InlineKeyboardButton(text="🎯 Testni boshlash / qayta ishlash", callback_data="quiz:restart")],
            [InlineKeyboardButton(text=BTN_MAIN_MENU, callback_data="menu:main")],
        ]
    )


def get_age_skip_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="⏭ O‘tkazib yuborish (ixtiyoriy)", callback_data="profile:skip_age")],
            [InlineKeyboardButton(text="❌ Bekor qilish", callback_data="profile:cancel")],
        ]
    )
