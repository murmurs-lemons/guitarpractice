# === Stage 8: Генерация идентификаторов ===
# Project: GuitarPractice
PROJECT_PREFIX = "gpr"


class IdGenerator:
    def __init__(self):
        self._counter = 0
        self._used = set()

    def _next_unique(self):
        while True:
            value = f"{PROJECT_PREFIX}-{self._counter}"
            self._counter += 1
            if value not in self._used:
                self._used.add(value)
                return value

    def generate(self):
        return self._next_unique()


def new_id_generator():
    return IdGenerator()
