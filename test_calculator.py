import unittest

from calculator import (
    add, calculate, divide, modulo, multiply, power, square_root, subtract,
)


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_modulo(self):
        self.assertEqual(modulo(17, 5), 2)

    def test_square_root(self):
        self.assertEqual(square_root(16), 4)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_square_root_of_negative_raises(self):
        with self.assertRaises(ValueError):
            square_root(-4)

    def test_unknown_operation_raises(self):
        with self.assertRaises(ValueError):
            calculate(1, "?", 2)


if __name__ == "__main__":
    unittest.main()
