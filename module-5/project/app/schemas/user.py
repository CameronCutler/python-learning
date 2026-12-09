# project/starter/app/schemas/user.py
# Module 5 Project — User schemas
#
# TODO: Define UserCreate, UserResponse, TokenResponse

from pydantic import BaseModel, ConfigDict, Field, field_validator


class UserCreate(BaseModel):
    """Registration input."""
    username: str = Field(..., max_length=50)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=72)

    @field_validator("password")
    def validate_password(cls, v: str) -> str:
        if len(v.encode("utf-8")) > 72:
            raise ValueError("Password must be 72 UTF-8 bytes or fewer")
        return v


class UserResponse(BaseModel):
    """Returned to clients — no password fields."""
    id: int
    username: str
    email: str

    model_config = ConfigDict(from_attributes=True)


class TokenResponse(BaseModel):
    """JWT token response."""
    access_token: str
    token_type: str

    model_config = ConfigDict(from_attributes=True) 