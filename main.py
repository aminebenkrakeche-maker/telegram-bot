import telebot
TOKEN = "8888524120:AAHmHOriuk06cnoMalG2PtPOOq0zA6eHYak"
bot = telebot.TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "👋 البوت شغال 24/7 على السيرفر!")
print("Bot is running...")
bot.polling()
