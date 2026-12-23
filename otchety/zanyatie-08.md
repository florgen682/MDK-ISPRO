# Занятие 8. Тесты, GitHub Actions и основы CI

> В примерах сохранена учебная нумерация. [Сверка с GitHub](sprint.md). Команды работы с ветками описывают ход упражнения.

Файлы: [`test_calculator.py`](../test_calculator.py),
[`.github/workflows/python-ci.yml`](../.github/workflows/python-ci.yml).
Issue #7 «Добавить автоматическую проверку проекта» — в [`issues-i-pr.md`](issues-i-pr.md).

## Практическое задание №8

**Этапы 1–3.** `git checkout main && git pull && git status` → чисто.
`git checkout -b feature/ci`.

**Этап 4. Тесты** — 5 тестов для существующих функций `add`, `subtract`, `multiply`,
`power`, `divide` ([лог](logi/l8_success.log)):

```
$ python -m unittest discover -v
test_add (test_calculator.CalculatorTests.test_add) ... ok
test_divide (test_calculator.CalculatorTests.test_divide) ... ok
test_multiply (test_calculator.CalculatorTests.test_multiply) ... ok
test_power (test_calculator.CalculatorTests.test_power) ... ok
test_subtract (test_calculator.CalculatorTests.test_subtract) ... ok
----------------------------------------------------------------------
Ran 5 tests in 0.000s
OK
```

**Этап 5. Workflow** `.github/workflows/python-ci.yml` — по образцу занятия (checkout →
setup-python → `compileall` → `unittest`). YAML проверен парсером: структура
`jobs → test → steps` разобрана без ошибок.

**Этапы 6–7.** `git commit -m "Add automated CI checks"`, `git push -u origin feature/ci`,
PR `feature/ci` → `main` с `Closes #7` (текст PR — в `issues-i-pr.md`).

**Этап 8. Успешный запуск:** Actions → *Python CI* → job `test`. Все шаги зелёные,
статус **Success**.

**Этап 9. Специально полученная ошибка.** Коммит `199b2f6 Demonstrate failing CI`:
ожидаемое значение в `test_power` заменено на заведомо неверное (9 вместо 8)
([лог](logi/l8_failure.log)):

```
test_power (test_calculator.CalculatorTests.test_power) ... FAIL
======================================================================
FAIL: test_power (test_calculator.CalculatorTests.test_power)
----------------------------------------------------------------------
  File "test_calculator.py", line 17, in test_power
    self.assertEqual(power(2, 3), 9)
AssertionError: 8 != 9
----------------------------------------------------------------------
Ran 5 tests in 0.001s
FAILED (failures=1)
```

**Причина Failure:** упал шаг *Run tests*. `power(2, 3)` правильно возвращает 8, а тест
ожидал 9. Ошибка была в самом тесте, сделанная намеренно. Команда `unittest` завершилась с
кодом 1, поэтому workflow получил статус **Failure**.
После этого коммит `5c3b302 Restore correct expected value in power test` вернул значение 8,
и тесты снова проходят.

> Наблюдение при локальной работе: после правки 9 → 8 тест сначала продолжал падать. Файл был
> изменён в ту же секунду и имел тот же размер, поэтому Python взял устаревший байт-код из
> `__pycache__`. После удаления `__pycache__` тесты прошли. В CI такого не бывает: runner
> каждый раз начинает с чистого окружения.

**Этап 10.** Merge `feature/ci` → `main` (коммит `d5ac776`, `Closes #7`), карточка — в Done.

## Домашнее задание

Ветка `feature/more-tests` (коммит `3cd36e9`), добавлено 5 тестов, из них 3 на ошибочные
сценарии ([лог](logi/l8_hw.log)):

| Тест | Что проверяет |
|---|---|
| `test_modulo` | `17 % 5 == 2` |
| `test_square_root` | `sqrt(16) == 4` |
| `test_divide_by_zero_raises` | `divide(5, 0)` → `ZeroDivisionError` |
| `test_square_root_of_negative_raises` | `square_root(-4)` → `ValueError` |
| `test_unknown_operation_raises` | `calculate(1, "?", 2)` → `ValueError` |

```
Ran 10 tests in 0.000s
OK
```

**Почему зелёный CI не доказывает правильность функции.** CI проверяет только то, что
записано в тестах. Если тестов мало или они проверяют не те случаи, ошибка останется
незамеченной. Тест может проверять неверное ожидание: если автор ошибся в требовании, тест
закрепит ошибку. Тест может вообще ничего не проверять (вызвать функцию без `assert`), и
статус всё равно будет зелёным. Пограничные случаи (ноль, отрицательные числа, неверный ввод)
часто не покрыты. Наконец, CI не знает требований заказчика и не оценивает удобство и смысл
решения. Это остаётся задачей Code Review и ручной проверки критериев приёмки.

## Контрольные вопросы

1. **CI** (Continuous Integration, непрерывная интеграция) — практика частого объединения
   изменений с автоматической проверкой каждого. Она решает проблему «сломали `main` и не
   заметили» и проблему «у меня на компьютере работает».
2. **GitHub Actions** — встроенный в GitHub механизм автоматизации. Он запускает описанные в
   YAML сценарии (workflow) по событиям репозитория.
3. **Где хранятся workflow:** в папке `.github/workflows/`, файлы `*.yml` или `*.yaml`.
4. **Event, job, step.** Event — событие, которое запускает workflow (`push`,
   `pull_request`). Job — группа шагов, выполняемая на одном runner. Step — отдельная команда
   или action внутри job.
5. **Зачем `actions/checkout`?** Runner стартует пустым. `checkout` скачивает код
   репозитория, без него проверять нечего.
6. **Зачем явно задавать версию Python?** Чтобы проверка шла на известной версии, совпадающей
   с той, что используют разработчики. Иначе результат зависит от того, что предустановлено
   на runner, и может меняться без изменений в коде.
7. **`python -m unittest discover -v`** находит файлы `test*.py`, запускает все тесты
   классов `unittest.TestCase` и подробно выводит результат каждого теста.
8. **Где смотреть причину падения:** вкладка *Actions* → нужный запуск → job `test` →
   красный шаг → последние строки журнала (команда, код возврата, текст ошибки).
9. **Почему не сливать PR с красным CI?** В `main` попадёт неработающий или непроверенный
   код. Он сломает работу остальным участникам, а все следующие ветки унаследуют ошибку.
10. **CI и DoD.** К Definition of Done добавляется условие «последний запуск GitHub Actions
    успешен». Зелёный статус становится обязательным доказательством готовности задачи,
    красный означает, что переводить карточку в Done рано.
