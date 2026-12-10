from fastapi import Request
from fastapi.responses import JSONResponse


class NotFoundError(Exception):
    """Raised when a requested resource does not exist or is not owned by the user."""

    status_code = 404

    def __init__(self, message: str = "Resource not found"):
        self.message = message
        super().__init__(message)


class DuplicateError(Exception):
    """Raised when a unique resource already exists."""

    status_code = 409

    def __init__(self, message: str = "Resource already exists"):
        self.message = message
        super().__init__(message)


async def not_found_handler(request: Request, exc: NotFoundError) -> JSONResponse:
    """Return the standard domain not-found response."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": "NotFoundError",
            "message": exc.message,
            "status_code": exc.status_code,
        },
    )


async def duplicate_handler(request: Request, exc: DuplicateError) -> JSONResponse:
    """Return the standard domain duplicate response."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": "DuplicateError",
            "message": exc.message,
            "status_code": exc.status_code,
        },
    )