import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import instaloader

# ضع التوكن الخاص بك هنا
TOKEN = "8373718503:AAH7kbkDJbGARo2GpmNo3_U_HNmBc0uvV-k"

# إعداد جالب البيانات
L = instaloader.Instaloader(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🚀 أهلاً بك! أرسل يوزر إنستجرام وسأجلب الصورة بدقة HD.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("فقط أرسل اسم المستخدم (Username) بدون @ وسأقوم بالباقي.")

async def download_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    username = update.message.text.strip().replace("@", "")
    msg = await update.message.reply_text("⏳ جاري سحب الصورة بأعلى جودة...")
    try:
        profile = instaloader.Profile.from_username(L.context, username)
        photo_url = profile.profile_pic_url_hd
        await update.message.reply_photo(photo=photo_url, caption=f"✅ تم جلب الصورة: {username}")
        await msg.delete()
    except Exception as e:
        await msg.edit_text("❌ خطأ: الحساب خاص أو اليوزر غير صحيح.")

if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_image))
    app.run_polling(drop_pending_updates=True)
