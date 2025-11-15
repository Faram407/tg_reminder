import telebot
import os
from dotenv import load_dotenv

# Загрузка .env файла
dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
if os.path.exists(dotenv_path):
    load_dotenv(dotenv_path) 

# Создание экзепляра бота
bot = telebot.TeleBot(os.getenv('BOT_TOKEN'))

# Обработка команды start
@bot.message_handler(commands=["start"])
def start(m, res=False):
    bot.send_message(m.chat_id, 'Приветственное сообщение')

# Получение сообщений от пользователя
@bot.message_handler(content_types=["text"])
def handle_text(message):
    bot.send_message(message.chat.id, 'Вы написали ' + message.text)

# Запуск бота
bot.polling(none_stop=True, interval=0)
    