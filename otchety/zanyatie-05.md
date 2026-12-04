# Занятие 5. Слияние веток и удалённые репозитории

## Практическое задание №5: конфликт слияния

Полный лог — [`logi/l5_conflict.log`](logi/l5_conflict.log).

```
$ git checkout -b fix-typo
# lab01/hello.c: "Dobro pozhalovat na kurs ISRPO!"
$ git commit -am "Исправлен текст приветствия: добавлен восклицательный знак"
$ git checkout main
# lab01/hello.c: "Dobro pozhalovat na kurs ISRPO (MDK 02.02)"
$ git commit -am "Уточнён текст приветствия: добавлено название МДК"
$ git merge fix-typo
Auto-merging lab01/hello.c
CONFLICT (content): Merge conflict in lab01/hello.c
Automatic merge failed; fix conflicts and then commit the result.
```

Содержимое файла в момент конфликта:

```c
<<<<<<< HEAD
    printf("Dobro pozhalovat na kurs ISRPO (MDK 02.02)\n");
=======
    printf("Dobro pozhalovat na kurs ISRPO!\n");
>>>>>>> fix-typo
```

**Разрешение.** Оставлен вариант, объединяющий обе правки: название МДК из `main` и
восклицательный знак из `fix-typo`. Маркеры конфликта удалены, программа проверена.

```c
    printf("Dobro pozhalovat na kurs ISRPO (MDK 02.02)!\n");
```

```
$ gcc -Wall lab01/hello.c -o hello && ./hello
Privet, mir!
Dobro pozhalovat na kurs ISRPO (MDK 02.02)!
$ git add lab01/hello.c
$ git commit -m "Разрешён конфликт слияния fix-typo в main"
$ git log --oneline --graph -4
*   6473c6e Разрешён конфликт слияния fix-typo в main
|\
| * 6c738cc Исправлен текст приветствия: добавлен восклицательный знак
* | 51e2ac9 Уточнён текст приветствия: добавлено название МДК
|/
```

**Публикация на GitHub.** Репозиторий: <https://github.com/florgen682/MDK-ISPRO>.

```
$ git remote add origin https://github.com/florgen682/MDK-ISPRO.git
$ git push -u origin <ветка>
```

История коммитов видна на вкладке *Commits* репозитория. Скриншот нужно сделать самостоятельно
в браузере.

## Домашнее задание: новая операция через ветку

Операция возведения в степень `**` добавлена в отдельной ветке и слита в `main`
([лог](logi/l5_hw.log)):

| Шаг | Команды | Кто |
|---|---|---|
| Клонирование | `git clone https://github.com/florgen682/MDK-ISPRO.git` | 2-й студент |
| Ветка | `git checkout -b add-power` | 2-й студент |
| Изменение | функция `power()` и ветка `elif op == "**"` в `calculator.py` | 2-й студент |
| Коммит | `git commit -am "Добавлена операция возведения в степень"` | 2-й студент |
| Публикация | `git push -u origin add-power` | 2-й студент |
| Получение | `git pull` / `git fetch origin add-power` | 1-й студент |
| Слияние | `git checkout main`, `git merge --no-ff add-power` | 1-й студент |

**Был ли конфликт?** Нет. С момента создания ветки `add-power` в `main` никто не менял
`calculator.py`, поэтому Git слил изменения автоматически:

```
$ git merge --no-ff add-power
Merge made by the 'ort' strategy.
 calculator.py | 8 +++++++-
```

Проверка: `2 ** 10` → `Результат: 1024.0`.

> Работа выполнялась в одном репозитории без второго участника, поэтому роли «1-й/2-й студент»
> показаны условно. Для сдачи в паре повторите шаги с соавтором (Settings → Collaborators).

## Контрольные вопросы

1. **Локальный и удалённый репозиторий.** Локальный находится на вашем компьютере, коммиты
   делаются в нём. Удалённый (например, на GitHub) — общая копия на сервере. Через него
   участники обмениваются коммитами командами `push`, `pull` и `fetch`.
2. **Когда возникает конфликт?** Когда в обеих сливаемых ветках по-разному изменены одни и те
   же строки одного файла. Git не знает смысла кода и не может решить, какая версия правильная
   или как их объединить. Поэтому он отмечает место конфликта и оставляет решение человеку.
3. **`git push` и `git pull`.** `push` отправляет локальные коммиты в удалённый репозиторий.
   `pull` забирает чужие коммиты с сервера и сливает их в текущую ветку (это `fetch` + `merge`).
4. **Зачем Pull Request?** PR даёт команде увидеть изменения до слияния: обсудить их,
   оставить замечания к конкретным строкам и запустить автоматические проверки CI. Он
   сохраняет историю решения. Локальный `git merge` делает слияние сразу, без проверки
   и без следа обсуждения.
5. **Процесс внесения новой функции:** `git pull` в `main` → `git checkout -b feature/x` →
   изменения и коммиты → `git push -u origin feature/x` → Pull Request в `main` → проверка
   коллегами (и CI) → исправление замечаний → Merge → удаление ветки, `git pull` у всех
   участников.
