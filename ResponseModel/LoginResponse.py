from sqlmodel import SQLModel
from typing import Optional


class LoginResponse(SQLModel):
    access_token: str
    token_type: str = "bearer"
    id: Optional[int] = None
    email: Optional[str] = None
