# exercises/polished-docs/app/schemas/item.py
# L12 — Item schema with documentation

from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


# Define ItemCreate with:
#   - name (str, 1-100 chars)
#   - description (optional str, max 500)
#   - price (float, > 0)
#   - category (str)
#
# Add model_config = ConfigDict(json_schema_extra={"example": {...}})
# so that the Swagger UI shows a pre-filled example in the request body.
#
# Key concept: json_schema_extra adds an "example" to the OpenAPI schema.
# Swagger shows this in the "Try it out" panel, making it much easier for
# API consumers to understand what a valid request looks like.
class ItemCreate(BaseModel):
    """Schema for creating an item."""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: float = Field(..., gt=0)
    category: str = Field(..., min_length=1)


class ItemResponse(ItemCreate):
    """Schema returned to clients — includes server-assigned id."""
    # Add id, model_config with from_attributes=True and a response example
    id: int = Field(..., gt=0)
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: float = Field(..., gt=0)
    category: str = Field(..., min_length=1)

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "name": "Sample Item",
                "description": "This is a sample item.",
                "price": 9.99,
                "category": "Sample Category"
            }
        })