import unittest
from string_processor import StringProcessor

class TestInsertSubstring(unittest.TestCase):
    def setUp(self):
        self.processor = StringProcessor()

    def test_insert_middle(self):
        # Тест 1: Путь A
        result = self.processor.insert_substring("hello", "world", 2)
        self.assertEqual("heworldllo", result)

    def test_insert_begin(self):
        # Тест 2: Путь B (pos < 0)
        result = self.processor.insert_substring("hello", "world", -1)
        self.assertEqual("worldhello", result)

    def test_insert_end(self):
        # Тест 3: Путь C (pos > len)
        result = self.processor.insert_substring("hello", "world", 10)
        self.assertEqual("helloworld", result)

    def test_empty_string(self):
        # Доп. тест: граничный
        result = self.processor.insert_substring("", "world", 0)
        self.assertEqual("world", result)

if __name__ == '__main__':
    unittest.main()