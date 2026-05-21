import uuid
from typing import List, Dict, Optional
from schemas.book import BookInput, AvailStatus
from repository import book_repository


async def fetch_books(
    status: Optional[AvailStatus] = None,
    author: Optional[str] = None,
    sort_by: Optional[str] = None,
) -> List[Dict]:
    books = await book_repository.all_books()

    if status is not None:
        books = [b for b in books if b["status"] == status.value]

    if author is not None:
        books = [b for b in books if author.lower() in b["author"].lower()]

    if sort_by == "title":
        books = sorted(books, key=lambda b: b["title"].lower())
    elif sort_by == "year":
        books = sorted(books, key=lambda b: b["year"])

    return books


async def fetch_book(book_id: str) -> Optional[Dict]:
    return await book_repository.by_id(book_id)


async def put_book(book_data: BookInput) -> Dict:
    book_dict = {
        "id": str(uuid.uuid4()),
        **book_data.model_dump(),
    }
    return await book_repository.persist(book_dict)


async def erase_book(book_id: str) -> bool:
    return await book_repository.discard(book_id)
