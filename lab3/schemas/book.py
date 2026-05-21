from enum import Enum
from typing import Optional, List
from pydantic import BaseModel, Field


class AvailStatus(str, Enum):
    AVAILABLE = "available"
    ISSUED = "issued"


class BookInput(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    author: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    status: AvailStatus = AvailStatus.AVAILABLE
    year: int = Field(..., ge=1000, le=2100)


class BookData(BaseModel):
    id: str
    title: str
    author: str
    description: Optional[str] = None
    status: AvailStatus
    year: int

    model_config = {"from_attributes": True}


class CursorResult(BaseModel):
    items: List[BookData]
    next_cursor: Optional[str] = None
    limit: int
