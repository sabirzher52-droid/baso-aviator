import os
import random
from datetime import datetime, timedelta
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN")
REGISTER_URL = "https://bigbombayplay.online/register.php"  # ئەگەر ویستت بیگۆڕە بۆ لینکی خۆت

def format_signal(history_numbers=None):
# کاتی داهاتووی یاریکردن (بۆ نموونە ٢ خولەک دواتر)
next_time = (datetime.now() + timedelta(minutes=2)).strftime("%I:%M %p")

# ئەگەر ژمارەکانی پێشووی ناردبوو، ڕێژەیەکی پێشنیارکراوی گونجاو هەڵدەبژێرێت
if history_numbers:
    low_count = sum(1 for x in history_numbers if x < 2.0)
    if low_count >= 2:
        cashout = round(random.uniform(3.50, 18.90), 2)
    else:
        cashout = round(random.uniform(1.85, 6.40), 2)
else:
    cashout = round(random.uniform(2.10, 38.68), 2)

return (
    "💥⚓ 𝐁𝐀𝐒𝐎 𝐎𝐅𝐅𝐈𝐂𝐈𝐀𝐋 𝐒𝐈𝐆𝐍𝐀𝐋𝐒\n\n"
    f"⏳ 𝐁𝐄𝐓 𝐓𝐈𝐌𝐄: {next_time} 🥇\n"
    "━━━━━━━━━━━━━━━━━━━━\n"
    f"💸 𝐂𝐀𝐒𝐇𝐎𝐔𝐓: {cashout}x 🤑\n"
    "━━━━━━━━━━━━━━━━━━━━\n"
    f"📲 {REGISTER_URL}"
)
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
welcome_text = (
"🚀 𝐁𝐀𝐒𝐎 𝐀𝐕𝐈𝐀𝐓𝐎𝐑 𝐒𝐈𝐆𝐍𝐀𝐋 𝐁𝐎𝐓\n\n"
"ژمارەکانی پێشوو بنێرە (بۆ نموونە: 1.22, 1.32, 1.09, 2.22) "
"یان هەر پەیامێک بنێرە تا سیگناڵی داهاتووت بۆ بنێرم!"
)
await update.message.reply_text(welcome_text)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
text = update.message.text.strip()
numbers = []
for part in text.replace("x", "").replace(",", " ").split():
try:
numbers.append(float(part))
except ValueError:
pass

signal_msg = format_signal(numbers if numbers else None)
await update.message.reply_text(signal_msg)
def main():
app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.run_polling()

if name == "main":
main()
