from pydantic import BaseModel
from datetime import datetime

class Task(BaseModel):
    title: str
    task_data: str
    priority_level: str  # "low", "medium", "high"
    created_at: datetime | None = None
    id: str | None = None
    description: str | None = None
    completed: bool = False

