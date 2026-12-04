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


def main():
    print("Калькулятор. Для выхода введите q вместо первого числа.")
    while True:
        first = input("Первое число: ")
        if first == "q":
            break
        op = input("Операция (+, -, *, /, %, **, sqrt): ")
        if op == "sqrt":
            second = "0"
        else:
            second = input("Второе число: ")
        try:
            a = float(first)
            b = float(second)
        except ValueError:
            print("Ошибка: нужно ввести число")
            continue
        try:
            result = calculate(a, op, b)
        except ZeroDivisionError:
            print("Ошибка: деление на ноль недопустимо")
            continue
        except ValueError as error:
            print("Ошибка:", error)
            continue
        print("Результат:", result)


if __name__ == "__main__":
    main()
