from enum import Enum

from pydantic import BaseModel, Field, field_validator


class ContactCategory(str, Enum):
    PERSONAL = "personal"
    WORK = "work"
    FAMILY = "family"


class ContactBase(BaseModel):
    first_name: str = Field(min_length=1, max_length=50)
    last_name: str = Field(min_length=1, max_length=50)
    email: str
    phone: str | None = Field(default=None, min_length=10, max_length=15)
    category: ContactCategory

    @field_validator("email")
    @classmethod
    def validate_email(cls, email: str | None) -> str | None:
        if email is not None and "@" not in email:
            raise ValueError("Email must contain '@'")
        return email


class ContactCreate(ContactBase):
    pass


class ContactUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=1, max_length=50)
    last_name: str | None = Field(default=None, min_length=1, max_length=50)
    email: str | None = None
    phone: str | None = Field(default=None, min_length=10, max_length=15)
    category: ContactCategory | None = None

class ContactResponse(ContactBase):
    id: int
    created_at: str