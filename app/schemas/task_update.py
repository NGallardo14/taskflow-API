from pydantic import BaseModel, Field
from datetime import datetime

class TaskUpdate(BaseModel):
    name: str | None = Field(min_length=3, default=None)
    description: str | None = Field(default=None)
    due_date: datetime | None = Field(default=None)
