from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Список задач")
tasks = []


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    completed: bool = False


@app.get("/")
def index():
    return {"message": "Мой список задач"}


@app.post("/tasks", status_code=201)
def add_task(task: TaskCreate):
    tasks.append(task)
    return task


@app.get("/tasks")
def get_tasks():
    return tasks
