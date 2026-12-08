
f"📉 ژێر 2x: {low}/20\n"
    f"📈 2x یان زیاتر: {high}/20\n"
    f"📊 ناوەندی دوا ئەنجامەکان: {mean(results):.2f}x\n"
    f"📍 ناوەندی ناوەڕاست: {median(results):.2f}x\n\n"
    "⚠️ گرنگ:\n"
    "ئەم داتایانە ناتوانن ئەنجامی یاریی داهاتوو دیاری بکەن.\n"
    "هیچ X ـێک پێشبینیی دڵنیا نییە.\n"
    "بۆیە سیستەمەکە پێشنیاری Bet ناکات."
)

await update.message.reply_text(message)
Main
def main():
if not TOKEN:
raise RuntimeError("BOT_TOKEN is missing!")
init_db()

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("id", id_command))
app.add_handler(CommandHandler("add", add_result))
app.add_handler(CommandHandler("history", history))
app.add_handler(CommandHandler("stats", stats))
app.add_handler(CommandHandler("signal", signal))

logging.info("Aviator Telegram Bot is running!")

app.run_polling(drop_pending_updates=True)
if name == "main":
main()
