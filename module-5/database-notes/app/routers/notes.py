# exercises/database-notes/app/routers/notes.py
# L5 — Notes endpoints with database

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional

# Import your schemas, model, and get_db
from app.schemas.note import NoteCreate, NoteResponse
from app.models.note import Note
from app.database import get_db

router = APIRouter(tags=["notes"])



# - Accept a NoteCreate body and a db Session via Depends(get_db)
# - Create a Note ORM object, add to db, commit, refresh
# - Return the saved note with status 201
@router.post("/", response_model=NoteResponse, status_code=status.HTTP_201_CREATED)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    """
    Creates a new note in the database."""
    db_note = Note(**note.model_dump())
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note
    


# GET / — list notes with optional category and is_pinned filters
@router.get("/", response_model=list[NoteResponse])
def list_notes(
    category: Optional[str] = None,
    is_pinned: Optional[bool] = None,
    db: Session = Depends(get_db),
):
    """
    Returns notes, optionally filtered by category and/or pinned status.
    """
    query = db.query(Note).all()
    if category is not None:
        query = [note for note in query if note.category == category]
    if is_pinned is not None:
        query = [note for note in query if note.is_pinned == is_pinned]
    return query


# GET /{note_id} — get a single note or 404
@router.get("/{note_id}", response_model=NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db)):
    """
    Returns a single note by ID.

    Raises HTTP 404 if the note is not found.
    """
    note =  db.query(Note).filter(Note.id == note_id).first()
    if note is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")
    return note


# OPTIONAL STRETCH (ungraded): Implement DELETE /{note_id} — delete a note or 404
# Deleting is taught in the Full CRUD lesson; you may leave this as a stub.
@router.delete("/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    """
    Deletes a note by ID.

    Optional: find the note, raise 404 if missing, db.delete(note), db.commit().
    Return a success message dict.
    """
    note = db.query(Note).filter(Note.id == note_id).first()
    if note is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")
    db.delete(note)
    db.commit()
    return {"message": "Note deleted successfully"} 