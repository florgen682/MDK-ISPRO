"""Детерминированная модель. Запуск python alarm.py"""
from datetime import datetime, timedelta


def simulate(route, start="07:00:00", retry="07:01:30"):
    state, sound, scheduled = "Звонит", True, []
    requests, trace = [], []
    for event in route.split():
        if event == "запрет" or (event == "повтор" and state != "Ошибка"):
            trace.append("нет команды")
            continue
        if event in ("отложить", "повтор"):
            assert state == ("Звонит" if event == "отложить" else "Ошибка")
            sound = False
            now = start if not requests else retry
            t = datetime.fromisoformat("2026-12-23T" + now)
            due = (t + timedelta(minutes=5)).strftime("%d.%m %H:%M:%S")
            requests.append(due)
            trace.append("запрос " + due)
        elif event == "да":
            scheduled.append(requests[-1])
            state = "Ожидает"
        elif event == "нет":
            state = "Ошибка"
        elif event == "пауза":
            assert not scheduled and state != "Ожидает" and not sound
            trace.append("успех не показан")
        elif event == "отмена":
            assert state == "Ошибка"
            state = "Отключён"
        else:
            raise ValueError(event)
        trace.append(state if event in ("да", "нет", "отмена") else "тишина")
    return state, sound, requests, scheduled, trace


if __name__ == "__main__":
    a, b = "23.12 07:05:00", "23.12 07:06:30"
    c, d = "24.12 00:03:00", "24.12 00:04:30"
    cases = [
        ("отложить да", "Ожидает", [a], [a]),
        ("запрет", "Звонит", [], []),
        ("отложить нет отмена", "Отключён", [a], []),
        ("отложить нет повтор да", "Ожидает", [a, b], [b]),
        ("отложить нет повтор нет отмена", "Отключён", [a, b], []),
        ("отложить пауза да", "Ожидает", [a], [a]),
        ("отложить да", "Ожидает", [c], [c]),
        ("отложить нет повтор да", "Ожидает", [c, d], [d]),
        ("повтор", "Звонит", [], []),
    ]
    for i, (route, state, requests, schedule) in enumerate(cases, 1):
        times = ("23:58:00", "23:59:30") if i in (7, 8) else ()
        result = simulate(route, *times)
        assert result[:4] == (state, state == "Звонит", requests, schedule)
        assert result[4].count("Ошибка") == route.split().count("нет")
        print(f"TC{i:02} PASS  {route}  |  " + " → ".join(result[4]))
        print(f"    {result[0]}, звук {result[1]}, расписание {result[3]}")
