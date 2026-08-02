"""
handlers/photo.py

User jokhon ekta chobi pathabe, tokhon eita trigger hobe.

Phase 1 e eita shudhu:
    1. Chobi download kore temp/ folder e save kore
    2. User ke "processing hocche" bole জানায়
    3. File path console e print kore, jate amra verify korte pari download thik hocche

Phase 2 e ekhane OCR + Gemini structuring logic যোগ হবে।
"""

import os
import uuid
import logging

from telegram import Update
from telegram.ext import ContextTypes

from config.settings import TEMP_DIR

logger = logging.getLogger(__name__)


async def photo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Telegram ek chobir kaje multiple resolution pathay -- shobcheye boro/best
    # quality ta shesh e thake, tai [-1] use kora hocche
    photo = update.message.photo[-1]

    processing_msg = await update.message.reply_text("ছবিটা পেয়েছি, প্রসেস করছি...")

    file = await context.bot.get_file(photo.file_id)

    os.makedirs(TEMP_DIR, exist_ok=True)
    file_name = f"{uuid.uuid4().hex}.jpg"
    file_path = os.path.join(TEMP_DIR, file_name)

    await file.download_to_drive(file_path)
    logger.info("Photo downloaded to %s", file_path)

    # --- Phase 1 এ এখানেই থামছি ---
    # Phase 2 তে এই file_path টা OCR/Gemini pipeline এ যাবে,
    # তারপর structured result ফেরত আসবে।
    await processing_msg.edit_text(
        "ছবি সফলভাবে ডাউনলোড হয়েছে (Phase 1 test)।\n"
        "পরের ধাপে (Phase 2) এখানে আসল বিশ্লেষণ ও ফরম্যাটিং যোগ হবে।"
    )

    # Temp file ta ekhon delete kore dicchi, kaj shesh (Phase 1 e)
    os.remove(file_path)
