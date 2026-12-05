from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.encoders import jsonable_encoder
from app.exceptions import NotFoundError, DuplicateError, AppValidationError
from app.routers import students
from app.database import Base, engine
from app.models import student  # Registers the Student model with Base.metadata

app = FastAPI(title="Custom Errors App")

@app.on_event("startup")
def create_database_tables():
    Base.metadata.create_all(bind=engine)

app.include_router(students.router, prefix="/students", tags=["students"])

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"detail": jsonable_encoder(exc.errors())}
    )

@app.exception_handler(NotFoundError)
async def not_found_exception_handler(request, exc: NotFoundError):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": "Not Found",
            "message": exc.detail,
            "status_code": exc.status_code,
        }
    )

@app.exception_handler(DuplicateError)
async def duplicate_exception_handler(request, exc: DuplicateError):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": "Duplicate",
            "message": exc.detail,
            "status_code": exc.status_code,
        }
    )

@app.exception_handler(AppValidationError)
async def app_validation_exception_handler(request, exc: AppValidationError):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": "Validation Error",
            "message": exc.detail,
            "status_code": exc.status_code,
        }
    )