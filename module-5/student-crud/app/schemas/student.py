from pydantic import BaseModel, ConfigDict

class StudentCreate(BaseModel):
    name: str
    email: str
    major: str | None = None
    gpa: float | None = None


class StudentUpdate(BaseModel):
    name: str
    email: str
    major: str | None = None
    gpa: float | None = None


class StudentPatch(BaseModel):
    name: str | None = None
    email: str | None = None
    major: str | None = None
    gpa: float | None = None


class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    major: str | None = None
    gpa: float | None = None

    model_config = ConfigDict(from_attributes=True)