from sqlmodel import Field

from models.UserBase import UserBase


class UserRequest(UserBase):
    password: str = Field(min_length=3, max_length=30)
