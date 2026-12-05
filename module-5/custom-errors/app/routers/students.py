# exercises/custom-errors/app/routers/students.py
# L7 — Student endpoints using custom exceptions

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.schemas.student import StudentCreate, StudentResponse
from app.models.student import Student
from app.database import get_db
from app.exceptions import NotFoundError, DuplicateError

router = APIRouter()


# Implement POST / — create a student
# Instead of raising HTTPException, raise DuplicateError when the email exists
@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    """
    Creates a student. Raises DuplicateError (not HTTPException) if email taken.
    """
    existing_student = db.execute(select(Student).where(Student.email == student.email)).scalar_one_or_none()
    if existing_student:
        raise DuplicateError("Student", student.email)

    new_student = Student(**student.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


#  Implement GET /{student_id} — raise NotFoundError instead of HTTPException
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    """
    Gets a student. Raises NotFoundError if not found.
    """
    student = db.execute(select(Student).where(Student.id == student_id)).scalar_one_or_none()
    if not student:
        raise NotFoundError("Student", str(student_id))
    return student


# TODO: Implement DELETE /{student_id}
@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    """Deletes a student. Raises NotFoundError if not found."""
    student = db.execute(select(Student).where(Student.id == student_id)).scalar_one_or_none()
    if not student:
        raise NotFoundError("Student", str(student_id))
    db.delete(student)
    db.commit()
    return {"message": f"Student {student_id} deleted successfully"}