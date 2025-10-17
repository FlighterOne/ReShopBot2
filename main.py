import telebot
from telebot import types
import sqlite3

bot = telebot.TeleBot('7979312227:AAFnn-7a3z0_zwnz_WM9zfSUbkRwHD2fkIg')

@bot.message_handler(commands=['start'])
def main(message):
    use = message.from_user.id
    perm = 0
    name = message.from_user.first_name

    conn = sqlite3.connect('./RS.sql')
    cur = conn.cursor()

    cur.execute(
        'CREATE TABLE IF NOT EXISTS users (id int auto_increment primary key, use varchar(50), name varchar(50), perm varchar(50))')

    cur.execute(f'SELECT use FROM users WHERE use = {use}')
    use1 = cur.fetchone()

    if use1 == None:
        cur.execute("INSERT INTO users (use, name, perm) VALUES ('%s', '%s', '%s')" % (
        use, name, perm))
    elif use1 == use:
        pass

    conn.commit()
    cur.close()
    conn.close()

    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton('Услуги📄', callback_data='usl')
    btn2 = types.InlineKeyboardButton('Наш канал📱', url='https://t.me/ReShop73')
    markup.row(btn1, btn2)
    btn3 = types.InlineKeyboardButton('Помощь 💬', callback_data='help')
    markup.row(btn3)

    bot.send_message(message.chat.id, f'❤️Приветствуем вас в нашем боте ReShopBot по покупке/ремонту/заказу техники Iphone!📱\n'
                                      f'\n'
                                      f'➡ Вы можете ознакомиться с услугами которые предоставляются прямо сейчас нажав на кнопку - <b>Услуги📄</b>\n'
                                      f'➡ Также наш канал со всей актуальной информацией тут - <b>Наш канал📱</b>\n'
                                      f'\n'
                                      f'📱ReShop - Только честные предложения от проверенных продавцов!❤️\n'
                                      f'\n', parse_mode='html', reply_markup=markup)
    bot.delete_message(message.chat.id, message.message_id -1)
    bot.delete_message(message.chat.id, message.message_id -2)

@bot.message_handler(commands=['panel'])
def panel(message):
    use = message.from_user.id

    conn = sqlite3.connect('./RS.sql')
    cur = conn.cursor()

    cur.execute(f'SELECT perm FROM users WHERE use = {use}')
    perm = str(cur.fetchone())

    if perm == "('0',)":
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton('Главная💻️', callback_data='start')
        markup.row(btn1)
        bot.send_message(message.chat.id, f'✋У вас не достаточно прав для этой комманды!\n', parse_mode='html', reply_markup=markup)
        bot.delete_message(message.chat.id, message.message_id - 1)
        bot.delete_message(message.chat.id, message.message_id - 2)
    elif perm == "('1',)":
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton('Заявки✍', callback_data='sobitiya')
        btn3 = types.InlineKeyboardButton('️Добавить админов➕', callback_data='admins')
        btn4 = types.InlineKeyboardButton('Главная💻️', callback_data='start')
        markup.row(btn1, btn3)
        markup.row(btn4)
        bot.send_message(message.chat.id, f'Здравствуйте, Админ!\n'
                                          f'Панель администратора:\n', parse_mode='html',
                         reply_markup=markup)
        bot.delete_message(message.chat.id, message.message_id - 1)
        bot.delete_message(message.chat.id, message.message_id - 2)

    conn.commit()
    cur.close()
    conn.close()

@bot.message_handler(commands=['help'])
def help(message):
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton('Главная💻️', callback_data='start')
    btn2 = types.InlineKeyboardButton('Услуги📄', callback_data='usl')
    markup.row(btn1, btn2)
    btn3 = types.InlineKeyboardButton('Поддержка 💬', callback_data='support')
    markup.row(btn3)

    bot.send_message(message.chat.id, f'💬Ты обратился за помощью в боте!🎧\n'
                                      f'\n'
                                      f'Комманды бота:\n'
                                      f'/start - Главная\n'
                                      f'/help - Помощь\n'
                                      f'/support - Поддержка бота\n'
                                      f'/usl - Услуги которые мы предоставляем\n'
                                      f'/reviews - Отзывы о нас\n'
                                      f'\n'
                                      f'📱ReShop - Только честные предложения от проверенных продавцов!❤\n', parse_mode='html', reply_markup=markup)
    bot.delete_message(message.chat.id, message.message_id - 1)
    bot.delete_message(message.chat.id, message.message_id - 2)

