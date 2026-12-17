# === Stage 15: Быстрые фильтры ===
# Project: GuitarPractice
import datetime


def _parse_record(record):
    if isinstance(record, datetime.datetime):
        return record
    if isinstance(record, datetime.date):
        return datetime.datetime.fromordinal(record.toordinal())
    return None


def get_exercises_done_today(exercises):
    today = datetime.date.today()
    result = []
    for record in exercises:
        parsed = _parse_record(record)
        if parsed is not None:
            record_date = parsed.date()
            if record_date == today:
                result.append(record)
    return result


def get_exercises_done_this_week(exercises):
    today = datetime.date.today()
    start_of_week = today - datetime.timedelta(days=today.weekday())
    end_of_week = start_of_week + datetime.timedelta(days=6)
    result = []
    for record in exercises:
        parsed = _parse_record(record)
        if parsed is not None:
            record_date = parsed.date()
            if start_of_week <= record_date <= end_of_week:
                result.append(record)
    return result


def get_overdue_exercises(exercises):
    today = datetime.date.today()
    result = []
    for record in exercises:
        parsed = _parse_record(record)
        if parsed is not None:
            record_date = parsed.date()
            if record_date < today:
                result.append(record)
    return result


def get_exercises_done_in_period(exercises, start_date, end_date):
    start_date = start_date.date() if isinstance(start_date, datetime.datetime) else start_date
    end_date = end_date.date() if isinstance(end_date, datetime.datetime) else end_date
    result = []
    for record in exercises:
        parsed = _parse_record(record)
        if parsed is not None:
            record_date = parsed.date()
            if start_date <= record_date <= end_date:
                result.append(record)
    return result
