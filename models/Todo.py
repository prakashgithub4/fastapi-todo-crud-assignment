from typing import Optional
from datetime import datetime, timezone
from sqlmodel import Field
from models.TodoBase import TodoBase


class Todo(TodoBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
   
    created_at: datetime = Field(
        default=datetime.now(timezone.utc),
        nullable=False
    )
    user_id: int | None = Field(
        default=None,
        foreign_key="user.id"
    )