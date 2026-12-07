# exercises/auth-system/app/schemas/user.py
# L8 — User schemas

from pydantic import BaseModel, ConfigDict, Field, field_validator


# Define UserCreate — registration input
# Fields: username, email, password (plain text — will be hashed)
# Use a field_validator to reject passwords exceeding 72 UTF-8 bytes (bcrypt limit).
class UserCreate(BaseModel):
    """Schema for user registration."""
    username: str
    email: str
    password: str

    @field_validator("password")
    def validate_password(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Password exceeds 72 UTF-8 bytes")
        return value


# Define UserResponse — what's returned (NEVER include password!)
# Fields: id, username, email
class UserResponse(BaseModel):
    """Schema for returning user data (no password fields)."""
    id: int
    username: str
    email: str

    model_config = ConfigDict(from_attributes=True)


# Define TokenResponse — returned after successful login
# Fields: access_token (str), token_type (str, default "bearer")
class TokenResponse(BaseModel):
    """Schema for the JWT response."""
    access_token: str
    token_type: str = "bearer"

    model_config = ConfigDict(from_attributes=True)