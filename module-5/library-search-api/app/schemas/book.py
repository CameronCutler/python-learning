from enum import Enum
from pydantic import BaseModel, Field

class Genre(str, Enum):
    FICTION = "Fiction"
    NON_FICTION = "Non-Fiction"
    SCIENCE = "Science"
    HISTORY = "History"
    FANTASY = "Fantasy"
    MYSTERY = "Mystery"
    BIOGRAPHY = "Biography"
    POETRY = "Poetry"
    ART = "Art"
    TECHNOLOGY = "Technology"


class SortField(str, Enum):
    TITLE = "title"
    AUTHOR = "author"
    RATING = "rating"
    YEAR = "year"


class BookBase(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    genre: Genre
    rating: float = Field(ge=0, le=5)
    year: int = Field(ge=0, le=2026)
    available: bool = True

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: str | None = Field(min_length=1)
    author: str | None = Field(min_length=1)
    genre: Genre | None
    rating: float | None = Field(ge=0, le=5)
    year: int | None = Field(ge=0, le=2026)
    available: bool | None

class BookResponse(BookBase):
    id: int
