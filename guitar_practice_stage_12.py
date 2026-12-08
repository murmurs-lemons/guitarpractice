# === Stage 12: Поиск по нескольким словам ===
# Project: GuitarPractice
def parse_search_terms(text):
    terms = [t.strip().lower() for t in text.replace('"', ' ').split()]
    must = []
    exclude = []
    for t in terms:
        if t.startswith('-'):
            exclude.append(t[1:].lower())
        else:
            must.append(t)
    return must, exclude


def matches(term, exercise_name):
    return term in exercise_name.lower()


def search_exercises(exercises, query):
    if not query or not query.strip():
        return exercises
    must, exclude = parse_search_terms(query)
    if not must and not exclude:
        return exercises
    result = []
    for ex in exercises:
        name = ex.get('name', '')
        if any(not matches(t, name) for t in must):
            continue
        if any(matches(t, name) for t in exclude):
            continue
        result.append(ex)
    return result


def search_exercises_by_fields(exercises, query, fields):
    if not query or not query.strip():
        return exercises
    must, exclude = parse_search_terms(query)
    if not must and not exclude:
        return exercises
    result = []
    for ex in exercises:
        name = ex.get('name', '')
        score = ' '.join(str(ex.get(f, '')) for f in fields if f in ex)
        combined = f"{name} {score}".lower()
        if any(not matches(t, combined) for t in must):
            continue
        if any(matches(t, combined) for t in exclude):
            continue
        result.append(ex)
    return result


if __name__ == '__main__':
    sample = [
        {'name': 'Пентатоника мажор', 'tempo': 80, 'level': 'beginner'},
        {'name': 'Хрома́тика', 'tempo': 90, 'level': 'intermediate'},
        {'name': 'Метроном', 'tempo': 100, 'level': 'beginner'},
    ]
    print(search_exercises(sample, 'пентатоника'))
    print(search_exercises(sample, 'мажор -хрома́тика'))
    print(search_exercises(sample, 'tempo level'))
    print(search_exercises(sample, 'tempo -tempo'))
    print(search_exercises(sample, ''))
    print(search_exercises(sample, 'tempo tempo'))
    print(search_exercises_by_fields(sample, 'tempo level', ['tempo', 'level']))
    print(search_exercises_by_fields(sample, 'tempo level -tempo', ['tempo', 'level']))
    print(search_exercises_by_fields(sample, 'intermediate level', ['tempo', 'level']))
    print(search_exercises_by_fields(sample, 'tempo tempo', ['tempo', 'level']))
    print(search_exercises_by_fields(sample, '', ['tempo', 'level']))
    print(search_exercises_by_fields(sample, 'tempo tempo', ['tempo', 'level']))
