# exercises/database-notes/app/database.py
# L5 — Database setup
#
# Your task: Configure SQLAlchemy and implement the get_db dependency.

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase
from typing import Generator

# Database URL — SQLite stored in a local file
DATABASE_URL = "sqlite:///./notes.db"

# Create the engine
# For SQLite only, add connect_args={"check_same_thread": False}
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Create a SessionLocal factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# SQLAlchemy 2.0 style: inherit from DeclarativeBase instead of calling
# declarative_base(). This is already correct — no changes needed here.
class Base(DeclarativeBase):
    pass


# This is a generator function that yields a session and ensures it is
# closed when the request is done (even if an error occurs).
#
# Key concept — get_db pattern:
#   1. Open a session (db = SessionLocal())
#   2. yield it to the endpoint function
#   3. close it in the finally block
#   This guarantees every request gets a fresh session and no connections leak.
def get_db() -> Generator[Session, None, None]:
    """
    FastAPI dependency that provides a database session per request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()