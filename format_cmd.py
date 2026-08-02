"""
handlers/format_cmd.py

/format command handle kore -- user output format select korte pare:
    /format text   -> monospace text table hishebe reply ashbe
    /format image  -> banano image (table style) hishebe reply ashbe

Ekhon context.user_data te rakha hocche (bot restart hole reset hobe).
Phase 6 e SQLite database e move kora hobe, jate permanent thake.
"""

from telegram import Update
from telegram.ext import ContextTypes

from config.settings import DEFAULT_OUTPUT_FORMAT

VALID_FORMATS = {"text", "image"}


async def format_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args  # /format text -> args = ["text"]

    if not args or args[0].lower() not in VALID_FORMATS:
        current = context.user_data.get("output_format", DEFAULT_OUTPUT_FORMAT)
        await update.message.reply_text(
            "ব্যবহার: /format text অথবা /format image\n\n"
            f"এখন সেট করা আছে: {current}"
        )
        return

    chosen = args[0].lower()
    context.user_data["output_format"] = chosen

    label = "টেক্সট টেবিল" if chosen == "text" else "ইমেজ টেবিল"
    await update.message.reply_text(f"ঠিক আছে, এখন থেকে আউটপুট হবে: {label}")


def get_user_format(context: ContextTypes.DEFAULT_TYPE) -> str:
    """Onno handler theke user er current preference pete eita call korবে।"""
    return context.user_data.get("output_format", DEFAULT_OUTPUT_FORMAT)
