from fastapi import FastAPI,Depends, status
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.models.task import Task
from app.schemas.task_create import TaskCreate
from app.schemas.task_response import TaskResponse
app = FastAPI()

@app.get("/tasks")
async def get_tasks(db: Session = Depends(get_db)):
    datos = db.query(Task).all()
    return {"tasks" : datos}

@app.post("/tasks",response_model = TaskResponse, status_code = status.HTTP_201_CREATED)
async def post_tasks(task: TaskCreate, db: Session = Depends(get_db)):
    new_task = Task(name = task.name, description = task.description, due_date = task.due_date)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task