import uuid
from typing import Optional
from repository import book_repository


def fetch_books(
    status: Optional[str] = None,
    author: Optional[str] = None,
    pages_min: Optional[int] = None,
    sort_by: Optional[str] = None,
    limit: int = 10,
    offset: int = 0,
) -> tuple[list[dict], int]:
    return book_repository.all_books(
        status=status, author=author, pages_min=pages_min,
        sort_by=sort_by, limit=limit, offset=offset,
    )


def fetch_book(uid: str) -> Optional[dict]:
    return book_repository.by_id(uid)


def put_book(data: dict) -> dict:
    data["id"] = str(uuid.uuid4())
    return book_repository.persist(data)


def erase_book(uid: str) -> bool:
    return book_repository.discard(uid)
