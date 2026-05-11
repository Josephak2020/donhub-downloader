import os, asyncio, shutil, glob
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackQueryHandler, ContextTypes 

# توكن البوت الخاص بك
TOKEN = '7947691465:AAHhwhZeTXnCODk0ZU0ruo0BUwszB1-R0Uo' 

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💎 **أهلاً بك في بوت Donhub الاحترافي**\n\n"
        "أرسل رابط فيديو من (يوتيوب، فيسبوك، إنستغرام، تيك توك) وسأقوم بتحميله لك فوراً بأعلى جودة."
    ) 

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()
    if not url.startswith('http'): 
        return

    kb = [
        [InlineKeyboardButton("🎬 فيديو (أعلى دقة)", callback_data=f"best|{url}")],
        [InlineKeyboardButton("🎵 صوت MP3 (320kbps)", callback_data=f"mp3|{url}")]
    ]
    await update.message.reply_text("📥 تم لقط الرابط! اختر ماذا تريد:", reply_markup=InlineKeyboardMarkup(kb)) 

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data, url = query.data.split('|')
    
    status = await query.message.reply_text("⏳ جاري التحميل والمعالجة على السيرفر...")
    
    user_id = query.from_user.id
    folder = f"dl_{user_id}"
    
    # تنظيف المجلد قبل البدء
    if os.path.exists(folder): shutil.rmtree(folder)
    os.makedirs(folder)

    # إعدادات قوية لتجاوز الحظر وتسهيل تسمية الملفات
    ua = '--user-agent "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.
