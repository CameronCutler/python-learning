# exercises/auth-system/app/models/user.py
# L8 — User ORM model

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


# Define the User model
# Fields: id (int, PK), username (str unique), email (str unique), hashed_password (str)
class User(Base):
    """SQLAlchemy model for the users table."""
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(100), nullable=False)