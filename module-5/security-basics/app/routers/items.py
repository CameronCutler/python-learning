from fastapi import APIRouter, Request
from pydantic import BaseModel, Field, field_validator
import re

from app.main import limiter


HTML_TAG_PATTERN = re.compile(r"<[^>]*>")


def sanitize_text(value: str) -> str:
    return HTML_TAG_PATTERN.sub("", value).strip()


router = APIRouter()
items: list[dict] = []


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str = Field("", max_length=500)

    @field_validator("name")
    def sanitize_name(cls, value: str) -> str:
        sanitized = sanitize_text(value)
        if not sanitized:
            raise ValueError("Name must not be empty")
        return sanitized

    @field_validator("description")
    def sanitize_description(cls, value: str) -> str:
        sanitized = sanitize_text(value)
        if len(sanitized) > 500:
            raise ValueError("Description must be at most 500 characters")
        if not sanitized:
            raise ValueError("Description must not be empty")
        return sanitized


@router.get("/")
@limiter.limit("10/minute")
def list_items(request: Request):
    """Return all items created by the API."""
    # Vulnerable: the user value is inserted into SQL as executable text.
    # sql = "SELECT * FROM items WHERE name = '" + name + "'"
    # If name is "' OR '1'='1", the attacker can change the query logic.

    # Safe: SQLAlchemy or the database driver separates the SQL statement
    # from user input. The placeholder is compiled first, and `name` is then
    # bound as a value, so it cannot alter the query structure.
    # safe_statement = select(Item).where(Item.name == name)
    # db.execute(safe_statement)

    return items


@router.post("/", status_code=201)
@limiter.limit("10/minute")
def create_item(request: Request, item: ItemCreate):
    """Assign an id, append validated item data, and return the new item."""
    item_id = len(items) + 1
    new_item = {"id": item_id, "name": item.name, "description": item.description}
    items.append(new_item)
    return new_item