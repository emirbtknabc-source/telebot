import telebot
from telebot import types
from telebot.apihelper import send_message

TOKEN = "8238151376:AAE2sTAyk1aIKFaJgJkDaHqm0FteB8VueCM"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('Фитнес зал')
    btn2 = types.KeyboardButton('Борьба')
    btn3 = types.KeyboardButton('MMA')
    btn4 = types.KeyboardButton('Греплинг')
    btn5 = types.KeyboardButton('Тайквандо')
    btn6 = types.KeyboardButton('Каратэ')
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
    bot.send_message(message.chat.id, "Добро пожаловать, каким спортом хочещ заниматся: ", reply_markup=markup)
@bot.message_handler(func=lambda message: True)
def reply(message):
    if message.text == 'Фитнес зал':
        photo = open('20180523_092920.jpg', 'rb')
        bot.send_photo(message.chat.id, photo)
        markup = types.InlineKeyboardMarkup(row_width=1)
        btn1 = types.InlineKeyboardButton(text='Открыть адрес',url='https://2gis.kg/bishkek/search/%D0%A2%D1%80%D0%B5%D0%BD%D0%B0%D0%B6%D1%91%D1%80%D0%BD%D1%8B%D0%B5%20%D0%B7%D0%B0%D0%BB%D1%8B%20%D1%86%D0%B5%D0%BD%D1%8B')
        markup.add(btn1)
        bot.send_message(message.chat.id, "Фитнес", reply_markup=markup)
    elif message.text == 'Борьба':
        photo = open('vol2.jpg', 'rb')
        bot.send_photo(message.chat.id, photo)
        markup = types.InlineKeyboardMarkup(row_width=1)
        btn2 = types.InlineKeyboardButton(text='Открыть адрес', url='https://www.google.com/maps/place/%D0%A4%D0%B8%D0%B7%D0%BA%D1%83%D0%BB%D1%8C%D1%82%D1%83%D1%80%D0%BD%D0%BE-%D0%BE%D0%B7%D0%B4%D0%BE%D1%80%D0%BE%D0%B2%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9+%D0%BA%D0%BE%D0%BC%D0%BF%D0%BB%D0%B5%D0%BA%D1%81+%C2%AB%D0%94%D0%BE%D1%81%D1%82%D1%83%D0%BA%C2%BB+%D0%B8%D0%BC%D0%B5%D0%BD%D0%B8+%D0%A0%D0%B0%D0%B0%D1%82%D0%B1%D0%B5%D0%BA%D0%B0+%D0%A1%D0%B0%D0%BD%D0%B0%D1%82%D0%B1%D0%B0%D0%B5%D0%B2%D0%B0/@42.8723593,74.6291731,17z/data=!3m1!4b1!4m6!3m5!1s0x389eb7af0cc3bb03:0x62c80255301f77b8!8m2!3d42.8723593!4d74.631748!16s%2Fg%2F11c67sphx0?entry=ttu&g_ep=EgoyMDI1MTIwOS4wIKXMDSoASAFQAw%3D%3D')
        markup.add(btn2)
        bot.send_message(message.chat.id, "Борьба", reply_markup=markup)
    elif message.text == 'MMA':
        photo = open('Regels_MMA_8b5acef1-ae8f-4ac7-a646-37569f3042b9.webp', 'rb')
        bot.send_photo(message.chat.id,  photo)
        markup = types.InlineKeyboardMarkup(row_width=1)
        btn3 = types.InlineKeyboardButton(text='Открыть адрес', url='https://2gis.kg/bishkek/search/%D0%97%D0%B0%D0%BB%D1%8B%20%D0%BC%D0%BC%D0%B0/firm/70000001035660321/74.592419%2C42.861275')
        markup.add(btn3)
        bot.send_message(message.chat.id, "MMA", reply_markup=markup)
    elif message.text == 'Греплинг':
        photo = open('i.webp', 'rb')
        bot.send_photo(message.chat.id,  photo)
        markup = types.InlineKeyboardMarkup(row_width=1)
        btn4 = types.InlineKeyboardButton(text='Открыть адрес', url='https://2gis.kg/bishkek/search/%D0%93%D1%80%D0%B5%D0%BF%D0%BF%D0%BB%D0%B8%D0%BD%D0%B3%20MMa%20%D0%B7%D0%B0%D0%BB%20/firm/70000001033753128/74.60155%2C42.884854?m=74.553811%2C42.874383%2F10.61')
        markup.add(btn4)
        bot.send_message(message.chat.id, "Греплинг", reply_markup=markup)
    elif message.text == 'Тайквандо':
        photo = open('images (2).jpg', 'rb')
        bot.send_photo(message.chat.id,  photo)
        markup = types.InlineKeyboardMarkup(row_width=1)
        btn5 = types.InlineKeyboardButton(text='Открыть адрес', url='https://2gis.kg/bishkek/search/%D0%A2%D0%B0%D0%B9%D0%BA%D0%B2%D0%B0%D0%BD%D0%B4%D0%BE%20%D0%B7%D0%B0%D0%BB%20/firm/70000001080543414/74.601171%2C42.865523?m=74.553811%2C42.874894%2F10.61')
        markup.add(btn5)
        bot.send_message(message.chat.id, "Тайквандо", reply_markup=markup)
    elif message.text == 'Каратэ':
        photo = open('kapa.jpg', 'rb')
        bot.send_photo(message.chat.id,  photo)
        markup = types.InlineKeyboardMarkup(row_width=1)
        btn5 = types.InlineKeyboardButton(text='Открыть адрес', url='https://2gis.kg/bishkek/search/%D0%9A%D0%B0%D1%80%D0%B0%D1%82%D1%8D%20%D0%B7%D0%B0%D0%BB%20/firm/70000001026635090/74.564778%2C42.837267?m=74.553811%2C42.875406%2F10.61')
        markup.add(btn5)
        bot.send_message(message.chat.id, "Каратэ", reply_markup=markup)
    else:
        bot.send_message(message.chat.id, "Нажмите любую кнопку")

bot.polling()
