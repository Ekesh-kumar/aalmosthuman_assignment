from sqlmodel import create_engine, Session
from app.core.config import Settings

from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = Settings().DB_URL

engine = create_engine(DATABASE_URL, echo=True)

def get_session():
    """
    Docstring for get_session
    Descritption: Yields a database session.
    """
    with Session(engine) as session:
        yield session