# project/starter/app/main.py
# Module 5 Project — AI-Ready Task Manager API
#
# Run with: uvicorn app.main:app --reload  (from project/starter/ folder)
# Docs at:  http://127.0.0.1:8000/docs

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import Any, cast

# Import Base, engine from database
from app.database import Base, engine
# Import routers
from app.routers.auth import router as auth_router
from app.routers.tasks import router as tasks_router
from app.exceptions import (
    DuplicateError,
    NotFoundError,
    duplicate_handler,
    not_found_handler,
)

app = FastAPI(
    title="AI-Ready Task Manager",
    description="A secure task management API with JWT authentication and AI-ready suggestions.",
    version="1.0.0",
    openapi_tags=[
        {"name": "auth", "description": "User registration, login, and profile operations."},
        {"name": "tasks", "description": "Protected task CRUD and AI-ready suggestion operations."},
        {"name": "health", "description": "API health information."},
    ],
)

# Configure CORS (specific origins, not *)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],  # TODO: update for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create DB tables
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(tasks_router, prefix="/tasks", tags=["tasks"])

# Exception handlers
app.add_exception_handler(NotFoundError, cast(Any, not_found_handler))
app.add_exception_handler(DuplicateError, cast(Any, duplicate_handler))


@app.get("/", tags=["health"])
def health_check():
    """Health check endpoint."""
    return {"status": "ok", "message": "Task Manager API is running"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)