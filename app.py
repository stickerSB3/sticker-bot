import telebot

TOKEN = "PUT_YOUR_TOKEN_HERE"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "هلا! دزلي صورة وانا احولها ملصق")

@bot.message_handler(content_types=['photo'])
def photo(m):
    bot.reply_to(m, "وصلت الصورة! البوت شغال 🔥")

bot.polling()
