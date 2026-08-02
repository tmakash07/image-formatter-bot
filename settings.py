"""
config/settings.py

Ei file ta shob environment variable ekjaygay load kore rakhe.
Onno kono file theke direct os.getenv() call korar dorkar nei --
just eikhan theke import kore use korbe.

Ex: from config.settings import BOT_TOKEN, GEMINI_API_KEY
"""

import os
from dotenv import load_dotenv

# .env file theke variable gula load kora hocche
load_dotenv()

# --- Required ---
BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# --- Optional ---
ADMIN_USER_ID = os.getenv("ADMIN_USER_ID")

# --- Bot behaviour defaults ---
DEFAULT_OUTPUT_FORMAT = "text"  # "text" or "image" -- /format command diye change kora jay

# --- Paths ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMP_DIR = os.path.join(BASE_DIR, "temp")
LOGS_DIR = os.path.join(BASE_DIR, "logs")
FONTS_DIR = os.path.join(BASE_DIR, "assets", "fonts")


def validate_settings():
    """
    Bot start howar age check kore je shob dorkari env variable set ache kina.
    Na thakle bot start hobar age e clear error message diye থামিয়ে দেয়,
    jate pore confusing error na khete hoy.
    """
    missing = []
    if not BOT_TOKEN:
        missing.append("BOT_TOKEN")
    if not GEMINI_API_KEY:
        missing.append("GEMINI_API_KEY")

    if missing:
        raise RuntimeError(
            f"Ei environment variable gula .env file e set kora nei: {', '.join(missing)}\n"
            f".env.example dekhe .env file banao ar value bosao."
        )
