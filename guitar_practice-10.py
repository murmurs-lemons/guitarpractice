# === Stage 10: Сортировка записей ===
# Project: GuitarPractice
from datetime import datetime


def parse_datetime(value):
    """Преобразует строку в объект datetime, используя несколько форматов."""
    formats = (
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d",
        "%d.%m.%Y %H:%M:%S",
        "%d.%m.%Y",
    )
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt)
        except (ValueError, TypeError):
            continue
    return datetime.min


def sort_exercises(records, key="name", reverse=False):
    """Сортирует список записей упражнений по названию и дате создания.

    Сортировка по возрастанию или убыванию, в зависимости от флага reverse.
    """
    def sort_key(record):
        name = str(record.get("name") or "")
        created = record.get("created_at")
        if isinstance(created, datetime):
            created_key = created
        else:
            created_key = parse_datetime(created)
        return (name.lower(), created_key)

    return sorted(records, key=sort_key, reverse=reverse)


def sort_repertoire(records, key="name", reverse=False):
    """Сортирует список записей репертуара по названию и дате создания."""
    return sort_exercises(records, key=key, reverse=reverse)


if __name__ == "__main__":
    demo = [
        {"id": 1, "name": "Хроматика", "created_at": "2023-11-05 10:00:00"},
        {"id": 2, "name": "Метроном", "created_at": "2023-10-01 08:30:00"},
        {"id": 3, "name": "Арпеджио", "created_at": "2023-12-20 14:15:00"},
        {"id": 4, "name": "Метроном", "created_at": "2023-09-15 07:00:00"},
    ]

    print("По возрастанию:")
    for item in sort_exercises(demo, reverse=False):
        print(item)

    print("По убыванию:")
    for item in sort_exercises(demo, reverse=True):
        print(item)
