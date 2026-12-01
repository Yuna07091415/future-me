import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

BOT_TOKEN: str = os.getenv("BOT_TOKEN", "").strip()
ADMIN_ID: int = int(os.getenv("ADMIN_ID", "0").strip() or 0)
SITE_URL: str = os.getenv("SITE_URL", "https://futureme7.netlify.app").strip()
DB_PATH: str = str(BASE_DIR / os.getenv("DB_PATH", "future_me.db").strip())

if not BOT_TOKEN:
    raise RuntimeError(
        "BOT_TOKEN topilmadi! Iltimos, bot/.env faylini yarating va BOT_TOKEN qiymatini kiriting."
    )
