from fastapi import APIRouter, HTTPException, Query, Path
from typing import List
from app.schemas.book import BookCreate, BookUpdate, BookResponse, Genre, SortField

router = APIRouter(prefix="/books", tags=["books"])

library_db = [
    {"id": 1, "title": "The Hobbit", "author": "J. R. R. Tolkien", "genre": "Fantasy", "rating": 4.8, "year": 1937, "available": True},
    {"id": 2, "title": "The Left Hand of Darkness", "author": "Ursula K. Le Guin", "genre": "Science", "rating": 4.6, "year": 1969, "available": True},
    {"id": 3, "title": "The Book Thief", "author": "Markus Zusak", "genre": "Fiction", "rating": 4.7, "year": 2005, "available": False},
    {"id": 4, "title": "Sapiens", "author": "Yuval Noah Harari", "genre": "History", "rating": 4.5, "year": 2011, "available": True},
    {"id": 5, "title": "The Hound of the Baskervilles", "author": "Arthur Conan Doyle", "genre": "Mystery", "rating": 4.3, "year": 1902, "available": True},
    {"id": 6, "title": "Becoming", "author": "Michelle Obama", "genre": "Biography", "rating": 4.7, "year": 2018, "available": False},
    {"id": 7, "title": "Milk and Honey", "author": "Rupi Kaur", "genre": "Poetry", "rating": 4.1, "year": 2014, "available": True},
    {"id": 8, "title": "Ways of Seeing", "author": "John Berger", "genre": "Art", "rating": 4.4, "year": 1972, "available": True},
    {"id": 9, "title": "Clean Code", "author": "Robert C. Martin", "genre": "Technology", "rating": 4.6, "year": 2008, "available": True},
    {"id": 10, "title": "A Brief History of Time", "author": "Stephen Hawking", "genre": "Science", "rating": 4.5, "year": 1988, "available": False},
    {"id": 11, "title": "The Fellowship of the Ring", "author": "J. R. R. Tolkien", "genre": "Fantasy", "rating": 4.9, "year": 1954, "available": True},
    {"id": 12, "title": "The Return of the King", "author": "J. R. R. Tolkien", "genre": "Fantasy", "rating": 4.9, "year": 1955, "available": True}
]

authors_db = [
    {"id": 1, "name": "J. R. R. Tolkien"},
    {"id": 2, "name": "Ursula K. Le Guin"},
    {"id": 3, "name": "Markus Zusak"},
    {"id": 4, "name": "Yuval Noah Harari"},
    {"id": 5, "name": "Arthur Conan Doyle"},
    {"id": 6, "name": "Michelle Obama"},
    {"id": 7, "name": "Rupi Kaur"},
    {"id": 8, "name": "John Berger"},
    {"id": 9, "name": "Robert C. Martin"},
    {"id": 10, "name": "Stephen Hawking"},
]

next_id = 13


@router.get(
    "/{book_id}",
    response_model=BookResponse
)
def get_book(book_id: int):
    for book in library_db:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@router.get(
    "/",
    response_model=List[BookResponse]
)
def search_books(
    genre: str | None = None,
    min_rating: float = Query(default=0.0, ge=0.0, le=5.0),
    sort_by: SortField | None = None,
    limit: int = Query(default=10, ge=1, le=100),
):
    results = [
        book for book in library_db
        if book["rating"] >= min_rating
        and (
            genre is None
            or str(book["genre"]).lower() == genre.lower()
        )
    ]

    if sort_by is not None:
        results.sort(key=lambda book: book[sort_by.value])

    return results[:limit]

@router.get(
    "/authors/{author_id}/books",
    response_model=List[BookResponse]   
)
def get_books_by_author(author_id: int):
    author = next((item for item in authors_db if item["id"] == author_id), None)
    if author is None:
        raise HTTPException(status_code=404, detail="Author not found")

    return [
        book
        for book in library_db
        if book["author"] == author["name"]
    ]