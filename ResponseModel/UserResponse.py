
from sqlmodel import SQLModel


class UserResponse(SQLModel):
    id: int
    email: str
    profile_image: str | None = None
    
