# tests/test_convert_number.py

import unittest
from src.convert_number import convert_number


class TestConvertNumber(unittest.TestCase):

    # Ciclo TDD 1: casos muy simples (solo sumas)
    def test_single_I(self):
        self.assertEqual(convert_number("I"), "1")

    def test_multiple_I(self):
        self.assertEqual(convert_number("II"), "2")
        self.assertEqual(convert_number("III"), "3")

    # Ciclo TDD 2: nuevos símbolos sin resta
    def test_basic_symbols(self):
        self.assertEqual(convert_number("V"), "5")
        self.assertEqual(convert_number("X"), "10")

    # Ciclo TDD 3: casos con notación sustractiva
    def test_subtractive_notation(self):
        self.assertEqual(convert_number("IV"), "4")   # 5 - 1
        self.assertEqual(convert_number("IX"), "9")   # 10 - 1

    # Ciclo TDD 4: combinaciones más complejas
    def test_combinations(self):
        self.assertEqual(convert_number("XX"), "20")     # 10 + 10
        self.assertEqual(convert_number("XIV"), "14")    # 10 + (5 - 1)
        self.assertEqual(convert_number("XL"), "40")     # 50 - 10
        self.assertEqual(convert_number("XC"), "90")     # 100 - 10
        self.assertEqual(convert_number("LVIII"), "58")  # 50 + 5 + 1 + 1 + 1

    # Ciclo TDD 5: números grandes
    def test_large_numbers(self):
        self.assertEqual(convert_number("M"), "1000")
        self.assertEqual(convert_number("MCMXCIV"), "1994")
        # 1000 + (1000 - 100) + (100 - 10) + (5 - 1)


if __name__ == "__main__":
    unittest.main()
