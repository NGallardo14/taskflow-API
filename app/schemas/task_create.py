from pydantic import BaseModel, Field
from datetime import datetime

class TaskCreate(BaseModel):
    name: str = Field(min_length=3)
    description: str | None = Field(default=None)
    due_date: datetime | None = Field(default=None)