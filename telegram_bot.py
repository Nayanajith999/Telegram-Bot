from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# Store data per user
user_data = {}

questions = [
    "👤 What’s your full name?",
    "📱 Your email or WhatsApp number?",
    "🖼️ What type of design do you need?",
    "🏢 What's it for (industry)?",
    "🎨 Preferred style?",
    "🌈 Any color preferences?",
    "✍️ What text/content to include?",
    "📎 Reference images or links?",
    "🗓️ Deadline?",
    "💰 Budget?"
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    user_data[user_id] = {"step": 0, "answers": []}
    await update.message.reply_text(
        "👋 Hi! Welcome to *Nayanajith Graphics Assistant* 🎨\n\nLet's start with a few questions.\n\n"
        + questions[0],
        parse_mode="Markdown"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    text = update.message.text

    if user_id not in user_data:
        await update.message.reply_text("Please type /start to begin.")
        return

    user_data[user_id]["answers"].append(text)
    user_data[user_id]["step"] += 1

    step = user_data[user_id]["step"]
    if step < len(questions):
        await update.message.reply_text(questions[step])
    else:
        await update.message.reply_text("✅ Thank you! We'll contact you soon.")
        print("User's info:", user_data[user_id]["answers"])
        del user_data[user_id]

# Run the bot
app = ApplicationBuilder().token("8295250821:AAFR7busTcmChy1wtFouJ0rVx5SV2AackTc").build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()
