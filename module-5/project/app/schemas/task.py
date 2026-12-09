# project/starter/app/schemas/task.py
# Module 5 Project — Task schemas
#
# TODO: Define TaskCreate, TaskPatch, TaskResponse

from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Optional


class TaskCreate(BaseModel):
    """Input for creating a task."""

    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    completed: bool = Field(False)


class TaskPatch(BaseModel):
    """Input for partial task update."""
    title: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    completed: Optional[bool] = Field(None)

    @field_validator("title")
    def validate_title(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            raise ValueError("Title cannot be null")
        return v

    @field_validator("completed")
    def validate_completed(cls, v: Optional[bool]) -> Optional[bool]:
        if v is None:
            raise ValueError("Completed cannot be null")
        return v


class TaskResponse(TaskCreate):
    """Returned to clients."""
    id: int
    owner_id: int

    model_config = ConfigDict(from_attributes=True)