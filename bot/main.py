import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import BotCommand, ErrorEvent

from config import BOT_TOKEN
from database import init_db
from handlers import (
    start_router,
    quiz_router,
    careers_router,
    tips_router,
    profile_router,
    fallback_router,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger("future_me_bot")


async def set_bot_commands(bot: Bot) -> None:
    commands = [
        BotCommand(command="start", description="Bosh menyuni ochish"),
        BotCommand(command="test", description="Kasb tanlash testini boshlash"),
        BotCommand(command="careers", description="Kasblar katalogi"),
        BotCommand(command="tips", description="Foydali maslahatlar"),
        BotCommand(command="profile", description="Mening profilim"),
        BotCommand(command="help", description="Yordam"),
    ]
    await bot.set_my_commands(commands)


async def main() -> None:
    init_db()
    logger.info("SQLite ma'lumotlar bazasi muvaffaqiyatli ishga tushirildi.")

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()

    # Global xatolarni qayta ishlash
    @dp.errors()
    async def global_error_handler(event: ErrorEvent) -> bool:
        logger.exception("Botda kutilmagan xatolik yuz berdi: %s", event.exception)
        return True

    # Routerlarni ulash (fallback eng oxirida!)
    dp.include_router(start_router)
    dp.include_router(quiz_router)
    dp.include_router(careers_router)
    dp.include_router(tips_router)
    dp.include_router(profile_router)
    dp.include_router(fallback_router)

    await bot.delete_webhook(drop_pending_updates=True)
    await set_bot_commands(bot)
    logger.info("@future_me7_bot muvaffaqiyatli ishga tushdi!")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot to‘xtatildi.")
