
from sqlmodel import SQLModel


class UserResponse(SQLModel):
    id: int
    email: str
