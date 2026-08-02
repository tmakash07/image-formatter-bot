"""
handlers/start.py

/start ar /help command handle kore.
"""

from telegram import Update
from telegram.ext import ContextTypes

START_MESSAGE = (
    "স্বাগতম! 👋\n\n"
    "আমি একটা ইমেজ ফরম্যাটার বট। কোনো নোটিশ, পোস্টার বা তথ্যপূর্ণ ছবি "
    "পাঠালেই আমি সেটা পড়ে সুন্দরভাবে সাজিয়ে (টেবিল আকারে) ফেরত দেব।\n\n"
    "শুরু করতে শুধু একটা ছবি পাঠাও।\n\n"
    "কমান্ডসমূহ:\n"
    "/format - আউটপুট টেক্সট নাকি ইমেজ হবে, সেটা বেছে নাও\n"
    "/help - সাহায্য দেখাও"
)

HELP_MESSAGE = (
    "কীভাবে ব্যবহার করবে:\n"
    "১. যেকোনো তথ্যপূর্ণ ছবি (নোটিশ, পোস্টার, স্ক্রিনশট) বটকে পাঠাও\n"
    "২. বট ছবিটা পড়ে গুরুত্বপূর্ণ তথ্য বের করবে\n"
    "৩. সেটা টেবিল আকারে সাজিয়ে ফেরত পাঠাবে\n\n"
    "/format কমান্ড দিয়ে ঠিক করতে পারো আউটপুট টেক্সট টেবিল হবে নাকি ইমেজ টেবিল হবে।"
)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(START_MESSAGE)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(HELP_MESSAGE)
