from sqlmodel import SQLModel


class LoginResponse(SQLModel):
    id: int
    email: str
    access_token: str
    token_type: str = "bearer"
