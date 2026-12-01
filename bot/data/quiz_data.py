from typing import Any

# 12 ta interaktiv savol — har bir javob tegishli kasbiy yo'nalishlarga ball qo'shadi
QUIZ_QUESTIONS: list[dict[str, Any]] = [
    {
        "id": 1,
        "question": "Bo‘sh vaqtingizda qaysi mashg‘ulot sizga ko‘proq zavq bag‘ishlaydi?",
        "options": [
            {"text": "💻 Kompyuter dasturlari, texnologiya va kod yozishni o‘rganish", "scores": {"it": 3, "engineering": 1}},
            {"text": "🎨 Rasm chizish, dizayn qilish yoki kreativ g‘oyalar o‘ylab topish", "scores": {"design": 3}},
            {"text": "💼 Biznes, pul hisob-kitobi va yangi loyihalar tuzish", "scores": {"business": 3}},
            {"text": "⚖️ Qonunlar, tarix yoki adolat haqidagi bahslarni kuzatish", "scores": {"legal": 3}},
        ],
    },
    {
        "id": 2,
        "question": "Maktab yoki o‘qishda qaysi fanlar sizga osonroq va qiziqroq tuyuladi?",
        "options": [
            {"text": "📐 Informatika, matematika va mantiqiy masalalar", "scores": {"it": 3, "business": 1}},
            {"text": "🧬 Biologiya, kimyo va inson salomatligi", "scores": {"medicine": 3}},
            {"text": "⚙️ Fizika, chizmachilik va texnik mexanizmlar", "scores": {"engineering": 3}},
            {"text": "📖 Adabiyot, chet tillari va jamiyatshunoslik", "scores": {"education": 2, "legal": 2, "other": 1}},
        ],
    },
    {
        "id": 3,
        "question": "Jamoada biror katta loyiha qilsangiz, qaysi vazifani tanlardingiz?",
        "options": [
            {"text": "🛠 Texnik qismni sozlash, ilova yoki tizim yaratish", "scores": {"it": 2, "engineering": 2}},
            {"text": "📊 Byudjetni hisoblash, reja tuzish va jamoani boshqarish", "scores": {"business": 3}},
            {"text": "✨ Taqdimot dizaynini chiroyli va tushunarli bezash", "scores": {"design": 3}},
            {"text": "🤝 Odamlarni birlashtirish, tushuntirish va kelishmovchiliklarni hal qilish", "scores": {"education": 2, "legal": 1, "other": 1}},
        ],
    },
    {
        "id": 4,
        "question": "Oдамlarga qaysi yo‘l bilan yordam berishni ko‘proq xohlaysiz?",
        "options": [
            {"text": "🩺 Ularning salomatligini tiklash va hayotini saqlab qolish orqali", "scores": {"medicine": 3}},
            {"text": "📚 Bilim berish, yo‘l-yo‘riq ko‘rsatish va ruhiy qo‘llab-quvvatlash orqali", "scores": {"education": 3}},
            {"text": "⚖️ Qonuniy huquqlarini himoya qilish va adolat o‘rnatish orqali", "scores": {"legal": 3}},
            {"text": "🚀 Hayotni yengillashtiruvchi qulay dastur yoki texnika yaratish orqali", "scores": {"it": 2, "engineering": 2}},
        ],
    },
    {
        "id": 5,
        "question": "Qaysi ish muhiti sizga ko‘proq mos keladi?",
        "options": [
            {"text": "💻 Tinch ofis yoki uydan turib xalqaro IT loyihalarda ishlash", "scores": {"it": 3, "design": 1}},
            {"text": "🏥 Zamonaviy shifoxona, klinika yoki ilmiy laboratoriya", "scores": {"medicine": 3, "other": 1}},
            {"text": "🏛 Sud zali, yuridik firma yoki diplomatik uchrashuvlar", "scores": {"legal": 3}},
            {"text": "✈️ Sayohatlar, odamlar bilan jonli muloqot va dinamik muhit", "scores": {"other": 3, "business": 1}},
        ],
    },
    {
        "id": 6,
        "question": "Muammoga duch kelganingizda uni qanday hal qilasiz?",
        "options": [
            {"text": "🔍 Raqamlar, faktlar va mantiqiy qadamlar bilan tahlil qilaman", "scores": {"it": 2, "business": 2}},
            {"text": "💡 Odatiy qoidalardan tashqariga chiqib, yangicha ijodiy yechim topaman", "scores": {"design": 3}},
            {"text": "🔧 Muammoning tuzilishini ochib, mexanik yoki amaliy usulda tuzataman", "scores": {"engineering": 3}},
            {"text": "📜 Qoidalar, qonunlar va adolat mezonlariga tayangan holda hal qilaman", "scores": {"legal": 3}},
        ],
    },
    {
        "id": 7,
        "question": "Sizdagi eng kuchli xarakter xususiyati qaysi?",
        "options": [
            {"text": "🎯 Mas'uliyat, aniqlik va mayda detallarga e'tiborlilik", "scores": {"medicine": 2, "business": 2}},
            {"text": "💬 Xushmuomalalik, sabr-toqat va boshqalarni tinglay olish", "scores": {"education": 3, "other": 1}},
            {"text": "🧠 Kuchli mantiq, texnik qiziqish va tez o‘rganish", "scores": {"it": 2, "engineering": 2}},
            {"text": "🎨 Go‘zallikni his qilish, did va tasavvur boyligi", "scores": {"design": 3}},
        ],
    },
    {
        "id": 8,
        "question": "Kelajakda qanday natija sizga eng katta faxr bag‘ishlaydi?",
        "options": [
            {"text": "📱 Millionlab odamlar foydalanadigan dastur yoki ilova yaratish", "scores": {"it": 3}},
            {"text": "🏢 O‘z biznesimni yo‘lga qo‘yib, ko‘plab ish o‘rinlari yaratish", "scores": {"business": 3}},
            {"text": "🩺 Og‘ir bemorga shifo ulashish yoki yangi dori kashf etish", "scores": {"medicine": 3}},
            {"text": "🏗 Zamonaviy bino, robot yoki foydali qurilma loyihalash", "scores": {"engineering": 3}},
        ],
    },
    {
        "id": 9,
        "question": "Qaysi turdagi maqola yoki videolarni ko‘proq tomosha qilasiz?",
        "options": [
            {"text": "🤖 Sun'iy intellekt, gadjetlar va dasturlash yangiliklari", "scores": {"it": 3, "engineering": 1}},
            {"text": "📈 Moliya, startaplar, marketing va muvaffaqiyatli tadbirkorlar", "scores": {"business": 3}},
            {"text": "🎭 Dizayn, san'at, gastronomiya va vizual loyihalar", "scores": {"design": 3}},
            {"text": "🌍 Chet tillari, psixologiya, ta'lim va xalqaro sayohatlar", "scores": {"education": 2, "other": 2}},
        ],
    },
    {
        "id": 10,
        "question": "Siz uchun ishda eng muhim omil nima?",
        "options": [
            {"text": "💰 Yuqori daromad, erkin grafik va global imkoniyatlar", "scores": {"it": 2, "business": 2}},
            {"text": "❤️ Jamiyatga foyda keltirish va insonlarga g‘amxo‘rlik qilish", "scores": {"medicine": 2, "education": 2}},
            {"text": "⚖️ Tartib-intizom, xolislik va yuksak nufuz", "scores": {"legal": 3}},
            {"text": "✨ Ijodiy erkinlik va o‘z g‘oyalarimni ro‘yobga chiqarish", "scores": {"design": 2, "other": 1, "engineering": 1}},
        ],
    },
    {
        "id": 11,
        "question": "Agar bir kunlik amaliyotga borish imkoningiz bo‘lsa, qayerni tanlardingiz?",
        "options": [
            {"text": "💻 Yirik IT-kompaniya ofisini", "scores": {"it": 3}},
            {"text": "🏥 Zamonaviy jarrohlik yoki diagnostika markazini", "scores": {"medicine": 3}},
            {"text": "🎨 Kreativ dizayn studiyasi yoki mashhur restoran oshxonasini", "scores": {"design": 3}},
            {"text": "🏭 Robototexnika laboratoriyasi yoki arxitektura byurosini", "scores": {"engineering": 3}},
        ],
    },
    {
        "id": 12,
        "question": "2030-yilda o‘zingizni qaysi rolda tasavvur qilasiz?",
        "options": [
            {"text": "🚀 Kuchli IT-mutaxassis, analitik yoki muvaffaqiyatli tadbirkor", "scores": {"it": 2, "business": 2}},
            {"text": "🩺 Tajribali shifokor, olim yoki xalqaro avia-mutaxassis", "scores": {"medicine": 2, "other": 2}},
            {"text": "⚖️ Nufuzli advokat, diplomat yoki sevimli ustoz-mentor", "scores": {"legal": 2, "education": 2}},
            {"text": "🎨 Taniqli dizayner, arxitektor yoki bosh muhandis", "scores": {"design": 2, "engineering": 2}},
        ],
    },
]

