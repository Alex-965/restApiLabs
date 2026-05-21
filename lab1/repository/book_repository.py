from typing import List, Dict, Optional
from models.book import _catalogue


async def all_books() -> List[Dict]:
    return list(_catalogue)


async def by_id(book_id: str) -> Optional[Dict]:
    for book in _catalogue:
        if book["id"] == book_id:
            return book
    return None


async def persist(book_data: Dict) -> Dict:
    _catalogue.append(book_data)
    return book_data


async def discard(book_id: str) -> bool:
    for i, book in enumerate(_catalogue):
        if book["id"] == book_id:
            _catalogue.pop(i)
            return True
    return False
