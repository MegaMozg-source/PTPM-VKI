import unittest
import os
from src.parser import ForumParser
from src.database import DatabaseRepository

class TestForumParser(unittest.TestCase):
    def setUp(self):
        self.parser = ForumParser()
        self.repo = DatabaseRepository(':memory:')
        self.fixture_path = os.path.join(os.path.dirname(__file__), 'fixture.html')

    def test_parse_html_extracts_data_correctly(self):
        with open(self.fixture_path, 'r', encoding='utf-8') as f:
            html = f.read()
        parsed_data = self.parser.parse_html(html)
        self.assertEqual(len(parsed_data), 2)
        self.assertEqual(parsed_data[0]['id'], 1111111)
        self.assertEqual(parsed_data[0]['name'], 'ivan_dev')
        self.assertEqual(parsed_data[1]['message'], 'А я тут пишу код на Python.')

    def test_save_to_db(self):
        with open(self.fixture_path, 'r', encoding='utf-8') as f:
            html = f.read()
        parsed_data = self.parser.parse_html(html)
        self.parser.save_to_db(parsed_data, self.repo)
        comment = self.repo.get_by_id(1111111)
        self.assertIsNotNone(comment)
        self.assertEqual(comment['name'], 'ivan_dev')

if __name__ == '__main__':
    unittest.main()