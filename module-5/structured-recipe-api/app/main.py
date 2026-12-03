from fastapi import FastAPI
from app.config import settings
from app.routers import recipes

app = FastAPI(
    title=settings.app_name,
    description=settings.app_description,
    version=settings.app_version
)

app.include_router(recipes.router)

@app.get("/")
def root():
    return {"app_name": settings.app_name, "docs_url": "/docs", "message": "Welcome to the API"}  