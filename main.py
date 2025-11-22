import telebot
from flask import Flask, request
import os

# Bot tokenini .env fayl orqali olishni tavsiya qilamiz
TOKEN = os.environ.get("8487824009:AAF7ConzaeL93QhMn7WrHmTG-4c3hNkLJgQ")
bot = telebot.TeleBot(TOKEN)
app = Flask(name)

# /start komandasi
@bot.message_handler(commands=['start'])
def start(msg):
    bot.reply_to(msg, "Assalomu alaykum! Mahalla yoshlar botiga xush kelibsiz!\n\n"
                      "Iltimos, ro‘yxatdan o‘ting: ism, familiya, qaysi maktabda o‘qishingizni yuboring.")

# Fikrlar va yordamlar bo‘limi
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    # Telegram agentligiga yuborish
    YOSHLAR_AGENTLIGI_CHAT_ID = "1067459566"  # bu yerga yoshlar agentligi chat ID sini qo‘y
    bot.send_message(YOSHLAR_AGENTLIGI_CHAT_ID, f"Foydalanuvchi @{message.from_user.username} yozdi:\n{message.text}")
    bot.reply_to(message, "Fikrlaringiz qabul qilindi, rahmat!")

# Webhook endpoint
@app.route(f'/{TOKEN}', methods=['POST'])
def webhook():
    json_str = request.get_data().decode('UTF-8')
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "OK", 200

# Test endpoint
@app.route("/")
def index():
    return "Bot ishlayapti!", 200

if name == "main":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
