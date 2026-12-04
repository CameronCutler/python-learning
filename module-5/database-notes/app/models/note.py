# exercises/database-notes/app/models/note.py
# L5 — SQLAlchemy 2.0 Note model
#
# Your task: Define the Note ORM model using SQLAlchemy 2.0 syntax.

from datetime import datetime
from typing import Optional
from sqlalchemy import String, Boolean, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.database import Base



# Use SQLAlchemy 2.0 Mapped/mapped_column style (NOT Column())
#
# Fields:
#   id         — integer, primary key
#   title      — string (max 200 chars), not nullable
#   content    — string (no length limit), not nullable
#   category   — string (max 50 chars), nullable
#   is_pinned  — bool, default False
#   created_at — datetime, auto-generated when the row is created
#
# Key concept: The ORM model describes the database TABLE and column types.
# The Pydantic schema (in schemas/note.py) describes the API request/response.
class Note(Base):
    """SQLAlchemy model for the notes table."""
    __tablename__ = "notes"


    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    content: Mapped[str] = mapped_column(String, nullable=False)
    category: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    is_pinned: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    