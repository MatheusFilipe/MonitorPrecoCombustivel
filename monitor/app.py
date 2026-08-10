import monitor.telegram.handlers  # noqa: F401
from monitor.bot_launcher import bot

if __name__ == '__main__':
    bot.infinity_polling()
