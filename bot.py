from telegram.ext import ApplicationBuilder

TOKEN = "8612838518:AAFcC6sCjO4Soaj5xh7V0F-6g9Io-MyUwos"

app = ApplicationBuilder().token(TOKEN).build()

app.run_polling()