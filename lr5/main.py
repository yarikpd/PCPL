import os

from telebot import TeleBot, types
from dotenv import load_dotenv


def create_bot(token):
    bot = TeleBot(token, threaded=False)
    buttons = {
        'test_1': 'Кнопка 1',
        'test_2': 'Кнопка 2',
        'test_3': 'Кнопка 3',
    }

    @bot.message_handler(commands=['start'])
    def start(message):
        keyboard = types.InlineKeyboardMarkup(row_width=2)
        keyboard.add(*[
            types.InlineKeyboardButton(label, callback_data=key)
            for key, label in buttons.items()
        ])
        bot.send_message(
            message.chat.id,
            'Тестовый бот. Выберите кнопку:',
            reply_markup=keyboard,
        )

    @bot.callback_query_handler(func=lambda call: call.data in buttons)
    def handle_button(call):
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            f'Вы нажали «{buttons[call.data]}».',
        )

    @bot.message_handler(content_types=['text'])
    def handle_text(message):
        bot.send_message(message.chat.id, 'Введите /start для выбора кнопки.')

    return bot


def main():
    token = os.environ.get('BOT_TOKEN')
    if not token:
        raise SystemExit('Укажите токен Telegram-бота в переменной BOT_TOKEN.')

    bot = create_bot(token)
    print('Тестовый бот запущен.')
    bot.infinity_polling()


if __name__ == '__main__':
    load_dotenv()
    main()
