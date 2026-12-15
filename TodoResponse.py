from pydantic import BaseModel, ConfigDict
from typing import Optional


class TodoResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "title": "Learn FastAPI",
                "description": "Practice CRUD operations",
                "isComplete": False,
                "priority": "medium"
            }
        }
    )

    id: int
    title: str
    description: Optional[str] = None
    isComplete: bool
    priority: str