@bot.message_handler(commands=['support'])
def support(message):

    markup = types.InlineKeyboardMarkup()
    btn4 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
    btn5 = types.InlineKeyboardButton('Написать в поддержку бота💬', url='https://t.me/ReShopManager')
    btn6 = types.InlineKeyboardButton('Помощь🎧', callback_data='help')
    markup.row(btn5)
    markup.row(btn4, btn6)
    bot.send_message(message.chat.id, f'💬Ты обратился в поддержку бота🎧\n'
                                                        f'⬇Выбери ниже что тебе нужно⬇', parse_mode='html', reply_markup=markup)
    bot.delete_message(message.chat.id, message.message_id - 1)
    bot.delete_message(message.chat.id, message.message_id - 2)

@bot.message_handler(commands=['usl'])
def usl(message):

    markup = types.InlineKeyboardMarkup()
    btn6 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
    btn5 = types.InlineKeyboardButton('Заказ📦', callback_data='dost')
    btn4 = types.InlineKeyboardButton('Ремонт🛠', callback_data='rem')
    btn3 = types.InlineKeyboardButton('Покупка💵', callback_data='pok')
    markup.row(btn3, btn4, btn5)
    markup.row(btn6)
    bot.send_message(message.chat.id, f'📱Здесь предоставлены все актуальные услуги которые мы предоставляем:💻️\n'
                                      f'\n'
                                      f'➡Покупка💵 - Покупка актульных слотов Apple которые предоставлены в нашем магазине (Предложения на @ReShop73)\n'
                                      f'\n'
                                      f'➡Ремонт🛠 - Ремонт вашей техники Apple (От прошивки до замены дисплея)\n'
                                      f'\n'
                                      f'➡Заказ📦 - Покупка техники Apple на заказ (Продавцы ищут слот специально для вас)\n'
                                      f'\n'
                                      f'⬇Выбери ниже что тебе нужно⬇', parse_mode='html', reply_markup=markup)
    bot.delete_message(message.chat.id, message.message_id - 1)
    bot.delete_message(message.chat.id, message.message_id - 2)

@bot.message_handler(commands=['reviews'])
def reviews(message):

    markup = types.InlineKeyboardMarkup()
    btn4 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
    btn3 = types.InlineKeyboardButton('Отзывы💬', url='https://t.me/ReShopManager')
    markup.row(btn3)
    markup.row(btn4)
    bot.send_message(message.chat.id, f'💬Отзывы о нас:✅\n', parse_mode='html', reply_markup=markup)
    bot.delete_message(message.chat.id, message.message_id - 1)
    bot.delete_message(message.chat.id, message.message_id - 2)

