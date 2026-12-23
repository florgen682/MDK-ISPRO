![Python CI](https://github.com/florgen682/MDK-ISPRO/actions/workflows/python-ci.yml/badge.svg)

# Учебные работы · Группа 318

Исломов Абдухамид Исломхон угли

|Предмет|Материалы|Проверка|
|---|---|---|
|[Архитектура аппаратных средств](subjects/Architecture/README.md)|Введение, лекции 2–5, [ИИ-ускоритель C](subjects/Architecture/AI/README.md), расчёты XLSX|[Время и ограничения](subjects/Architecture/check.png)|
|[МДК 02.01 · ТРПО](subjects/02.01/README.md)|Основы UML, занятия 2–8, требования, UML, модель будильника|[9 сценариев](subjects/02.01/check.png)|
|[МДК 02.02 · ИСРПО](subjects/02.02/README.md)|Занятия 1–11, калькулятор и отчёты ниже|[30 тестов](subjects/02.02/check.png)|

Калькулятор и его тесты находятся в корне для запуска существующего workflow. Для проверки модели будильника выполните python subjects/02.01/alarm.py.

## МДК 02.02 · Инструментальные средства разработки ПО

Номера задач и PR в старых отчётах относятся к проектам описаний. Статус публикации приведён в [протоколе проверки](subjects/02.02/README.md).

Выполненные практические работы по МДК 02.02, занятия 1–11. Главный проект —
консольный калькулятор, который развивался от занятия к занятию: обработка ошибок,
Git, Agile, Issues, CI, линтер, покрытие, регрессионные тесты, рефакторинг и выпуск версии.

## Отчёты по занятиям

| № | Тема | Отчёт | Код |
|---|---|---|---|
| 1 | Обзор инструментальных средств, компилятор и интерпретатор | [zanyatie-01](otchety/zanyatie-01.md) | [`lab01/`](lab01) |
| 2 | Фазы трансляции программы на C | [zanyatie-02](otchety/zanyatie-02.md) | [`lab02/`](lab02) |
| 3 | Виды ошибок, отладка (pdb, gdb), исключения | [zanyatie-03](otchety/zanyatie-03.md) | [`lab03/`](lab03), [`calculator.py`](calculator.py) |
| 4 | Основы Git | [zanyatie-04](otchety/zanyatie-04.md) | история коммитов |
| 5 | Слияние веток, конфликт, GitHub | [zanyatie-05](otchety/zanyatie-05.md) | история коммитов |
| 6 | Жизненный цикл ПО, Waterfall и Agile, Scrum | [zanyatie-06](otchety/zanyatie-06.md) | `feature/sqrt`, `feature/modulo` |
| 7 | GitHub Issues, Projects, Kanban | [zanyatie-07](otchety/zanyatie-07.md) | `feature/history` |
| 8 | Тесты, GitHub Actions, CI | [zanyatie-08](otchety/zanyatie-08.md) | [`test_calculator.py`](test_calculator.py), [workflow](.github/workflows/python-ci.yml) |
| 9 | flake8, coverage, защита ветки main | [zanyatie-09](otchety/zanyatie-09.md) | [`.flake8`](.flake8), [`requirements-dev.txt`](requirements-dev.txt) |
| 10 | Регрессионные тесты и Code Review | [zanyatie-10](otchety/zanyatie-10.md) | [`division_case.py`](division_case.py), [`test_division_contract.py`](test_division_contract.py) |
| 11 | Рефакторинг и выпуск версии | [zanyatie-11](otchety/zanyatie-11.md) | [`CHANGELOG.md`](CHANGELOG.md), тег `v0.1.0` |

Все отчёты одним файлом Word: [otchety/ИСПРО_МДК_02.02_отчёт.docx](otchety/ИСПРО_МДК_02.02_отчёт.docx).

Тексты всех Issues и Pull Request — в [otchety/issues-i-pr.md](otchety/issues-i-pr.md).
Исходные логи команд (вывод тестов, flake8, coverage, gdb, конфликт слияния) — в
[`otchety/logi/`](otchety/logi).

## Калькулятор

```
python calculator.py
```

Операции: `+`, `-`, `*`, `/`, `%`, `**`, `sqrt`. Команды вместо первого числа:
`h` — история последних 5 вычислений, `q` — выход.

```
Калькулятор. Для выхода введите q, для истории - h.
Первое число: 10
Операция (+, -, *, /, %, **, sqrt): /
Второе число: 0
Ошибка: деление на ноль недопустимо
```

## Проверки

```
python -m pip install -r requirements-dev.txt
python -m flake8 .
python -m coverage run -m unittest discover -v
python -m coverage report -m --fail-under=80
```

Текущее состояние: 30 тестов проходят, flake8 без замечаний, покрытие 98 %.

## Что нужно сделать вручную на GitHub

Эти шаги выполняются только в веб-интерфейсе:

1. Создать Issues #1–#12 по текстам из `otchety/issues-i-pr.md` и Project «Calculator Sprint 1».
2. Включить защиту `main` (Settings → Branches): обязательный PR и проверка `test`.
3. Опубликовать релиз v0.1.0: Releases → Draft a new release → тег `v0.1.0` (Create new tag, ветка `main`) →
   название «Calculator v0.1.0» → текст из `CHANGELOG.md` → Publish release.
4. Сделать скриншоты для отчётов (история коммитов, Actions, защита ветки, заблокированный Merge).
