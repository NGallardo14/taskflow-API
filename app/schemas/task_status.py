from pydantic import BaseModel, Field, ConfigDict
from enum import Enum
from app.schemas.task_response import TaskStatus

class TaskStatusUpdate(BaseModel):
    status: TaskStatus
