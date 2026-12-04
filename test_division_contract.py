"""Регрессионные тесты контракта divide(a, b) (занятие 10).

Контракт: для конечных чисел при b != 0 вернуть a / b;
при b == 0 (включая 0 / 0) вызвать ZeroDivisionError.
"""
import unittest

from division_case import divide


class DivisionContractTests(unittest.TestCase):
    def test_integer_result(self):
        self.assertEqual(divide(8, 2), 4)

    def test_fractional_result(self):
        self.assertAlmostEqual(divide(7, 2), 3.5)

    def test_negative_dividend(self):
        self.assertEqual(divide(-6, 2), -3)

    def test_zero_dividend(self):
        self.assertEqual(divide(0, 5), 0)

    def test_zero_divisor_raises(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_zero_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            divide(0, 0)

    def test_negative_zero_divisor_raises(self):
        # -0.0 == 0 в Python, поэтому -0.0 тоже нулевой делитель по контракту
        with self.assertRaises(ZeroDivisionError):
            divide(5, -0.0)


if __name__ == "__main__":
    unittest.main()
