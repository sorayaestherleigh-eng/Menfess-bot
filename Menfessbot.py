from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

TOKEN = 'MASUKKAN_TOKEN_ANDA_DISINI'
CHANNEL_ID = '@MenfessTBK'

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pesan = update.message.text
    # Kirim ke channel
    await context.bot.send_message(chat_id=CHANNEL_ID, text=pesan)
    # Konfirmasi ke pengirim
    await update.message.reply_text("✅ Menfess sudah dikirim!")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    print("Bot siap!")
    app.run_polling()