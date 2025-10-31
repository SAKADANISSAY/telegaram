from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! 👋 Use /showID to get your ID or /showG_ID in a group to get the group ID.")

# /showID command — shows your profile ID
async def show_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    await update.message.reply_text(f"🪪 Your Telegram ID is: {user_id}")

# /showG_ID command — shows the group chat ID (works only in groups)
async def show_group_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    if chat.type in ["group", "supergroup"]:
        await update.message.reply_text(f"👥 This group's ID is: {chat.id}")
    else:
        await update.message.reply_text("❌ This command only works in a group chat.")

# Build the bot
app = ApplicationBuilder().token("7192657747:AAFY1Xqc9Rz04ouHDXJcUzsl4qyuIwLU6G8").build()

# Register handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("showID", show_id))
app.add_handler(CommandHandler("showG_ID", show_group_id))

# Run bot
app.run_polling()
