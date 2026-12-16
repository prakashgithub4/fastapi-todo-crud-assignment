from contextlib import contextmanager
from typing import Annotated

from dotenv import load_dotenv
import os
from fastapi import Depends
from sqlmodel import Session, create_engine, SQLModel

load_dotenv()

USERNAME = os.getenv("DB_USERNAME")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DATABASE_NAME = os.getenv("DB_NAME")
DB_PORT = os.getenv("DB_PORT")
DB_URL = (
    f"mysql+mysqlconnector://{USERNAME}:{DB_PASSWORD}@localhost:{DB_PORT}/"
    f"{DATABASE_NAME}"
)
engine = create_engine(DB_URL, echo=True)


def create_table():
    SQLModel.metadata.create_all(engine)


@contextmanager
def get_session_context():
    session = Session(engine)
    try:
        yield session
    except:
        session.rollback()
        raise
    finally:
        session.close()


def get_session():
    with get_session_context() as session:
        yield session


sessionDependency = Annotated[Session, Depends(get_session)]
