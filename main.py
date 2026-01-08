import telebot
import os
import random

bot = telebot.TeleBot("**********************************************")


@bot.message_handler(commands=['randommeme'])
def send_random_meme(message):
    imges = os.listdir(r"C:\Users\User\OneDrive\Рабочий стол\Python projects\spiski.py\memebot\images")
    with open(fr"C:\Users\User\OneDrive\Рабочий стол\Python projects\spiski.py\memebot\images\{random.choice(imges)}", 'rb') as b:
        bot.send_photo(message.chat.id, b)





bot.polling()
