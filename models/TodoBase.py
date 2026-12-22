from typing import Optional

from sqlmodel import Field, SQLModel


class TodoBase(SQLModel):
    name: str = Field(min_length=3, max_length=100)
    description: Optional[str] = None
    is_complete: bool = False
    priority: str = "medium"
    user_id: int | None = Field(foreign_key="users.id")
