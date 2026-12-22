from sqlmodel import SQLModel


class LoginResponse(SQLModel):
    id: int
    email: str
    token: str
