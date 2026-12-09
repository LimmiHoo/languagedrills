# === Stage 13: Постраничный вывод ===
# Project: LanguageDrills
from typing import List, Tuple


def paginate(items: List, page: int, page_size: int) -> Tuple[List, int, int]:
    if page_size <= 0:
        page_size = 1
    if page < 1:
        page = 1
    total_pages = (len(items) + page_size - 1) // page_size
    if total_pages == 0:
        total_pages = 1
    if page > total_pages:
        page = total_pages
    start = (page - 1) * page_size
    end = min(start + page_size, len(items))
    return items[start:end], page, total_pages
