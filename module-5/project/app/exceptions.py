from fastapi import Request
from fastapi.responses import JSONResponse


# TODO: Define NotFoundError and DuplicateError and their handlers (Lesson 7).
# Domain error JSON: {"error": "<class name>", "message": "...", "status_code": 404 or 409}