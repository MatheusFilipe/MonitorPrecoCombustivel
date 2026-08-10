from monitor.bot_launcher import bot


@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = f"""👋 Olá, {message.from_user.first_name}!"""
    bot.send_message(message.chat.id, text)
