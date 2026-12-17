
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Literal, Optional

app = FastAPI(title="Task Tracker API")

tasks = []


class Task(BaseModel):
    task_id: int
    description: str
    status: Literal["pending", "in_progress", "completed"]


class TaskStatus(BaseModel):
    status: Literal["pending", "in_progress", "completed"]


@app.get("/")
def home():
    return {
        "message": "Welcome to Task Tracker API",
        "version": "1.0"
    }


@app.post("/tasks")
def add_task(task: Task):
    for t in tasks:
        if t["task_id"] == task.task_id:
            raise HTTPException(
                status_code=409,
                detail="Task ID already exists"
            )

    tasks.append(task.model_dump())

    return {
        "message": "Task added successfully",
        "task": task
    }


@app.get("/tasks")
def get_tasks(
    status: Optional[Literal[
        "pending", "in_progress", "completed"
    ]] = Query(default=None)
):
    if status:
        return [
            task for task in tasks
            if task["status"] == status
        ]

    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["task_id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


@app.patch("/tasks/{task_id}/status")
def update_status(task_id: int, task_status: TaskStatus):
    for task in tasks:
        if task["task_id"] == task_id:
            task["status"] = task_status.status

            return {
                "message": "Task status updated successfully",
                "task": task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
