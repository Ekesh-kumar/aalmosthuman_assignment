from sqlalchemy.orm import Session
from typing import List, Optional
from sqlmodel import select
from app.models.user import User
from app.schemas.schema import UserCreate


def get_user(
    session: Session,
    user_create: UserCreate
) -> Optional[User]:
    return session.exec(select(User).where(User.email == user_create.email)).first()