# 🤖 Future Me Telegram Bot (`@future_me7_bot`)

**Future Me** platformasining rasmiy Telegram yordamchi boti (`aiogram 3.x` + `SQLite`).

## 📁 Tuzilishi
```
bot/
├── main.py             # Botni ishga tushirish nuqtasi va xatolarni boshqarish
├── config.py           # .env dan xavfsiz sozlamalarni yuklash
├── requirements.txt    # Kerakli Python kutubxonalari
├── .env.example        # Sozlama namunasi
├── database/
│   └── db.py           # SQLite jadvallari (users, quiz_sessions, quiz_results)
├── data/
│   ├── careers_data.py # 8 ta kategoriya va batafsil kasblar katalogi
│   ├── quiz_data.py    # 12 ta savoldan iborat kasb tanlash testi va hisoblagich
│   └── tips_data.py    # Foydali maslahatlar to‘plami
├── keyboards/
│   └── menus.py        # Bosh menyu, inline test, katalog va profil tugmalari
└── handlers/
    ├── start.py        # /start, /help, sayt va loyiha haqida
    ├── quiz.py         # Interaktiv test, to‘xtatish/davom ettirish va natija
    ├── careers.py      # Kasblar katalogi va batafsil ko‘rish
    ├── tips.py         # Foydali maslahatlar va "Yana bir maslahat"
    ├── profile.py      # Profilni ko‘rish va tahrirlash (ism, yosh, qiziqishlar)
    └── fallback.py     # Noto‘g‘ri xabarlar uchun tushunarli javob
```

## 🚀 Mahalliy (Kompyuterda) Ishga Tushirish

1. `bot/` papkasiga kiring:
   ```bash
   cd bot
   ```
2. Kutubxonlarni o‘rnating:
   ```bash
   pip install -r requirements.txt
   ```
3. `.env.example` dan `.env` yarating va tokenni kiriting:
   ```env
   BOT_TOKEN=sizning_bot_tokeningiz
   ADMIN_ID=sizning_telegram_id
   SITE_URL=https://futureme7.netlify.app
   DB_PATH=future_me.db
   ```
4. Botni ishga tushiring:
   ```bash
   python main.py
   ```

## ☁️ Serverda (VPS / Railway / Render) Joylashtirish

* **Railway / Render (Worker)**:
  * Root directory: `bot`
  * Build command: `pip install -r requirements.txt`
  * Start command: `python main.py`
  * Environment Variables bo‘limiga `BOT_TOKEN`, `ADMIN_ID`, `SITE_URL`, `DB_PATH` ni kiriting.
* **Ubuntu VPS (systemd)**:
  `python main.py` ni `systemd` xizmati sifatida doimiy fon rejimida ishga tushiring.

## 🌐 Sayt Bilan Bog‘lanish
Sayt (`https://futureme7.netlify.app`) orqali yuboriladigan murojaatlar, test natijalari va obunalar Telegram Bot API (`sendMessage`) orqali to‘g‘ridan-to‘g‘ri ishlashda davom etadi.