@bot.callback_query_handler(func=lambda callback: True)
def assortment_cb(callback):

    if callback.data == 'start':
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton('Услуги📄', callback_data='usl')
        btn2 = types.InlineKeyboardButton('Наш канал📱', url='https://t.me/ReShop73')
        markup.row(btn1, btn2)
        btn3 = types.InlineKeyboardButton('Помощь 💬', callback_data='help')
        markup.row(btn3)

        bot.send_message(callback.message.chat.id,
                         f'❤️Приветствуем вас в нашем боте ReShopBot по покупке/ремонту/заказу техники Iphone!📱\n'
                         f'\n'
                         f'➡ Вы можете ознакомиться с услугами которые предоставляются прямо сейчас нажав на кнопку - <b>Услуги📄</b>\n'
                         f'➡ Также наш канал со всей актуальной информацией тут - <b>Наш канал📱</b>\n'
                         f'\n'
                         f'📱ReShop - Только честные предложения от проверенных продавцов!❤️\n'
                         f'\n', parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id -0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id -1)

    elif callback.data == 'usl':
        markup = types.InlineKeyboardMarkup()
        btn6 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
        btn5 = types.InlineKeyboardButton('Заказ📦', callback_data='dost')
        btn4 = types.InlineKeyboardButton('Ремонт🛠', callback_data='rem')
        btn3 = types.InlineKeyboardButton('Покупка💵', callback_data='pok')
        markup.row(btn3, btn4, btn5)
        markup.row(btn6)
        bot.send_message(callback.message.chat.id, f'📱Здесь предоставлены все актуальные услуги которые мы предоставляем:💻️\n'
                                          f'\n'
                                          f'➡Покупка💵 - Покупка актульных слотов Apple которые предоставлены в нашем магазине (Предложения на @ReShop73)\n'
                                          f'\n'
                                          f'➡Ремонт🛠 - Ремонт вашей техники Apple (От прошивки до замены дисплея)\n'
                                          f'\n'
                                          f'➡Заказ📦 - Покупка техники Apple на заказ (Продавцы ищут слот специально для вас)\n'
                                          f'\n'
                                          f'⬇Выбери ниже что тебе нужно⬇', parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)

    elif callback.data == 'pok':
        markup = types.InlineKeyboardMarkup()
        btn6 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
        btn3 = types.InlineKeyboardButton('Оформить Заявку✍', callback_data='pok_z')
        markup.row(btn3)
        markup.row(btn6)
        bot.send_message(callback.message.chat.id, f'➡Покупка💵 - Покупка актульных слотов Apple которые предоставлены в нашем магазине\n'
                                                   f'\n'
                                                   f'Все активные слоты с Iphone на @ReShop73\n'
                                                   f'\n'
                                                   f'⬇Выбери ниже что тебе нужно⬇', parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)

    elif callback.data == 'rem':
        markup = types.InlineKeyboardMarkup()
        btn6 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
        btn3 = types.InlineKeyboardButton('Оформить Заявку✍', callback_data='rem_z')
        markup.row(btn3)
        markup.row(btn6)
        bot.send_message(callback.message.chat.id, f'➡Ремонт🛠 - Ремонт вашей техники Apple (От прошивки до замены дисплея)\n'
                                                   f'\n'
                                                   f'\n'
                                                   f'Прошивка и обновление Iphone и IOS\n'
                                                   f'\n'
                                                   f'-Прошивка и обновление Iphone - 249 рублей\n'
                                                   f'-Обновление IOS - 199 рублей\n'
                                                   f'\n'
                                                   f'*Модели: 6, 6 Plus, 6S, 6S Plus, SE (2016), SE (2022), 7, 7 Plus, 8, 8 Plus, X, XS, XR, 11, 12, 13, 14, 15, 16 (Pro, Pro Max тоже входят)\n'
                                                   f'\n'
                                                   f'Замена стекла дисплея/задней крышки\n'
                                                   f'\n'
                                                   f'-Заменя стекла дисплея - *Iphone 6-X - 859 рублей; Iphone XR-13 - 999 рублей; Iphone 14-15 - 1199 рублей\n'
                                                   f'-Заменя задней крышки - *Iphone 6-X -  999 рублей; Iphone XR-13 - 1299 рублей; Iphone 14-15 - 2199 рублей\n'
                                                   f'\n'
                                                   f'*Модели: 6, 6 Plus, 6S, 6S Plus, SE (2016), SE (2022), 7, 7 Plus, 8, 8 Plus, X, XS, XR, 11, 12, 13, 14, 15, 16 (Pro, Pro Max тоже входят)\n'
                                                   f'\n'
                                                   f'Замена АКБ\n'
                                                   f'\n'
                                                   f'-Оригинал -\n'
                                                   f'*Iphone 6-8 - 1199 рублей\n'
                                                   f'*Iphone X/XS - 1599 рублей\n'
                                                   f'*Iphone XR - 1749 рублей\n'
                                                   f'*Iphone 11 - 1949 рублей\n'
                                                   f'*Iphone 12 - 2199 рублей\n'
                                                   f'*Iphone 13 - 2299 рублей\n'
                                                   f'*Iphone 14 - 2749 рублей\n'
                                                   f'*Iphone 15 - 3549 рублей\n'
                                                   f'\n'
                                                   f'-Копия - \n'
                                                   f'*Iphone 6-8 - 699 рублей\n'
                                                   f'*Iphone X/XS - 899 рублей\n'
                                                   f'*Iphone XR - 949 рублей\n'
                                                   f'*Iphone 11 - 1049 рублей\n'
                                                   f'*Iphone 12 - 1199 рублей\n'
                                                   f'*Iphone 13 - 1399 рублей\n'
                                                   f'*Iphone 14 - 1899 рублей\n'
                                                   f'*Iphone 15 - 2449 рублей\n'
                                                   f'\n'
                                                   f'*Модели: 6, 6 Plus, 6S, 6S Plus, SE (2016), SE (2022), 7, 7 Plus, 8, 8 Plus, X, XS, XR, 11, 12, 13, 14, 15, 16 (Pro, Pro Max тоже входят)\n'
                                                   f'\n'
                                                   f'Замена дисплея\n'
                                                   f'\n'
                                                   f'-Оригинал -\n'
                                                   f'*Iphone 6-8 - 2999 рублей\n'
                                                   f'*Iphone X/XS - 4999 рублей\n'
                                                   f'*Iphone XR - 4399 рублей\n'
                                                   f'*Iphone 11 - 4999 рублей (Pro - 9199 рублей; Pro Max - 12199 рублей)\n'
                                                   f'*Iphone 12/12 Pro - 9999 рублей (Pro Max - 16999)\n'
                                                   f'*Iphone 13 - 9999 рублей (Pro - 14199; Pro Max - 20999)\n'
                                                   f'*Iphone 14 - 13299 рублей (Pro - 21999; Pro Max - 29999)\n'
                                                   f'*Iphone 15 - 26999 рублей (Pro - 35699)\n'
                                                   f'\n'
                                                   f'-Копия -\n'
                                                   f'*Iphone 6-8 - 999 рублей\n'
                                                   f'*Iphone X/XS - 1649 рублей\n'
                                                   f'*Iphone XR - 2699 рублей\n'
                                                   f'*Iphone 11 - 3099 рублей\n'
                                                   f'*Iphone 12 - 4199 рублей\n'
                                                   f'*Iphone 13 - 5899 рублей\n'
                                                   f'*Iphone 14 - 6199 рублей\n'
                                                   f'*Iphone 15 - 8399 рублей\n'
                                                   f'\n'
                                                   f'*Модели: 6, 6 Plus, 6S, 6S Plus, SE (2016), SE (2022), 7, 7 Plus, 8, 8 Plus, X, XS, XR, 11, 12, 13, 14, 15, 16 (Pro, Pro Max тоже входят)\n'
                                                   f'\n'
                                                   f'Восстановление по Icloud\n'
                                                   f'\n'
                                                   f'-Восстановление если телефон не сносился(с сохранением функций *Iphone 6-X) - 849 рублей\n'
                                                   f'-Восстановление если телефон не сносился(с сохранением функций *Iphone Xs-16) - Цену узнать у работника -Восстановление если телефон сносился до нуля(Без возможности пользоваться SIM *Iphone 5-16) - Цену узнать у работников \n'
                                                   f'\n'
                                                   f'РЕМОНТ ТОЛЬКО В ГОРОДЕ УЛЬЯНОВСК!\n'
                                                   f'\n'
                                                   f'⬇Выбери ниже что тебе нужно⬇', parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)

    elif callback.data == 'dost':
        markup = types.InlineKeyboardMarkup()
        btn6 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
        btn3 = types.InlineKeyboardButton('Оформить Заявку✍', callback_data='dost_z')
        markup.row(btn3)
        markup.row(btn6)
        bot.send_message(callback.message.chat.id, f'➡Заказ📦 - Покупка техники Apple на заказ (Продавцы ищут слот специально для вас)\n'
                                                   f'\n'
                                                   f'Возможность выбрать бюджет, выбрать состояние (новый, б/у), выбрать комплектацию.\n'
                                                   f'\n'
                                                   f'Для этого нужно:\n'
                                                   f'1))Обсудить бюджет, состояние, комплектацию и сроки отправки/получения Iphone.\n'
                                                   f'2)Внести предоплату - 20% от стоимости заказа\n'
                                                   f'3)И ожидать пока наш сотрудник отправит вам телефон(сотрудник всегда будет на связи и будет сообщать на каком этапе сборка/поиск заказа).\n'
                                                   f'\n'
                                                   f'⬇Выбери ниже что тебе нужно⬇', parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)

    elif callback.data == 'pok_z':
        markup = types.InlineKeyboardMarkup()
        btn6 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
        markup.row(btn6)
        bot.send_message(callback.message.chat.id, f'Напишите название и стоимость Iphone(как в объявлении)\n'
                                                   f'\n'
                                                   f'<b>Важно! Если у вас нет Username, оставьте свой номер телефона в конце сообщения,иначе мы не сможем связаться с вами!</b>'
                                                   f'\n'
                                                   f'\n'
                                                   f'Ожидайте пока вам напишет продавец в ЛС для уточнения моментов отправки\n'
                                                   f'\n', parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)
        bot.register_next_step_handler(callback.message, pok_z1)

    elif callback.data == 'rem_z':
        markup = types.InlineKeyboardMarkup()
        btn6 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
        markup.row(btn6)
        bot.send_message(callback.message.chat.id, f'Напишите название и стоимость услуги + модель вашего Iphone\n'
                                                   f'\n'
                                                   f'<b>Важно! Если у вас нет Username, оставьте свой номер телефона в конце сообщения,иначе мы не сможем связаться с вами!</b>'
                                                   f'\n'
                                                   f'\n'
                                                   f'Ожидайте пока вам напишет сотрудник в ЛС для уточнения моментов и обсуждения моментов сделки\n'
                                                   f'\n', parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)
        bot.register_next_step_handler(callback.message, rem_z1)

    elif callback.data == 'dost_z':
        markup = types.InlineKeyboardMarkup()
        btn6 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
        markup.row(btn6)
        bot.send_message(callback.message.chat.id, f'Напишите модель, комплектацию, цвет и бюджет Iphone, который хотите заказать \n'
                                                   f'\n'
                                                   f'<b>Важно! Если у вас нет Username, оставьте свой номер телефона в конце сообщения,иначе мы не сможем связаться с вами!</b>'
                                                   f'\n'
                                                   f'\n'
                                                   f'Ожидайте пока вам напишет сотрудник в ЛС для уточнения моментов и обсуждения моментов сделки\n'
                                                   f'\n', parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)
        bot.register_next_step_handler(callback.message, dost_z1)

    elif callback.data == 'help':
        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton('Главная💻️', callback_data='start')
        btn2 = types.InlineKeyboardButton('Услуги📄', callback_data='usl')
        markup.row(btn1, btn2)
        btn3 = types.InlineKeyboardButton('Поддержка 💬', callback_data='support')
        markup.row(btn3)

        bot.send_message(callback.message.chat.id, f'💬Ты обратился за помощью в боте!🎧\n'
                                          f'\n'
                                          f'Комманды бота:\n'
                                          f'/start - Главная\n'
                                          f'/help - Помощь\n'
                                          f'/support - Поддержка бота\n'
                                          f'/usl - Услуги которые мы предоставляем\n'
                                          f'/reviews - Отзывы о нас\n'
                                          f'\n'
                                          f'📱ReShop - Только честные предложения от проверенных продавцов!❤\n',
                         parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)

    elif callback.data == 'support':
        markup = types.InlineKeyboardMarkup()
        btn4 = types.InlineKeyboardButton('Главная 💻️', callback_data='start')
        btn5 = types.InlineKeyboardButton('Написать в поддержку бота💬', url='https://t.me/ReShopManager')
        btn6 = types.InlineKeyboardButton('Помощь🎧', callback_data='help')
        markup.row(btn5)
        markup.row(btn4, btn6)
        bot.send_message(callback.message.chat.id, f'💬Ты обратился в поддержку бота🎧\n'
                                          f'⬇Выбери ниже что тебе нужно⬇', parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)

    elif callback.data == 'admins':
        conn = sqlite3.connect('./RS.sql')
        cur = conn.cursor()

        cur.execute(f'SELECT name FROM users WHERE perm = 1')
        name = cur.fetchall()

        markup = types.InlineKeyboardMarkup()
        btn1 = types.InlineKeyboardButton('Добавить админа➕', callback_data='dob_admins')
        btn2 = types.InlineKeyboardButton('Удалить админа❌', callback_data='uni_admins')
        markup.row(btn1)
        markup.row(btn2)
        bot.send_message(callback.message.chat.id, f'Админы сейчас:\n'
                                                   f'{name}\n', parse_mode='html', reply_markup=markup)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)

        conn.commit()
        cur.close()
        conn.close()

    elif callback.data == 'dob_admins':
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)
        bot.send_message(callback.message.chat.id, f'Напишите ID нового админа:\n')
        bot.register_next_step_handler(callback.message, admins_conf)

    elif callback.data == 'uni_admins':
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 0)
        bot.delete_message(callback.message.chat.id, callback.message.message_id - 1)
        bot.send_message(callback.message.chat.id, f'Напишите ID админа:\n')
        bot.register_next_step_handler(callback.message, admins_conf_uni)

