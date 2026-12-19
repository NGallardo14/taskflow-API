from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum

class TaskStatus(str, Enum):
    CREATED = "Creada"
    IN_PROGRESS = "En curso"
    PAUSED = "En pausa"
    COMPLETED = "Finalizada"

class TaskResponse(BaseModel):
    id: int = Field(frozen=True)
    name: str = Field(min_length=3)
    description: str | None = Field(default=None)
    status: TaskStatus
    created_at: datetime
    due_date: datetime | None = Field(default=None)
