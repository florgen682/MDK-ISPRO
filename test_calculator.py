import unittest
from unittest.mock import patch

from calculator import (
    HISTORY_SIZE, add, add_to_history, calculate, divide, main, modulo,
    multiply, power, square_root, subtract,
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

    def test_modulo_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            modulo(5, 0)

    def test_square_root_of_negative_raises(self):
        with self.assertRaises(ValueError):
            square_root(-4)

    def test_unknown_operation_raises(self):
        with self.assertRaises(ValueError):
            calculate(1, "?", 2)


class CalculateDispatchTests(unittest.TestCase):
    """calculate() должна вызывать нужную операцию по её символу."""

    def test_each_operation(self):
        cases = [
            ("+", 6, 3, 9),
            ("-", 6, 3, 3),
            ("*", 6, 3, 18),
            ("/", 6, 3, 2),
            ("%", 7, 3, 1),
            ("**", 2, 5, 32),
        ]
        for op, a, b, expected in cases:
            with self.subTest(op=op):
                self.assertEqual(calculate(a, op, b), expected)

    def test_sqrt_ignores_second_argument(self):
        self.assertEqual(calculate(9, "sqrt"), 3)


class HistoryTests(unittest.TestCase):
    def test_keeps_only_last_records(self):
        history = []
        for i in range(HISTORY_SIZE + 2):
            add_to_history(history, str(i))
        self.assertEqual(len(history), HISTORY_SIZE)
        self.assertEqual(history[0], "2")
        self.assertEqual(history[-1], str(HISTORY_SIZE + 1))


def run_session(*answers):
    """Запускает main() с заданными ответами пользователя, возвращает вывод."""
    printed = []
    with patch("builtins.input", side_effect=answers), \
            patch("builtins.print", side_effect=lambda *a: printed.append(" ".join(map(str, a)))):
        main()
    return printed


class MainSessionTests(unittest.TestCase):
    def test_simple_calculation_and_history(self):
        output = run_session("2", "+", "3", "h", "q")
        self.assertIn("Результат: 5.0", output)
        self.assertIn("2.0 + 3.0 = 5.0", output)

    def test_empty_history(self):
        self.assertIn("История пуста", run_session("h", "q"))

    def test_division_by_zero_message(self):
        output = run_session("5", "/", "0", "q")
        self.assertIn("Ошибка: деление на ноль недопустимо", output)

    def test_text_instead_of_number(self):
        output = run_session("abc", "+", "1", "q")
        self.assertIn("Ошибка: нужно ввести число", output)

    def test_unknown_operation_message(self):
        output = run_session("1", "?", "2", "q")
        self.assertIn("Ошибка: неизвестная операция '?'", output)

    def test_modulo_and_power_output(self):
        output = run_session("7", "%", "3", "2", "**", "3", "q")
        self.assertIn("Результат: 1.0", output)
        self.assertIn("Результат: 8.0", output)

    def test_errors_are_not_added_to_history(self):
        output = run_session("5", "/", "0", "abc", "+", "1", "h", "q")
        self.assertIn("История пуста", output)

    def test_session_history_keeps_last_five(self):
        answers = []
        for i in range(1, 8):
            answers += [str(i), "+", "0"]
        output = run_session(*answers, "h", "q")
        records = [line for line in output if " + 0.0 = " in line]
        self.assertEqual(records[0], "3.0 + 0.0 = 3.0")
        self.assertEqual(len(records), HISTORY_SIZE)

    def test_sqrt_does_not_ask_second_number(self):
        output = run_session("16", "sqrt", "h", "q")
        self.assertIn("Результат: 4.0", output)
        self.assertIn("sqrt(16.0) = 4.0", output)


if __name__ == "__main__":
    unittest.main()
