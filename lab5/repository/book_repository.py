from typing import Optional
from models.book import _catalogue


def all_books(
    status: Optional[str] = None,
    author: Optional[str] = None,
    pages_min: Optional[int] = None,
    sort_by: Optional[str] = None,
    limit: int = 10,
    offset: int = 0,
) -> tuple[list[dict], int]:
    records = list(_catalogue)

    if status is not None:
        records = [r for r in records if r["status"] == status]
    if author is not None:
        records = [r for r in records if author.lower() in r["author"].lower()]
    if pages_min is not None:
        records = [r for r in records if r.get("pages") and r["pages"] >= pages_min]

    if sort_by == "title":
        records.sort(key=lambda r: r["title"].lower())
    elif sort_by == "year":
        records.sort(key=lambda r: r["year"])

    total = len(records)
    return records[offset: offset + limit], total


def by_id(uid: str) -> Optional[dict]:
    return next((r for r in _catalogue if r["id"] == uid), None)


def persist(entry: dict) -> dict:
    _catalogue.append(entry)
    return entry


def discard(uid: str) -> bool:
    for i, r in enumerate(_catalogue):
        if r["id"] == uid:
            _catalogue.pop(i)
            return True
    return False
