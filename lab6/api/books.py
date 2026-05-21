from typing import Optional

from fastapi import APIRouter, HTTPException, Query, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from schemas.book import BookInput, BookData, AvailStatus, BooksPage
from services import book_service
from database import get_db
from core.dependencies import require_auth, try_auth

router = APIRouter(prefix="/books", tags=["books"])


@router.get("/", response_model=BooksPage)
async def list_books(
    status: Optional[AvailStatus] = Query(None),
    author: Optional[str] = Query(None),
    pages_min: Optional[int] = Query(None, ge=1),
    sort_by: Optional[str] = Query(None, pattern="^(title|year)$"),
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: AsyncSession = Depends(get_db),
):
    records, total = await book_service.fetch_books(
        db, status=status, author=author, pages_min=pages_min,
        sort_by=sort_by, limit=limit, offset=offset,
    )
    return BooksPage(items=records, total=total, limit=limit, offset=offset)


@router.get("/{uid}", response_model=BookData)
async def get_book(uid: str, db: AsyncSession = Depends(get_db)):
    entry = await book_service.fetch_book(db, uid)
    if entry is None:
        raise HTTPException(status_code=404, detail="Not found")
    return entry


@router.post("/", response_model=BookData, status_code=201)
async def add_book(
    payload: BookInput,
    db: AsyncSession = Depends(get_db),
    _: dict = Depends(require_auth),
):
    return await book_service.put_book(db, payload)


@router.delete("/{uid}", status_code=204)
async def delete_book(
    uid: str,
    db: AsyncSession = Depends(get_db),
    _: dict = Depends(require_auth),
):
    await book_service.erase_book(db, uid)
