from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, Depends
from app.schemas.contact import ContactCategory, ContactCreate, ContactUpdate, ContactResponse

router = APIRouter(prefix="/contacts", tags=["contacts"])

contacts_db: list[dict] = []
next_id: int = 1

# POST /contacts
@router.post(
        "/",
        response_model=ContactResponse
)
def create_contact(contact: ContactCreate):
    global next_id
    contact_data = contact.dict()
    contact_data["id"] = next_id
    contact_data["created_at"] = datetime.now(timezone.utc).isoformat()
    contacts_db.append(contact_data)
    next_id += 1
    return contact_data

# GET /contacts — List all contacts, with optional category filter
@router.get(
        "/", 
        response_model=list[ContactResponse]
)
def list_contacts(category: ContactCategory | None = None):
    if category is None:
        return contacts_db

    return [
        contact
        for contact in contacts_db
        if contact["category"] == category
    ]

# GET /contacts/{contact_id} — Retrieve a single contact by ID
@router.get(
        "/{contact_id}", 
        response_model=ContactResponse
)
def get_contact(contact_id: int):
    for contact in contacts_db:
        if contact["id"] == contact_id:
            return contact
    raise HTTPException(status_code=404, detail="Contact not found")

# PATCH /contacts/{contact_id} — Update a contact by ID
@router.patch(
        "/{contact_id}", 
        response_model=ContactResponse
)
def update_contact(contact_id: int, contact: ContactUpdate):
    for db_contact in contacts_db:
        if db_contact["id"] == contact_id:
            update_data = contact.dict(exclude_unset=True)
            db_contact.update(update_data)
            return db_contact
    raise HTTPException(status_code=404, detail="Contact not found")