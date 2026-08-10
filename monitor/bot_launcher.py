import telebot

from monitor.settings import Settings

bot = telebot.TeleBot(Settings().TELEGRAM_TOKEN)
