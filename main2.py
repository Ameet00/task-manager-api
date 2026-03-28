from fastapi import FastAPI
from pydantic import BaseModel
import json,os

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
def get_tasks():
    return task

class Task(BaseModel):
    title:str

@app.post("/tasks", status_code=201)
def create_tasks(task_item: Task):
    global task
    task.append(task_item.dict())
    save_tasks()
    return task_item

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    global task
    task.pop(task_id)
    save_tasks()
    return task_id


