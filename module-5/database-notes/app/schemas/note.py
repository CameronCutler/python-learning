# exercises/database-notes/app/schemas/note.py
# L5 — Pydantic schemas for Note

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


# Fields: title (str, 1-200 chars), content (str, required), category (optional str, max 50), is_pinned (bool, default False)
class NoteCreate(BaseModel):
    """Schema for creating a new note."""
    title: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)
    category: Optional[str] = Field(None, max_length=50)
    is_pinned: bool = Field(False)


# Write out all the NoteCreate fields again (like TaskResponse in the guided example), plus id (int) and created_at (datetime)
# Add model_config = ConfigDict(from_attributes=True) so FastAPI can
# build this from a SQLAlchemy ORM object
class NoteResponse(BaseModel):
    """Schema for returning note data in API responses."""
    id: int
    title: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)
    category: Optional[str] = Field(None, max_length=50)
    is_pinned: bool = Field(False)
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)