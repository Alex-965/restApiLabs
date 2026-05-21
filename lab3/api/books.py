from typing import Optional
from fastapi import APIRouter, HTTPException, Query, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.book import BookInput, BookData, AvailStatus, CursorResult
from services import book_service
from database import get_db

router = APIRouter(prefix="/books", tags=["books"])


@router.get("/", response_model=CursorResult, status_code=200)
async def list_books(
    status: Optional[AvailStatus] = Query(None, description="Filter by book status"),
    author: Optional[str] = Query(None, description="Filter by author (partial, case-insensitive)"),
    sort_by: Optional[str] = Query(None, pattern="^(title|year)$", description="Sort by: title or year"),
    cursor: Optional[str] = Query(None, description="Pagination cursor from previous response"),
    limit: int = Query(10, ge=1, le=100, description="Items per page"),
    db: AsyncSession = Depends(get_db),
):
    try:
        books, next_cursor = await book_service.fetch_books(
            db, status=status, author=author, sort_by=sort_by, cursor=cursor, limit=limit
        )
    except ValueError:
        raise HTTPException(status_code=422, detail="Invalid cursor format")
    return CursorResult(items=books, next_cursor=next_cursor, limit=limit)


@router.get("/{book_id}", response_model=BookData, status_code=200)
async def get_book(book_id: str, db: AsyncSession = Depends(get_db)):
    book = await book_service.fetch_book(db, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.post("/", response_model=BookData, status_code=201)
async def create_book(book: BookInput, db: AsyncSession = Depends(get_db)):
    return await book_service.put_book(db, book)


@router.delete("/{book_id}", status_code=204)
async def delete_book(book_id: str, db: AsyncSession = Depends(get_db)):
    await book_service.erase_book(db, book_id)
    # Idempotent: always 204 regardless of whether the book existed
