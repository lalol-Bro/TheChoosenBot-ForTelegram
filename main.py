import os
import telebot
from telebot import types
import time
import datetime
import logging
import sys
from flask import Flask, request

# Инициализация Flask app для Railway
app = Flask(__name__)

# Получение токена из переменных окружения Railway
BOT_TOKEN = os.environ.get('BOT_TOKEN', '8239133560:AAFJyYY9Q-IQdrvHkFAJ2u4u2f6EJe5LX0A')
bot = telebot.TeleBot(BOT_TOKEN)

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

# Статистика
stats = {
    'start_time': datetime.datetime.now(),
    'messages_processed': 0,
    'restarts_count': 0
}

@bot.message_handler(commands=['start'])
def start_command(message):
    try:
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton(text='🌐 Наш сайт', url='https://lalol-bro.github.io/')
        markup.add(btn1)
        
        bot.send_message(
            message.chat.id, 
            "👋 Привет! Я бот сделанный TCO's Team и создан для помощи новичкам в команде!\n\n"
            "📚 Доступные команды:\n"
            "/start - Начать работу\n"
            "/ts - Наш T-Shirt в Roblox\n"
            "/community - Наше сообщество\n" 
            "/links - Все наши социальные сети\n"
            "/status - Статус бота",
            reply_markup=markup
        )
        stats['messages_processed'] += 1
        logger.info(f"Обработана команда /start от {message.from_user.username}")
        
    except Exception as e:
        logger.error(f"Ошибка в /start: {e}")

@bot.message_handler(commands=['ts'])
def ts_command(message):
    try:
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton(text='👕 T-shirt', url='https://www.roblox.com/catalog/71896182735276/Team-TheChoosen-Join-today')
        markup.add(btn1)
        
        bot.send_message(message.chat.id, "🎮 Наш T-Shirt в Roblox? Окей:", reply_markup=markup)
        stats['messages_processed'] += 1
        logger.info(f"Обработан T-Shirt запрос от {message.from_user.username}")
        
    except Exception as e:
        logger.error(f"Ошибка в /ts: {e}")

@bot.message_handler(commands=['community'])
def community_command(message):
    try:
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton(text='🏠 Сообщество в Roblox', url='https://www.roblox.com/communities/679270702/TCOs-community-RUS#!/about')
        markup.add(btn1)
        
        bot.send_message(message.chat.id, "🎯 Вот наше сообщество в Roblox!:", reply_markup=markup)
        stats['messages_processed'] += 1
        logger.info(f"Обработан запрос сообщества от {message.from_user.username}")
        
    except Exception as e:
        logger.error(f"Ошибка в /community: {e}")

@bot.message_handler(commands=['links'])
def links_command(message):
    try:
        markup = types.InlineKeyboardMarkup(row_width=2)
        
        btn1 = types.InlineKeyboardButton(text='📢 Канал', url='https://t.me/TCOsTeamChannel')
        btn2 = types.InlineKeyboardButton(text='👥 Группа', url='https://t.me/+PYeW-nQMhaAzZjk6')
        btn3 = types.InlineKeyboardButton(text='🎥 YouTube', url='https://www.youtube.com/@TTT-org-or-Team-Of-TheChoosen')
        btn4 = types.InlineKeyboardButton(text='📻 Канал (OLD)', url='https://t.me/teamOfTheCh00sen')
        btn5 = types.InlineKeyboardButton(text='🎃 Канал Тыквы', url='https://t.me/Tgtikvi')
        
        markup.add(btn1, btn2, btn3, btn4, btn5)
        
        bot.send_message(
            message.chat.id, 
            "🌐 Наши социальные сети:\n\n"
            "Выберите нужную ссылку ниже:",
            reply_markup=markup
        )
        stats['messages_processed'] += 1
        logger.info(f"Обработан запрос ссылок от {message.from_user.username}")
        
    except Exception as e:
        logger.error(f"Ошибка в /links: {e}")

@bot.message_handler(commands=['status'])
def status_command(message):
    """Проверка статуса бота"""
    try:
        uptime = datetime.datetime.now() - stats['start_time']
        status_text = (
            f"🤖 Статус бота TCO's Team:\n"
            f"⏰ Время работы: {str(uptime).split('.')[0]}\n"
            f"📨 Обработано сообщений: {stats['messages_processed']}\n"
            f"🔄 Перезапусков: {stats['restarts_count']}\n"
            f"🏠 Хостинг: Railway\n"
            f"🟢 Статус: Активен 24/7"
        )
        bot.send_message(message.chat.id, status_text)
        logger.info(f"Показан статус для {message.from_user.username}")
        
    except Exception as e:
        logger.error(f"Ошибка в /status: {e}")

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    """Обработка всех остальных сообщений"""
    if message.text and not message.text.startswith('/'):
        bot.send_message(
            message.chat.id,
            "🤖 Используйте команды для взаимодействия:\n"
            "/start - начать работу\n"
            "/links - социальные сети\n"
            "/status - статус бота"
        )

# Flask маршрут для здоровья приложения (требуется Railway)
@app.route('/')
def health_check():
    return {
        "status": "online",
        "bot": "TCO's Team Bot",
        "uptime": str(datetime.datetime.now() - stats['start_time']).split('.')[0],
        "messages_processed": stats['messages_processed']
    }

@app.route('/webhook', methods=['POST'])
def webhook():
    """Webhook endpoint для Telegram"""
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return 'OK', 200
    return 'Forbidden', 403

def start_bot():
    """Запуск бота"""
    logger.info("🚀 Запуск TCO's Team Bot на Railway...")
    logger.info(f"⏰ Время запуска: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Удаляем вебхук если был установлен ранее
    bot.remove_webhook()
    time.sleep(1)
    
    # Используем polling для простоты
    while True:
        try:
            logger.info("🔄 Запуск polling...")
            bot.polling(
                none_stop=True,
                timeout=30,
                interval=3,
                long_polling_timeout=20
            )
        except Exception as e:
            stats['restarts_count'] += 1
            logger.error(f"❌ Ошибка polling: {e}")
            logger.info("💤 Перезапуск через 10 секунд...")
            time.sleep(10)

if __name__ == "__main__":
    # Запускаем бот в отдельном потоке
    import threading
    bot_thread = threading.Thread(target=start_bot)
    bot_thread.daemon = True
    bot_thread.start()
    
    # Запускаем Flask app на порту который требует Railway
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port, debug=False)