import unittest
from converter import BaseConverter

class TestBaseConverter(unittest.TestCase):
    def setUp(self):
        self.converter = BaseConverter(12, 16)

    # Черный ящик: Валидные входы
    def test_valid_base12_to_hex(self):
        self.assertEqual(self.converter.convert('0'), '0')
        self.assertEqual(self.converter.convert('1'), '1')
        self.assertEqual(self.converter.convert('A'), 'A')   # 10 dec -> A
        self.assertEqual(self.converter.convert('B'), 'B')   # 11 dec -> B
        self.assertEqual(self.converter.convert('10'), 'C')  # 12 dec -> C
        self.assertEqual(self.converter.convert('14'), '10') # 16 dec -> 10
        self.assertEqual(self.converter.convert('1B'), '17') # 23 dec -> 17
        self.assertEqual(self.converter.convert('193'), 'FF') # 255 dec -> FF
        self.assertEqual(self.converter.convert('1710'), 'ABC') # 2748 dec -> ABC
        self.assertEqual(self.converter.convert('31B13'), 'FFFF') # 65535 dec -> FFFF

    # Черный ящик: Инвалидные входы
    def test_invalid_digit(self):
        with self.assertRaises(ValueError):
            self.converter.convert('C')  # C недопустим в base12
        with self.assertRaises(ValueError):
            self.converter.convert('1G')  # G invalid
        with self.assertRaises(ValueError):
            self.converter.convert('')    # Пустая строка
        with self.assertRaises(ValueError):
            self.converter.convert(' ')   # Только пробелы

    # Белый ящик: Нулевое значение (покрытие ветки if decimal == 0)
    def test_zero(self):
        self.assertEqual(self.converter.convert('0'), '0')

    # Белый ящик: регистров
    def test_lowercase(self):
        self.assertEqual(self.converter.convert('a'), 'A')    # 10 dec -> A
        self.assertEqual(self.converter.convert('b'), 'B')    # 11 dec -> B
        self.assertEqual(self.converter.convert('1a'), '16')  # 22 dec -> 16
        self.assertEqual(self.converter.convert('1b'), '17')  # 23 dec -> 17

    # Белый ящик: Максимальные цифры и несколько итераций цикла
    def test_max_digits_and_large(self):
        # Максимальные цифры base12
        self.assertEqual(self.converter.convert('B'), 'B')    # 11 dec -> B
        self.assertEqual(self.converter.convert('BB'), '8F')  # 143 dec -> 8F

        # Покрытие длинного цикла
        self.assertEqual(self.converter.convert('31B13'), 'FFFF')

    # Дополнительный тест: Граничные условия
    def test_boundary_conditions(self):
        # Максимальное 2-значное base12 число
        self.assertEqual(self.converter.convert('BB'), '8F')  # 143 dec -> 8F

        # Переход через границу (число, которое в hex имеет 3 цифры)
        self.assertEqual(self.converter.convert('100'), '90') # 144 dec -> 90

if __name__ == '__main__':
    unittest.main()