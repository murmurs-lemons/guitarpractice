# === Stage 14: Постраничный вывод ===
# Project: GuitarPractice
from typing import List, Optional


class PageError(ValueError):
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


def validate_page(page: int, total_pages: int) -> int:
    if total_pages <= 0:
        return 1
    if page < 1:
        raise PageError(f"Номер страницы должен быть >= 1, а не {page}")
    if page > total_pages:
        raise PageError(
            f"Номер страницы {page} превышает доступное количество "
            f"страниц {total_pages}"
        )
    return page


def validate_page_size(page_size: int, min_size: int = 1, max_size: int = 100) -> int:
    if page_size < min_size:
        raise PageError(
            f"Размер страницы должен быть >= {min_size}, а не {page_size}"
        )
    if page_size > max_size:
        raise PageError(
            f"Размер страницы должен быть <= {max_size}, а не {page_size}"
        )
    return page_size


def compute_total_pages(count: int, page_size: int) -> int:
    if page_size <= 0:
        raise PageError(f"Размер страницы не может быть <= 0")
    if count <= 0:
        return 0
    return (count + page_size - 1) // page_size


def page_range(page: int, page_size: int, count: int) -> List[int]:
    start = (page - 1) * page_size
    end = min(start + page_size, count)
    return list(range(start, end))
