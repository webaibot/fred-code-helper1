import unittest
from bot.engine import BotEngine


class TestBotEngine(unittest.TestCase):
    def setUp(self):
        self.engine = BotEngine()

    def test_process_message_python(self):
        response = self.engine.process_message('test1', 'python')
        self.assertIn('Python', response)

    def test_process_message_template(self):
        response = self.engine.process_message('test2', 'template')
        self.assertIn('template for Python', response)

    def test_reset_session(self):
        self.engine.process_message('test3', 'python')
        self.engine.reset_session('test3')
        self.assertNotIn('test3', self.engine.sessions)


if __name__ == '__main__':
    unittest.main()