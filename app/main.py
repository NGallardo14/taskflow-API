from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.models.task import Task
from app.schemas.task_create import TaskCreate
app = FastAPI()

@app.get("/tasks")
async def get_tasks(db: Session = Depends(get_db)):
    datos = db.query(Task).all()
    return {"tasks" : datos}

@app.post("/tasks")
async def post_tasks(db: Session = Depends(get_db)):
    return