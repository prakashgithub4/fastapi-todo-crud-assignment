import jwt
from datetime import datetime, timedelta, timezone
from database.db import sessionDependency
from bcrypt import checkpw
from sqlmodel import select
from models.User import User
from dotenv import load_dotenv
import os

load_dotenv()


def verifyPassword(plain_password: str, has_password: str) -> str:
    return checkpw(
            plain_password.encode("utf-8"),
            has_password.encode("utf-8")
        )

    
def athorizeCredencials(email: str, password: str, session: sessionDependency):
    
    db_user = session.exec(select(User).where(User.email == email)).first()
    print(db_user)
    if not db_user:
        return False
    if (not verifyPassword(password, db_user.password)):
        return False

    return db_user


def create_token(data: dict) -> str:
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
    )
    to_encode.update({"exp": expire})
    return jwt.encode(
        to_encode,
        os.getenv("SECRET_KEY"),
        algorithm=os.getenv("ALGORITHM", "HS256")
    )