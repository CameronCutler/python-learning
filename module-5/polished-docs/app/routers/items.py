# exercises/polished-docs/app/routers/items.py
# L12 — Documented item endpoints

from fastapi import APIRouter, HTTPException
from app.schemas.item import ItemCreate, ItemResponse

router = APIRouter()

items: list[dict] = []
_next_id = 1


#  Implement GET / with:
# - A detailed docstring (shown in Swagger as the endpoint description)
# - response_model=list[ItemResponse]
# - tags already applied from main.py include_router
#
# Key concept: FastAPI uses the function docstring as the endpoint description
# in the Swagger UI. Markdown is supported — use ** for bold, ` for code, etc.
@router.get("/")
def list_items():
    """
    Retrieve all items.

    Returns every item currently stored in the application as a list.
    The response includes no filtering or pagination; all stored items are
    returned in their current insertion order.
    """
    return items


# Implement POST / with:
# - Detailed docstring
# - response_model=ItemResponse
# - status_code=201
# - responses={} documenting additional status codes (422, 409)
# - Reject a duplicate name with HTTPException(409), as taught in Lesson 6.
#
# Key concept: The responses={} parameter on an endpoint adds non-default
# response codes to the OpenAPI schema. Clients and API consumers see these
# in the Swagger "Responses" section, even though FastAPI doesn't validate them.
@router.post(
    "/",
    response_model=ItemResponse,
    status_code=201,
    responses={
        422: {"description": "Validation Error"},
        409: {"description": "Item with this name already exists"}
    }
)
def create_item(item: ItemCreate):
    """
    Create a new item.

    The request body must contain a name, optional description, positive price,
    and category. The name must be unique among the stored items.

    **Responses**
    - `201 Created`: The item was successfully created and returned.
    - `409 Conflict`: An item with the same name already exists.
    - `422 Unprocessable Entity`: The request body does not satisfy the schema.
    """
    global _next_id
    for existing_item in items:
        if existing_item["name"] == item.name:
            raise HTTPException(status_code=409, detail="Item with this name already exists")

    new_item = item.model_dump()
    new_item["id"] = _next_id
    _next_id += 1
    items.append(new_item)
    return new_item


# Implement GET /{item_id} with a good docstring and responses parameter
@router.get(
    "/{item_id}",
    response_model=ItemResponse,
    responses={404: {"description": "Item not found"}}
)
def get_item(item_id: int):
    """
    Retrieve a single item by its ID.

    **Responses**
    - `200 OK`: The item was found and returned.
    - `404 Not Found`: No item with the specified ID exists.
    """
    for item in items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")