def pok_z1(message):
    use = message.from_user.username
    txt = message.text
    admin1 = 1869905379
    admin2 = 6749554447

    bot.send_message(admin1, f'Новая заявка! | Покупка\n'
                             f'\n'
                             f'{txt}\n'
                             f'\n'
                             f'@{use}', parse_mode='HTML')
    bot.send_message(admin2, f'Новая заявка! | Покупка\n'
                             f'\n'
                             f'{txt}\n'
                             f'\n'
                             f'@{use}', parse_mode='HTML')

def rem_z1(message):
    use = message.from_user.username
    txt = message.text
    admin1 = 1869905379
    admin2 = 6749554447

    bot.send_message(admin1, f'Новая заявка! | Ремонт\n'
                             f'\n'
                             f'{txt}\n'
                             f'\n'
                             f'@{use}', parse_mode='HTML')
    bot.send_message(admin2, f'Новая заявка! | Ремонт\n'
                             f'\n'
                             f'{txt}\n'
                             f'\n'
                             f'@{use}', parse_mode='HTML')

def dost_z1(message):
    use = message.from_user.username
    txt = message.text
    admin1 = 1869905379
    admin2 = 6749554447

    bot.send_message(admin1, f'Новая заявка! | Заказ\n'
                             f'\n'
                             f'{txt}\n'
                             f'\n'
                             f'@{use}', parse_mode='HTML')
    bot.send_message(admin2, f'Новая заявка! | Заказ\n'
                             f'\n'
                             f'{txt}\n'
                             f'\n'
                             f'@{use}', parse_mode='HTML')

def admins_conf(message):
    admins_conf = message.text

    conn = sqlite3.connect('./RS.sql')
    cur = conn.cursor()

    cur.execute(f'UPDATE users SET perm = 1 WHERE use = {admins_conf}')

    bot.delete_message(message.chat.id, message.message_id - 1)
    bot.delete_message(chat.id, message.message_id - 1)
    bot.send_message(message.chat.id, f'Админ успешно добавлен!\n', parse_mode='HTML')
    bot.register_next_step_handler(message, panel)

    conn.commit()
    cur.close()
    conn.close()


def admins_conf_uni(message):
    admins_conf = message.text

    conn = sqlite3.connect('./RS.sql')
    cur = conn.cursor()

    cur.execute(f'UPDATE users SET perm = 0 WHERE use = {admins_conf}')

    bot.delete_message(message.chat.id, message.message_id - 1)
    bot.delete_message(chat.id, message.message_id - 1)
    bot.send_message(message.chat.id, f'Админ успешно удален!\n', parse_mode='HTML')
    bot.register_next_step_handler(message, panel)

    conn.commit()
    cur.close()
    conn.close()

bot.polling(none_stop=True)