DIRECTION_DETAILS: dict[str, dict[str, str]] = {
    "it": {
        "name": "💻 IT va texnologiya",
        "careers": "Dasturchi, Kiberxavfsizlik mutaxassisi, Ma'lumotlar tahlilchisi",
        "reason": "Sizda mantiqiy tafakkur, texnologiyalarga qiziqish va tizimli muammolarni hal qilish qobiliyati kuchli."
    },
    "medicine": {
        "name": "🩺 Tibbiyot va biotexnologiya",
        "careers": "Shifokor, Biotexnolog, Farmatsevt",
        "reason": "Siz tabiiy fanlarga qiziqasiz, mas'uliyatlisiz va inson salomatligini asrashni oliy qadriyat deb bilasiz."
    },
    "business": {
        "name": "💼 Iqtisodiyot va biznes",
        "careers": "Buxgalter / Auditor, Tadbirkor, Digital Marketer",
        "reason": "Sizda moliyaviy tafakkur, boshqaruvchanlik, hisob-kitobda aniqlik va tashabbuskorlik yuqori."
    },
    "education": {
        "name": "📚 Ta'lim va psixologiya",
        "careers": "Zamonaviy O‘qituvchi, EdTech Mentor, Psixolog",
        "reason": "Siz odamlar bilan samimiy muloqot qila olasiz, sabr-toqatlisiz va boshqalarning o‘sishiga yordam berishdan ilhomlanasiz."
    },
    "design": {
        "name": "🎨 Dizayn va ijod",
        "careers": "UI/UX Dizayner, Grafik dizayner, Shef-oshpaz",
        "reason": "Sizda kuchli estetik did, boy tasavvur va nostandart ijodiy yechimlar yaratish salohiyati bor."
    },
    "engineering": {
        "name": "⚙️ Muhandislik va arxitektura",
        "careers": "Injener / Robototexnik, Arxitektor",
        "reason": "Siz texnik mexanizmlar, fizika, chizmalar va real dunyoda ishlaydigan tizimlarni qurishga moyilsiz."
    },
    "legal": {
        "name": "⚖️ Huquq va diplomatiya",
        "careers": "Advokat, Yurist, Diplomat, Sudya",
        "reason": "Siz adolatparvarsiz, qoidalar va dalillar bilan ishlashni yaxshi ko‘rasiz hamda ishonchli notiqlikka egasiz."
    },
    "other": {
        "name": "✨ Xalqaro servis va ilm-fan",
        "careers": "Styuardessa / Avia-hamroh, Ilmiy tadqiqotchi",
        "reason": "Siz dinamik muhit, chet tillari, sayohatlar yoki chuqur ilmiy izlanishlarga kuchli qiziqish bildirdingiz."
    },
}


def calculate_top_recommendations(answers: dict[str, int]) -> tuple[list[dict[str, Any]], dict[str, int]]:
    """Foydalanuvchi javoblari asosida barcha yo'nalishlarni hisoblaydi va TOP 3 tavsiyani qaytaradi."""
    scores: dict[str, int] = {key: 0 for key in DIRECTION_DETAILS.keys()}

    for q in QUIZ_QUESTIONS:
        selected_idx = answers.get(str(q["id"]))
        if selected_idx is None:
            continue
        if 0 <= selected_idx < len(q["options"]):
            option_scores = q["options"][selected_idx]["scores"]
            for direction, pts in option_scores.items():
                if direction in scores:
                    scores[direction] += pts

    max_possible = max(scores.values()) if any(scores.values()) else 1
    sorted_items = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    top_3: list[dict[str, Any]] = []
    for direction, score in sorted_items[:3]:
        info = DIRECTION_DETAILS[direction]
        pct = min(98, max(45, round((score / max_possible) * 95))) if score > 0 else 50
        top_3.append({
            "id": direction,
            "name": info["name"],
            "careers": info["careers"],
            "reason": info["reason"],
            "score": score,
            "match_pct": pct,
        })

    return top_3, scores
