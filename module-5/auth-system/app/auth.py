# exercises/auth-system/app/auth.py
# L8 — JWT utility functions
#
# Your task: Implement password hashing and JWT creation/verification.

import bcrypt
from passlib.context import CryptContext

# Import jwt from jose, and JWTError
from jose import jwt, JWTError

# Import Depends, HTTPException, status from fastapi
from fastapi import Depends, HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from app.database import get_db

# ── Config ─────────────────────────────────────────────────────────────────────
# In production, SECRET_KEY should come from an environment variable.
# Never hard-code secrets in real code!
SECRET_KEY = "dev-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# HTTPBearer extracts the token from the "Authorization: Bearer <token>" header.
# Swagger UI will show a single "Value" field to paste your token directly.
http_bearer = HTTPBearer()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# Implement hash_password(password: str) -> str
# Use bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
def hash_password(password: str) -> str:
    """Returns the bcrypt hash of the given plain-text password."""
    return pwd_context.hash(password)


# Implement verify_password(plain: str, hashed: str) -> bool
# Return False if plain exceeds 72 UTF-8 bytes; otherwise use bcrypt.checkpw.
def verify_password(plain: str, hashed: str) -> bool:
    """Returns True if plain matches the hashed password."""
    if len(plain.encode("utf-8")) > 72:
        return False
    return pwd_context.verify(plain, hashed)


# Implement create_access_token(data: dict) -> str
# 1. Copy data into a new dict
# 2. Add "exp" key: datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
# 3. Return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
#
# Key concept: JWTs contain a payload (claims) signed with the SECRET_KEY.
# Anyone can decode the payload, but only someone with SECRET_KEY can create
# a valid signature. The "exp" claim makes the token expire automatically.
def create_access_token(data: dict) -> str:
    """Creates a signed JWT access token."""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# Implement get_current_user(credentials, db) — a FastAPI dependency
# 1. Extract the token string: token = credentials.credentials
# 2. Try to decode the token: jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
# 3. Extract "sub" (subject = username) from the payload
# 4. Look up the user in the DB
# 5. Raise 401 if any step fails
#
# Key concept: Security(get_current_user) on an endpoint means FastAPI will
# call this function first and inject its return user. If the function raises
# an exception, the endpoint never runs — the error is returned instead.
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Security(http_bearer),
    db: Session = Depends(get_db),
):
    """
    Dependency that extracts and validates the JWT, returning the current user.

    TODO:
    1. credentials_exception = HTTPException(401, ...)
    2. try: payload = jwt.decode(...)
    3. username = payload.get("sub") — raise if None
    4. Look up user by username in DB — raise if not found
    5. return user
    """
    credentials_exception = HTTPException(
        status_code=401,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if not isinstance(username, str) or not username:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    from app.models.user import User  # Import here to avoid circular imports

    user = db.query(User).filter(User.username == username).first()
    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user