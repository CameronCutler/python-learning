# exercises/auth-system/app/routers/auth.py
# L8 — Auth endpoints

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.schemas.user import UserCreate, UserResponse, TokenResponse
from app.models.user import User
from app.database import get_db

# Import auth utilities
from app.auth import hash_password, verify_password, create_access_token, get_current_user

router = APIRouter()


# POST /register — create a new user
# 1. Check username/email not taken (409 if so). Either approach is fine:
#    - try/except around db.commit(), catching sqlalchemy.exc.IntegrityError
#    - check first with db.execute(select(User).where(...)).scalar_one_or_none()
# 2. Hash the password with hash_password()
# 3. Create User, add, commit, refresh
# 4. Return UserResponse (never the hashed_password!)
@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(get_db)):
    """
    Registers a new user.

    TODO: implement registration with duplicate checking.
    """
    existing_user = db.execute(select(User).where(User.username == user.username)).scalar_one_or_none()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already taken"
        )
    hashed_password = hash_password(user.password)
    new_user = User(username=user.username, email=user.email, hashed_password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return UserResponse.model_validate(new_user)


# POST /token — login, return JWT
# FastAPI provides OAuth2PasswordRequestForm which parses username + password
# from a form body (the standard OAuth2 format expected by Swagger's Authorize).
@router.post("/token", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """
    Authenticates user credentials and returns a JWT access token.

    Key concept: OAuth2PasswordRequestForm parses a form-encoded body with
    fields 'username' and 'password'. This is the standard format that lets
    the Swagger UI 'Authorize' button work out of the box.

    """
    user = db.execute(select(User).where(User.username == form_data.username)).scalar_one_or_none()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token({"sub": user.username})
    return TokenResponse(access_token=access_token)


# GET /me — return the currently authenticated user
# Use Depends(get_current_user) to extract the user from the JWT
@router.get("/me", response_model=UserResponse)
def get_me(current_user=Depends(get_current_user)): 
    """
    Returns the currently authenticated user.

    Key concept: Depends(get_current_user) runs the dependency before the
    endpoint. If the token is invalid or missing, get_current_user raises a
    401 and this function never executes.
    """
    return current_user


# Optional, ungraded: repeat the /me pattern at /profile.