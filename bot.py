from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes
import pandas as pd


TOKEN = "8161224584:AAGsf1dSayu8wA0_lj34huoNCPiDMe1ZBMk"


data = pd.read_excel("data.xlsx")

# أمر البداية
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 أهلاً! أرسل لي اسم الناخب وسأعرض لك معلوماته إن كانت موجودة في القائمة.")

# دالة البحث
async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text.strip()
    # نبحث عن الاسم داخل عمود "الاسم" في الملف
    matches = data[data['الاسم'].str.contains(name, case=False, na=False)]

    if not matches.empty:
        result_text = "✅ تم العثور على الأسماء التالية:\n\n"
        for _, row in matches.iterrows():
            result_text += (
                f"🔹 الاسم: {row['الاسم']}\n"
                f"🏫 المركز الانتخابي: {row['المركز الانتخابي']}\n"
                f"📍 القضاء/الناحية: {row['القضاء/الناحية']}\n"
                f"🆔 رقم الناخب: {row['رقم الناخب']}\n"
                "----------------------\n"
            )
    else:
        result_text = f"❌ لم يتم العثور على الاسم '{name}' في القائمة."

    await update.message.reply_text(result_text)

# إنشاء وتشغيل البوت
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search))

print("🤖 البوت يعمل الآن...")
app.run_polling()