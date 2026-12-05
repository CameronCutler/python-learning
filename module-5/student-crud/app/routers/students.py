from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentUpdate, StudentPatch, StudentResponse

router = APIRouter()


def get_resource_or_404(db: Session, model, resource_id: int, name: str = "Resource"):
    """Fetch a resource by ID or raise a 404 error."""
    resource = db.query(model).filter(model.id == resource_id).first()
    if not resource:
        raise HTTPException(status_code=404, detail=f"{name} not found")
    return resource


@router.get("/", response_model=List[StudentResponse])
async def get_students():
    return []


@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    existing_student = db.query(Student).filter(Student.email == student.email).first()
    if existing_student:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    new_student = Student(**student.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


@router.put("/{student_id}", response_model=StudentResponse)
async def update_student(student_id: int, student: StudentUpdate, db: Session = Depends(get_db)):
    db_student = get_resource_or_404(db, Student, student_id)
    for key, value in student.model_dump().items():
        setattr(db_student, key, value)
    db.commit()
    db.refresh(db_student)
    return db_student


@router.patch("/{student_id}", response_model=StudentResponse)
async def patch_student(student_id: int, student: StudentPatch, db: Session = Depends(get_db)):
    db_student = get_resource_or_404(db, Student, student_id)
    for key, value in student.model_dump().items():
        setattr(db_student, key, value)
    db.commit()
    db.refresh(db_student)
    return db_student


@router.delete("/{student_id}")
async def delete_student(student_id: int, db: Session = Depends(get_db)):
    db_student = get_resource_or_404(db, Student, student_id)
    db.delete(db_student)
    db.commit()
    return {"message": "Student deleted"}