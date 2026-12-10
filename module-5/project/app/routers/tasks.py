# project/starter/app/routers/tasks.py
# Module 5 Project — Task endpoints (auth-scoped)
#
# TODO: Implement full task CRUD, all endpoints protected by get_current_user
# All queries must filter by current_user.id (users can only see their own tasks)
# After saving a task, queue the printed notification from Lesson 9's project example.

from fastapi import APIRouter, BackgroundTasks, Depends, status
from sqlalchemy.orm import Session

from app.schemas.task import TaskCreate, TaskPatch, TaskResponse
from app.database import get_db
from app.auth import get_current_user
from app.models.task import Task
from app.models.user import User
from app.exceptions import NotFoundError

router = APIRouter()


def print_task_created_notification(task_id: int) -> None:
    """Simulate a background notification for a newly created task."""
    print(f"Task {task_id} created")


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    task: TaskCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Create a task owned by the authenticated user."""
    db_task = Task(**task.model_dump(), owner_id=current_user.id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    # Add the notification task to the background
    background_tasks.add_task(print_task_created_notification, db_task.id)

    return db_task


@router.get("/", response_model=list[TaskResponse])
def list_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List tasks owned by the authenticated user."""
    return db.query(Task).filter(Task.owner_id == current_user.id).all()


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Return an owned task or raise a not-found domain error."""
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.owner_id == current_user.id,
    ).first()
    if task is None:
        raise NotFoundError("Task not found")
    return task


@router.patch("/{task_id}", response_model=TaskResponse)
def patch_task(
    task_id: int,
    task_data: TaskPatch,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Partially update an owned task using only explicitly supplied fields."""
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.owner_id == current_user.id,
    ).first()
    if task is None:
        raise NotFoundError("Task not found")

    for field, value in task_data.model_dump(exclude_unset=True).items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)
    return task


@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Delete an owned task and return the deleted task ID."""
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.owner_id == current_user.id,
    ).first()
    if task is None:
        raise NotFoundError("Task not found")

    db.delete(task)
    db.commit()
    return {"message": f"Task {task.id} deleted"}


@router.get("/{task_id}/suggest")
def suggest_task_action(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Return a mock suggestion for a task owned by the current user."""
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.owner_id == current_user.id,
    ).first()
    if task is None:
        raise NotFoundError("Task not found")

    return {
        "task_id": task.id,
        "task_title": task.title,
        "suggestion": "Break this task into smaller steps.",
        "source": "mock-ai",
        "note": "This is a placeholder suggestion; no AI model was used.",
    }