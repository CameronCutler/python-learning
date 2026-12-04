from fastapi import FastAPI # type: ignore
from app.routers import books
from app.database import engine, Base

app = FastAPI(
    title="SQLAlchemy Book API",
    description="An API for managing books using SQLAlchemy",
    version="1.0.0"
)

Base.metadata.create_all(
    bind=engine
)


app.include_router(books.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the SQLAlchemy Book API"}