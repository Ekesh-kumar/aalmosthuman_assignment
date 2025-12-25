from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import Session, select
from app.auth.jwt_utils import verify_token
from app.models.user import User
from app.dependency.data_base import get_session

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: Session = Depends(get_session)
):
    """
    Docstring for get_current_user
    Descritption: Retrieves the current authenticated user based on the provided JWT token.
    :param credentials: Description
    :type credentials: HTTPAuthorizationCredentials
    :param session: Description
    :type session: Session
    """
    token = credentials.credentials  # extract the token from header
    payload = verify_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    email = payload.get("sub")
    user = session.exec(select(User).where(User.email == email)).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    return user