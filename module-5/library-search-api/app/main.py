from fastapi import FastAPI
from app.routers import books
from app.config import settings

app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version
)

app.include_router(books.router)

@app.get("/")
def root():
    return {"app_name": settings.app_name, "docs_url": "/docs", "message": "Welcome to the Library API"}  