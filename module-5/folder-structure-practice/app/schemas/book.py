from pydantic import BaseModel

class BookCreate(BaseModel):
    """Schema for creating a new book"""
    title: str
    author: str
    year: int
    in_stock: bool = True

class BookResponse(BaseModel):
    """Schema for responding with book details"""
    id: int
    title: str
    author: str
    year: int
    in_stock: bool = True