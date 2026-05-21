import uuid
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.book import BookInput, AvailStatus
from repository import book_repository
from models.book import Book


async def fetch_books(
    db: AsyncSession,
    status: Optional[AvailStatus] = None,
    author: Optional[str] = None,
    pages_min: Optional[int] = None,
    sort_by: Optional[str] = None,
    limit: int = 10,
    offset: int = 0,
) -> tuple[list[Book], int]:
    return await book_repository.all_books(
        db,
        status=status.value if status else None,
        author=author,
        pages_min=pages_min,
        sort_by=sort_by,
        limit=limit,
        offset=offset,
    )


async def fetch_book(db: AsyncSession, uid: str) -> Optional[Book]:
    return await book_repository.by_id(db, uid)


async def put_book(db: AsyncSession, payload: BookInput) -> Book:
    data = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "author": payload.author,
        "year": payload.year,
        "pages": payload.pages,
        "summary": payload.summary,
        "status": payload.status.value,
    }
    return await book_repository.persist(db, data)


async def erase_book(db: AsyncSession, uid: str) -> bool:
    return await book_repository.discard(db, uid)
