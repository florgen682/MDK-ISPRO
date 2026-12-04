"""Учебный калькулятор (МДК 02.02)."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def power(a, b):
    return a ** b


def calculate(a, op, b):
    if op == "+":
        return add(a, b)
    elif op == "-":
        return subtract(a, b)
    elif op == "*":
        return multiply(a, b)
    elif op == "/":
        return divide(a, b)
    elif op == "**":
        return power(a, b)
    else:
        raise ValueError("неизвестная операция " + repr(op))


def main():
    print("Калькулятор. Для выхода введите q вместо первого числа.")
    while True:
        first = input("Первое число: ")
        if first == "q":
            break
        op = input("Операция (+, -, *, /, **): ")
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
