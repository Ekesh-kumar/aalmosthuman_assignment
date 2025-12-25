from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):
    """
    Description: Represents a user in the system with authentication details.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    password: str
    created_at: Optional[str] = Field(default=None, index=False)