from sqlalchemy import Column, LargeBinary

from models.UserBase import UserBase
from sqlmodel import Field
from datetime import datetime, timezone


class User(UserBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    password: str = Field(min_length=3, max_length=255, nullable=False)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(
        default=datetime.now(timezone.utc),
        nullable=False
    )
    
    profile_image: str | None = Field(default=None)