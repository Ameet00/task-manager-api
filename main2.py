from fastapi import FastAPI,Depends
from pydantic import BaseModel
import json,os
from database import Base,engine,get_db
from models import Task
from sqlalchemy.orm import Session


Base.metadata.create_all(bind=engine)

TASK_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    with open(TASK_FILE) as f:
        return json.load(f)

def save_tasks():
    with open(TASK_FILE, "w") as f:
        json.dump(task , f, indent=2, ensure_ascii=False)

app = FastAPI()
task = load_tasks()


@app.get("/")
def API():
    endpoint = {"message": "TaskManagerAPI"}
    return endpoint

@app.get("/tasks")
def get_tasks(db : Session = Depends(get_db)):
     return db.query (Task).all()

class TaskSchema(BaseModel):
    title:str

@app.post("/tasks", status_code=201)
def create_tasks(task_item: TaskSchema, db : Session = Depends(get_db)):

    db_task = Task(title = task_item.title)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int , db : Session = Depends(get_db)):

   db_task = db.query(Task).filter(Task.id == task_id).first()
   if db_task is None:
       return {"message": "Task not found"}
   db.delete(db_task)
   db.commit()

   return {"message": "Task deleted"}

