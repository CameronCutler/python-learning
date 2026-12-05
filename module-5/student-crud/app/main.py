from fastapi import FastAPI

from app.database import Base, engine
from app.models import student
from app.routers import students

app = FastAPI(title="Student CRUD API")


@app.on_event("startup")
def create_database_tables():
    Base.metadata.create_all(bind=engine)


app.include_router(students.router, prefix="/students", tags=["students"])
