
from pydantic import BaseModel, ConfigDict


class TodoRequest(BaseModel):
    title: str
    description: str

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "title": "Learn FastAPI",
                "description": "Practice CRUD operations"
            }
        }
    )
