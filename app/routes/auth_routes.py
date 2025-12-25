from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import select
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import Session
from app.models import User
from app.auth.hashes import hash_password, verify_password
from app.auth.jwt_utils import create_access_token
from app.schemas import UserCreate, UserRead, Token
from app.dependency.data_base import get_session
from app.crud.auth_crud import get_user
from app.auth.jwt_utils import create_token_pair, verify_refresh_token

auth_router = APIRouter()
security = HTTPBearer()

@auth_router.post("/signup")
def signup(user_create: UserCreate, session: Session = Depends(get_session)):
    # Check if user exists
    existing_user = get_user(session, user_create)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user = User(email=user_create.email, password=hash_password(user_create.password))
    try:
        session.add(user)
        session.commit()            # Save to DB
        session.refresh(user)       # Refresh to get the ID
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail="Failed to insert user")
    return user

@auth_router.post("/signin", response_model=Token)
def signin(user_create: UserCreate, session: Session = Depends(get_session)):
    user = get_user(session, user_create)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    if not verify_password(user_create.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    tokens = create_token_pair(data={"sub": user.email})

    return tokens



@auth_router.post("/refresh")
def refresh_token(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    refresh_token = credentials.credentials

    payload = verify_refresh_token(refresh_token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token"
        )

    email = payload.get("sub")
    new_access_token = create_access_token({"sub": email})
    return {
        "access_token": new_access_token,
        "token_type": "bearer"
    }