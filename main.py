"""
main.py

Bot er entry point. Eita run korlei bot chalu hoye jabe (polling mode e).

Run korar niyom:
    python main.py
"""

import logging

from telegram.ext import Application, CommandHandler, MessageHandler, filters

from config.settings import BOT_TOKEN, validate_settings, LOGS_DIR
from handlers.start import start_command, help_command
from handlers.format_cmd import format_command
from handlers.photo import photo_handler

import os

# --- Logging setup ---
os.makedirs(LOGS_DIR, exist_ok=True)
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
    handlers=[
        logging.FileHandler(os.path.join(LOGS_DIR, "bot.log"), encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)


def main():
    # BOT_TOKEN / GEMINI_API_KEY set na thakle ekhanei clear error diye থামবে
    validate_settings()

    app = Application.builder().token(BOT_TOKEN).build()

    # --- Command handlers ---
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("format", format_command))

    # --- Photo handler ---
    app.add_handler(MessageHandler(filters.PHOTO, photo_handler))

    logger.info("Bot starting (polling mode)...")
    app.run_polling(allowed_updates=["message"])


if __name__ == "__main__":
    main()
