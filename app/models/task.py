from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy import Integer, String, Enum, DateTime, CheckConstraint
from app.database.base import Base
from app.schemas.task_response import TaskStatus
from datetime import datetime


class Task(Base):
    __tablename__ = "tasks"

    __table_args__ = (
        CheckConstraint("LENGTH(name) >= 3", name="check_task_name_length"),
    )

    id : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name : Mapped[str] = mapped_column(String, nullable=False)
    description : Mapped[str | None] = mapped_column(String(250))
    status : Mapped[TaskStatus] = mapped_column(Enum(TaskStatus, values_callable=lambda enum_class: [member.value for member in enum_class]) , nullable=False, default=TaskStatus.CREATED)
    created_at : Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.now)
    due_date : Mapped[datetime | None] = mapped_column(DateTime)
