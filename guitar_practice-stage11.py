# === Stage 11: Текстовый поиск ===
# Project: GuitarPractice
import re


def highlight_matches(text: str, pattern: str, *, case_insensitive: bool = True) -> str:
    """Подсвечивает в строке все совпадения с pattern.

    Совпадения оформляются в HTML-тегах <mark>,
    регистр учитывается только при необходимости.
    """
    if not pattern:
        return text

    flags = re.IGNORECASE if case_insensitive else 0
    escaped = re.escape(pattern)
    compiled = re.compile(escaped, flags)

    def _replace(match: "re.Match[str]") -> str:
        return f"<mark>{match.group(0)}</mark>"

    return compiled.sub(_replace, text)


def search_exercises(exercises: list[dict], query: str, *,
                     fields: list[str] | None = None) -> list[dict]:
    """Ищет упражнения по текстовым полям без учёта регистра.

    По умолчанию ищется по полям 'название' и 'уровень'.
    Возвращает список упражнений, содержащих запрос,
    с подсветкой совпадений в строке вывода.
    """
    if not query:
        return []

    fields = fields or ["название", "уровень"]
    lowered = query.lower()
    compiled = re.compile(re.escape(lowered), re.IGNORECASE)

    def _render(exercise: dict) -> str:
        parts = []
        for key in ("название", "уровень", "темп", "длительность"):
            value = exercise.get(key)
            if value is not None and value != "":
                parts.append(f"{key}: {highlight_matches(str(value), query)}")
        return " | ".join(parts)

    results = []
    for exercise in exercises:
        if not any(
            compiled.search(str(exercise.get(field, "")))
            for field in fields
        ):
            continue
        results.append({"render": _render(exercise), "data": exercise})

    return results
