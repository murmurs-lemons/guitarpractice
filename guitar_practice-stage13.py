# === Stage 13: Группировка ===
# Project: GuitarPractice
def group_by_tempo(exercises):
    """Группирует упражнения по темпу и считает их количество в каждой группе."""
    groups = {}
    for exercise in exercises:
        tempo = exercise.get("tempo")
        groups.setdefault(tempo, []).append(exercise)
    for tempo, group in groups.items():
        group["count"] = len(group)
    return groups


def count_by_tempo(exercises):
    """Считает количество упражнений в каждой группе по темпу."""
    result = {}
    for exercise in exercises:
        tempo = exercise.get("tempo")
        result[tempo] = result.get(tempo, 0) + 1
    return result


def summarize_tempo_groups(exercises):
    """Формирует сводку групп с названием темпа и количеством упражнений."""
    summary = {}
    for exercise in exercises:
        tempo = exercise.get("tempo")
        label = f"Темп {tempo} BPM"
        summary[label] = summary.get(label, 0) + 1
    return summary


if __name__ == "__main__":
    sample_exercises = [
        {"name": "Метроном 60", "tempo": 60, "duration": 30, "level": "начальный"},
        {"name": "Хроматика 80", "tempo": 80, "duration": 20, "level": "средний"},
        {"name": "Пентатоника 80", "tempo": 80, "duration": 25, "level": "средний"},
        {"name": "Арпеджио 100", "tempo": 100, "duration": 15, "level": "продвинутый"},
        {"name": "Метроном 60", "tempo": 60, "duration": 20, "level": "начальный"},
    ]

    grouped = group_by_tempo(sample_exercises)
    for tempo, group in sorted(grouped.items()):
        print(f"Темп {tempo} BPM: {group['count']} упражнений")

    counts = count_by_tempo(sample_exercises)
    for tempo, count in sorted(counts.items()):
        print(f"Темп {tempo} BPM: {count} упражнений")

    summary = summarize_tempo_groups(sample_exercises)
    for label, count in sorted(summary.items()):
        print(f"{label}: {count} упражнений")
