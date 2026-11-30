# === Stage 9: Фильтрация записей ===
# Project: GuitarPractice
from datetime import date


def filter_records(records, tempo=None, date_range=None):
    """Фильтрует записи упражнений по темпу и диапазону дат.

    records: список слов-словарей, содержащих поля
        'tempo' (темп), 'date' (дата, строка в формате ГГГГ-ММ-ДД) и
        дополнительные поля (например, 'name', 'level').
    tempo: целое число или None. Если передано, остаются только записи,
        у которых темп равен этому значению.
    date_range: кортеж из двух date (начало, конец) включительно или None.
        Если передано, остаются только записи с датой в указанном диапазоне.

    Возвращает новый список отфильтрованных записей в исходном порядке.
    """
    if date_range is None:
        start, end = None, None
    else:
        start, end = date_range

    result = []
    for record in records:
        record_tempo = record.get('tempo')
        record_date = record.get('date')

        if tempo is not None and record_tempo != tempo:
            continue

        if start is not None or end is not None:
            record_date = _parse_date(record_date)
            if record_date is None:
                continue
            if start is not None and record_date < start:
                continue
            if end is not None and record_date > end:
                continue

        result.append(record)

    return result


def _parse_date(value):
    """Преобразует строку в объект date, возвращает None при ошибке."""
    if value is None:
        return None
    try:
        return date.fromisoformat(value)
    except (ValueError, TypeError):
        return None
