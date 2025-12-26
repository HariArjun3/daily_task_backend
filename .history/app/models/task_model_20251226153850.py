from pydantic import BaseModel, Field
from datetime import datetime

class Task(BaseModel):
    title: str = Field(..., min_length=1)  # Title cannot be empty
    task_data: str
    priority_level: str  # "low", "medium", "high"
    created_at: datetime | None = None
    id: str | None = None
    description: str | None = None
    completed: bool = False



