from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware
import uuid

app = FastAPI(
    title="Task Bank API",
    description="API для банка задач с подсказками",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://192.168.31.45:5173",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Модели данных
class Hint(BaseModel):
    text: str

class Task(BaseModel):
    id: str
    title: str
    description: str
    hints: List[Hint] = []

class TaskCreate(BaseModel):
    title: str
    description: str
    hints: List[Hint] = []

# База данных в памяти (для простоты)
tasks_db = {}

@app.get("/tasks", response_model=List[Task])
def get_tasks():
    return list(tasks_db.values())

@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: TaskCreate):
    new_id = str(uuid.uuid4())
    new_task = Task(id=new_id, **task.dict())
    tasks_db[new_id] = new_task
    return new_task

@app.get("/tasks/{task_id}/hint")
def get_hint(task_id: str):
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task = tasks_db[task_id]
    if not task.hints:
        return {"hint": "К этой задаче пока нет подсказок."}
    
    # Возвращаем первую подсказку
    return {"hint": task.hints[0].text}
