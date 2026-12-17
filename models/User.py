from typing import Optional
from models.UserBase import UserBase
from sqlmodel import Field
from datetime import datetime, timezone


class User(UserBase, table=True):
    __tablename__ = "users"
    id: int|None = Field(default=None, primary_key=True)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(
        default=datetime.now(timezone.utc),
        nullable=False
    )