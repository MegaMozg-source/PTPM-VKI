import unittest
import sqlite3
from src.database import DatabaseRepository

class TestDatabaseRepository(unittest.TestCase):
    def setUp(self):
        self.repo = DatabaseRepository(':memory:')

    def test_add_success(self):
        self.assertTrue(self.repo.add(1, "User1", "Hello"))

    def test_add_duplicate_id_raises_error(self):
        self.repo.add(1, "User1", "Hello")
        with self.assertRaises(sqlite3.IntegrityError):
            self.repo.add(1, "User2", "Another")

    def test_get_by_id_success(self):
        self.repo.add(1, "User1", "Hello")
        self.assertEqual(self.repo.get_by_id(1)['name'], "User1")

    def test_get_by_id_not_found(self):
        self.assertIsNone(self.repo.get_by_id(99))

    def test_get_by_name_success(self):
        self.repo.add(1, "User1", "Hello")
        self.repo.add(2, "User1", "Second")
        self.assertEqual(len(self.repo.get_by_name("User1")), 2)

    def test_get_by_name_empty(self):
        self.assertEqual(self.repo.get_by_name("NoName"), [])

    def test_update_success(self):
        self.repo.add(1, "User1", "Old")
        self.assertTrue(self.repo.update(1, "New"))
        self.assertEqual(self.repo.get_by_id(1)['message'], "New")

    def test_update_non_existent(self):
        self.assertFalse(self.repo.update(99, "New"))

    def test_delete_success(self):
        self.repo.add(1, "User1", "Hello")
        self.assertTrue(self.repo.delete(1))
        self.assertIsNone(self.repo.get_by_id(1))

    def test_delete_non_existent(self):
        self.assertFalse(self.repo.delete(99))

if __name__ == '__main__':
    unittest.main()