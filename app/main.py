from fastapi import FastAPI,Depends, status, HTTPException
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.models.task import Task
from app.schemas.task_create import TaskCreate
from app.schemas.task_response import TaskResponse
from app.schemas.task_update import TaskUpdate
from app.schemas.task_status import TaskStatusUpdate
from app.schemas.task_replace import TaskReplace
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

@app.get("/tasks/{id}")
async def get_task(id:int, db: Session = Depends(get_db)):
    datos = db.get(Task, id)
    if not datos:
        raise HTTPException(status_code=404, detail="No hemos encontrado esa tarea")
    
    return datos

@app.put("/tasks/{id}", response_model= TaskResponse)
async def update_tasks(id:int, task: TaskReplace, db: Session = Depends(get_db)):
    datos = db.get(Task, id)
    if datos:
        datos.name = task.name
        datos.description = task.description
        datos.due_date = task.due_date
        db.commit()
        db.refresh(datos)
        return datos
    else:
        raise HTTPException(status_code=404, detail="No hemos encontrado esa tarea")

@app.patch("/tasks/{id}", response_model=TaskResponse)
async def path_tasks(id:int, task:TaskUpdate, db: Session = Depends(get_db)):
    datos_task = task.model_dump(exclude_unset=True)
    datos = db.get(Task, id)
    
    if datos:
        datos_task = datos_task.items()
        for x, y in datos_task:
            setattr(datos, x, y)
        db.commit()
        db.refresh(datos)
        return datos
    else:
        raise HTTPException(status_code=404, detail="No hemos encontrado esa tarea")

@app.delete("/tasks/{id}", status_code = status.HTTP_204_NO_CONTENT)
async def delete_tasks(id:int, db: Session = Depends(get_db)):
    datos = db.get(Task,id)
    if datos:
        db.delete(datos)
        db.commit()
    else:
        raise HTTPException(status_code=404, detail="No hemos encontrado esa tarea")

@app.patch("/tasks/{id}/status")
async def path_tasks(id:int, task:TaskStatusUpdate, db: Session = Depends(get_db)):
    datos = db.get(Task, id)
    
    if datos:
        datos.status = task.status
        db.commit()
        db.refresh(datos)
        return datos
    else:
        raise HTTPException(status_code=404, detail="No hemos encontrado esa tarea")