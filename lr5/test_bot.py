import unittest
from unittest.mock import patch

from telebot import types

from lr5.main import create_bot


class TestBot(unittest.TestCase):
    def setUp(self):
        self.bot = create_bot('123456:TEST_TOKEN')
        self.user = {'id': 42, 'is_bot': False, 'first_name': 'Test'}
        self.message = {
            'message_id': 1,
            'date': 0,
            'chat': {'id': 42, 'type': 'private'},
            'from': self.user,
            'text': '/start',
            'entities': [{'type': 'bot_command', 'offset': 0, 'length': 6}],
        }

    def update(self, payload):
        update = types.Update.de_json({'update_id': 1, **payload})
        self.bot.process_new_updates([update])

    def test_start(self):
        with patch.object(self.bot, 'send_message') as send:
            self.update({'message': self.message})
            send.assert_called_once()
            chat_id, text = send.call_args.args
            keyboard = send.call_args.kwargs['reply_markup']
            buttons = [
                (button.text, button.callback_data)
                for row in keyboard.keyboard
                for button in row
            ]
            self.assertEqual(chat_id, 42)
            self.assertEqual(text, 'Тестовый бот. Выберите кнопку:')
            self.assertEqual(buttons, [
                ('Кнопка 1', 'test_1'),
                ('Кнопка 2', 'test_2'),
                ('Кнопка 3', 'test_3'),
            ])

    def test_buttons(self):
        for number in range(1, 4):
            with self.subTest(button=number):
                with patch.object(self.bot, 'send_message') as send, \
                        patch.object(self.bot, 'answer_callback_query') as answer:
                    self.update({'callback_query': {
                        'id': 'callback',
                        'from': self.user,
                        'chat_instance': 'test',
                        'message': self.message,
                        'data': f'test_{number}',
                    }})
                    answer.assert_called_once_with('callback')
                    send.assert_called_once_with(42, f'Вы нажали «Кнопка {number}».')

    def test_text(self):
        message = {**self.message, 'text': 'Тест', 'entities': []}
        with patch.object(self.bot, 'send_message') as send:
            self.update({'message': message})
            send.assert_called_once_with(
                42, 'Введите /start для выбора кнопки.',
            )


if __name__ == '__main__':
    unittest.main()
