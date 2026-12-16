"""FastAPI backend for the Module 6 AI Dashboard demo."""

from datetime import datetime, timedelta, timezone
import os

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from pydantic import BaseModel

SECRET_KEY = os.getenv("DASHBOARD_JWT_SECRET", "development-only-change-this-secret")
ALGORITHM = "HS256"
ACCESS_TOKEN_MINUTES = 60

app = FastAPI(title="AI Dashboard API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

DEMO_USERNAME = "demo"
DEMO_PASSWORD = "demo"
_tasks: list[dict] = [
    {
        "id": 1,
        "title": "Complete the AI Dashboard project",
        "completed": False,
        "created_at": "2026-03-10",
    },
    {
        "id": 2,
        "title": "Review FastAPI authentication notes",
        "completed": True,
        "created_at": "2026-03-09",
    },
]
_next_task_id = 3


class TaskCreate(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    completed: bool


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


def create_access_token(username: str) -> str:
    """Create a signed JWT access token for a username, including an expiry claim."""
    expires = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_MINUTES)
    payload = {"sub": username, "exp": expires}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(token: str = Depends(oauth2_scheme)) -> str:
    """Validate the bearer token and return the authenticated username."""
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if not isinstance(username, str) or not username:
            raise credentials_error
        return username
    except JWTError:
        raise credentials_error


@app.get("/health")
def health() -> dict:
    """Return a basic status response confirming that the API is running."""
    return {"status": "ok"}


@app.post("/auth/token", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends()) -> TokenResponse:
    """Validate form credentials and return a signed JWT access token."""
    if form_data.username != DEMO_USERNAME or form_data.password != DEMO_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return TokenResponse(access_token=create_access_token(form_data.username))


@app.get("/tasks")
def get_tasks(username: str = Depends(get_current_user)) -> list[dict]:
    """Return all demo tasks for the authenticated user."""
    return _tasks


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(
    task_data: TaskCreate,
    username: str = Depends(get_current_user),
) -> dict:
    """Create and return a new task with a generated ID and current date."""
    global _next_task_id

    title = task_data.title.strip()
    if not title:
        raise HTTPException(status_code=422, detail="Task title cannot be empty")

    task = {
        "id": _next_task_id,
        "title": title,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d"),
    }
    _next_task_id += 1
    _tasks.append(task)
    return task


@app.patch("/tasks/{task_id}")
def update_task(
    task_id: int,
    update: TaskUpdate,
    username: str = Depends(get_current_user),
) -> dict:
    """Update an existing task's completion status and return the updated task."""
    for task in _tasks:
        if task["id"] == task_id:
            task["completed"] = update.completed
            return task

    raise HTTPException(status_code=404, detail="Task not found")
