import requests
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    CommandHandler,
    filters
)

TOKEN = "8648530793:AAGCyA7nUwX2m08aG8D5gculvNzo650o164"


# تحميل فيديو التيك توك
def download_tiktok_video(url):

    api = "https://www.tikwm.com/api/"

    data = {
        "url": url
    }

    response = requests.post(api, data=data)
    result = response.json()

    if result["code"] == 0:
        return result["data"]["play"]

    return None


# أمر start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "اهلا بيك 👋\n\n"
        "ابعت لينك تيك توك وأنا هنزلهولك بدون علامة مائية 🎥"
    )


# استقبال الرسائل
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if "tiktok.com" in text:

        await update.message.reply_text("جاري تحميل الفيديو... ⏳")

        video_url = download_tiktok_video(text)

        if video_url:

            await update.message.reply_video(video=video_url)

        else:

            await update.message.reply_text("حصل خطأ أثناء التحميل ❌")

    else:

        await update.message.reply_text(
            "ابعت لينك TikTok صحيح 😅"
        )


# تشغيل البوت
app = ApplicationBuilder().token(TOKEN).build()

# الأوامر
app.add_handler(CommandHandler("start", start))

# استقبال أي رسالة
app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
)

print("Bot Running...")

app.run_polling()