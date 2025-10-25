from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

# Variabel global untuk simpan data sementara
expenses = []

# Command /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Hai! Gunakan /catat <jumlah> <keterangan> untuk mencatat pengeluaran.")

# Command /catat
async def catat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        jumlah = int(context.args[0])
        keterangan = " ".join(context.args[1:])
        expenses.append({"jumlah": jumlah, "ket": keterangan})
        await update.message.reply_text(f"✅ Tercatat: Rp{jumlah:,} untuk {keterangan}")
    except:
        await update.message.reply_text("Format salah. Contoh: /catat 50000 bensin")

# Command /total
async def total(update: Update, context: ContextTypes.DEFAULT_TYPE):
    total_pengeluaran = sum(item["jumlah"] for item in expenses)
    await update.message.reply_text(f"💰 Total pengeluaran: Rp{total_pengeluaran:,}")

# Jalankan bot
TOKEN = os.getenv("7223336176:AAGkMx2Vurtauh8T4pn9uF1cRoKYOj4oNGg")
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("catat", catat))
app.add_handler(CommandHandler("total", total))

app.run_polling()
