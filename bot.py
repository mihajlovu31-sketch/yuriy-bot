import telebot
from telebot import types
from datetime import datetime

TOKEN = '7782797219:AAEjnG_aku6cqSVRH7bZ3NnRDSvQPyEjR_k'

bot = telebot.TeleBot(TOKEN)
bot.remove_webhook()

def is_working_time():
    now = datetime.now()
    if now.weekday() < 5 and 9 <= now.hour < 20:
        return True
    return False

def save_client_request(name, phone, message):
    now = datetime.now().strftime("%d.%m.%Y %H:%M")
    log_entry = f"[{now}] Имя: {name}, Телефон: {phone}, Сообщение: {message}\n"
    with open("clients.txt", "a", encoding="utf-8") as file:
        file.write(log_entry)
    print(f"Заявка сохранена: {name} - {phone}")

ANSWERS = {
    'start': 'Здравствуйте! Я бот-помощник Юрия. Чем могу помочь?',
    'price': '💰 Примерные цены:\n\n• Укладка плитки — от 1500 ₽/м²\n• Штукатурка стен — от 800 ₽/м²\n• Установка сантехники — от 2000 ₽/точка\n• Электромонтаж — от 500 ₽/точка\n\nТочная цена после осмотра объекта.',
    'services': '🔧 Услуги Юрия:\n\n• Ремонт ванных комнат\n• Укладка плитки и керамогранита\n• Штукатурка и шпаклёвка стен\n• Сантехнические работы\n• Электромонтаж\n• Демонтаж старой отделки\n\nРаботаю по Москве и области.',
    'contacts': '📞 Контакты Юрия:\n\nТелефон: +7 (993) 219-65-01\nTelegram: @yuriy_master\n\nРаботаю с 9:00 до 20:00, без выходных.',
    'experience': '👷 Опыт работы: более 10 лет в ремонте и отделке.\n\nВыполнил более 200 объектов разной сложности.\nЕсть портфолио работ — могу прислать фото.',
    'warranty': '✅ Гарантия на все работы — 2 года.\n\nЕсли что-то отвалится или потечёт — приеду и исправлю бесплатно.',
    'materials': '🧱 Материалы:\n\nМогу работать как с вашими материалами, так и закупить свои.\nЕсть скидки в строительных магазинах.',
    'default': 'Сообщение получено, Юрий скоро прочитает и ответит!\n\nИли выберите вопрос из меню ниже 👇'
}

def create_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    btn1 = types.KeyboardButton('💰 Цены')
    btn2 = types.KeyboardButton('🔧 Услуги')
    btn3 = types.KeyboardButton('📞 Контакты')
    btn4 = types.KeyboardButton('👷 Опыт')
    btn5 = types.KeyboardButton('✅ Гарантия')
    btn6 = types.KeyboardButton('🧱 Материалы')
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    markup.add(btn5, btn6)
    return markup

@bot.message_handler(commands=['start'])
def handle_start(message):
    bot.reply_to(message, ANSWERS['start'], reply_markup=create_menu())

@bot.message_handler(content_types=['text'])
def handle_text(message):
    if not is_working_time():
        bot.reply_to(message,
            "🌙 Здравствуйте! Сейчас нерабочее время.\n\nЮрий работает с 9:00 до 20:00 с Пн по Пт.\nВаше сообщение принято, он обязательно ответит вам в ближайшее рабочее время!",
            reply_markup=create_menu())
        save_client_request(message.from_user.first_name, "не указан", message.text)
        return

    text = message.text.lower().strip()

    if text in ['💰 цены', 'цена', 'цены', 'сколько стоит', 'стоимость', 'прайс']:
        bot.reply_to(message, ANSWERS['price'], reply_markup=create_menu())
    elif text in ['🔧 услуги', 'услуги', 'что делаете', 'чем занимаетесь']:
        bot.reply_to(message, ANSWERS['services'], reply_markup=create_menu())
    elif text in ['📞 контакты', 'контакты', 'телефон', 'как связаться', 'связь']:
        bot.reply_to(message, ANSWERS['contacts'], reply_markup=create_menu())
    elif text in ['👷 опыт', 'опыт', 'стаж', 'сколько работаете']:
        bot.reply_to(message, ANSWERS['experience'], reply_markup=create_menu())
    elif text in ['✅ гарантия', 'гарантия', 'если что-то сломается']:
        bot.reply_to(message, ANSWERS['warranty'], reply_markup=create_menu())
    elif text in ['🧱 материалы', 'материалы', 'кто закупает']:
        bot.reply_to(message, ANSWERS['materials'], reply_markup=create_menu())
    else:
        save_client_request(message.from_user.first_name, "не указан", message.text)
        bot.reply_to(message, ANSWERS['default'], reply_markup=create_menu())

if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling(timeout=10, long_polling_timeout=10)