import os
import statistics
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

def analyze_and_suggest(nums):
    count = len(nums)
    avg = statistics.mean(nums)
    median = statistics.median(nums)
    low_count = sum(1 for x in nums if x < 2.0)
    low_ratio = (low_count / count) * 100

    streak = 0
    for x in reversed(nums):
        if x < 2.0:
            streak += 1
        else:
            break

    if streak >= 3:
        step = "هەنگاوی پێشنیارکراو: وریا بە؛ زنجیرەی خوار 2.00x درێژ بووەتەوە. ئەگەر بەشدار دەبیت، بڕی کەم دابنێ و cash-outی زوو (وەک 1.30x - 1.50x) لەبەرچاو بگرە."
    elif low_ratio >= 60:
        step = "هەنگاوی پێشنیارکراو: ڕێژەی ژمارە نزمەکان لەم مێژووەدا بەرزە؛ مەترسی بەرزە، بڕی گرەو زۆر مەکە و ئامانجی سادە دابنێ."
    else:
        step = "هەنگاوی پێشنیارکراو: دابەشبوونەکە مامناوەندە؛ پابەندی بودجەی دیاریکراوی خۆت بە و بەبێ پلان بڕی گرەو زیاد مەکە."

    return (
        f"📊 شیکاریی {count} ڕاو:\n"
        f"• تێکڕا (Average): {avg:.2f}x\n"
        f"• ناوەند (Median): {median:.2f}x\n"
        f"• ڕێژەی خوار 2.00x: {low_ratio:.1f}% ({low_count}/{count})\n"
        f"• ڕاوە نزمەکانی کۆتایی لەسەریەک: {streak}\n\n"
        f"🧭 {step}\n\n"
        f"⚠️ تێبینی: ئەمە تەنها شیکاریی ئاماریی مێژوو و بەڕێوەبردنی مەترسییە؛ هیچ بۆتێک ناتوانێت ڕاوی داهاتوو بە دڵنیایی بزانێت."
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "بەخێربێیت بۆ بۆتی شیکاری!\n"
        "ژمارەکانی پێشوو بنێرە (بۆ نموونە: 1.22, 1.32, 1.09, 2.22) تا شیکاری بکەم و هەنگاوی داهاتووت پێ بڵێم."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text or ""
    parts = text.replace("x", "").replace("X", "").replace("،", ",").replace(",", " ").split()
    nums = []
    for p in parts:
        try:
            val = float(p)
            if val >= 1.0:
                nums.append(val)
        except ValueError:
            pass

    if not nums:
        await update.message.reply_text("تکایە ژمارەی دروست بنێرە (بۆ نموونە: 1.45, 2.10, 1.12).")
        return

    await update.message.reply_text(analyze_and_suggest(nums))

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is not set in Environment Variables")
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
