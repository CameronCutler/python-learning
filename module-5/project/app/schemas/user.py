# project/starter/app/schemas/user.py
# Module 5 Project — User schemas
#
# TODO: Define UserCreate, UserResponse, TokenResponse

from pydantic import BaseModel, ConfigDict, Field, field_validator


class UserCreate(BaseModel):
    """Registration input."""
    pass  # TODO: username, email, password; validate password <= 72 UTF-8 bytes (L8)


class UserResponse(BaseModel):
    """Returned to clients — no password fields."""
    pass  # TODO: id, username, email + model_config


class TokenResponse(BaseModel):
    """JWT token response."""
    pass  # TODO: access_token, token_type