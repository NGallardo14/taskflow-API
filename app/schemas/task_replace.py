from pydantic import BaseModel, Field
from datetime import datetime

class TaskReplace(BaseModel):
    name: str = Field(min_length=3)
    description: str | None = Field()
    due_date: datetime | None = Field()
