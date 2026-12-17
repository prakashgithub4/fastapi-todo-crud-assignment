from sqlmodel import Field, SQLModel
class UserBase(SQLModel):
    name:str = Field(min_length=3, max_length=20)
    email:str = Field(unique=True,nullable=False)
    password:str = Field(min_length=3,max_length=30)

    