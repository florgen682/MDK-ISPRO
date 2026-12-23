import os
"""Учебный калькулятор (МДК 02.02)."""

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def modulo(a, b):
    return a % b


def power(a, b):
    return a ** b


def square_root(a):
    if a < 0:
        raise ValueError("корень из отрицательного числа не определён")
    return math.sqrt(a)


def calculate(a, op, b=None):
    if op == "+":
        return add(a, b)
    elif op == "-":
        return subtract(a, b)
    elif op == "*":
        return multiply(a, b)
    elif op == "/":
        return divide(a, b)
    elif op == "%":
        return modulo(a, b)
    elif op == "**":
        return power(a, b)
    elif op == "sqrt":
        return square_root(a)
    else:
        raise ValueError("неизвестная операция " + repr(op))


HISTORY_SIZE = 5


def add_to_history(history, record):
    history.append(record)
    if len(history) > HISTORY_SIZE:
        del history[0]


def process(first, op, second):
    """Вычисляет одну строку ввода без обращения к консоли.

    Возвращает пару (сообщение для пользователя, запись истории).
    Если вычисление не удалось, запись истории равна None.
    """
    try:
        a = float(first)
        b = float(second)
    except ValueError:
        return "Ошибка: нужно ввести число", None
    try:
        result = calculate(a, op, b)
    except ZeroDivisionError:
        return "Ошибка: деление на ноль недопустимо", None
    except ValueError as error:
        return f"Ошибка: {error}", None
    if op == "sqrt":
        record = f"sqrt({a}) = {result}"
    else:
        record = f"{a} {op} {b} = {result}"
    return f"Результат: {result}", record


def main():
    history = []
    print("Калькулятор. Для выхода введите q, для истории - h.")
    while True:
        first = input("Первое число: ")
        if first == "q":
            break
        if first == "h":
            if not history:
                print("История пуста")
            for record in history:
                print(record)
            continue
        op = input("Операция (+, -, *, /, %, **, sqrt): ")
        if op == "sqrt":
            second = "0"
        else:
            second = input("Второе число: ")
        message, record = process(first, op, second)
        print(message)
        if record is not None:
            add_to_history(history, record)


if __name__ == "__main__":
    main()
