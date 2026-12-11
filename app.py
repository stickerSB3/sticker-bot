import telebot

TOKEN = "8747110847:AAGi_s-TlUY7yHelWZe7fEKxWtLIuzJSHBg"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "هلا! دزلي صورة وانا احولها ملصق")

@bot.message_handler(content_types=['photo'])
def photo(m):
    bot.reply_to(m, "وصلت الصورة! البوت شغال 🔥")

bot.polling()
