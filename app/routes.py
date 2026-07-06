from fastapi import APIRouter, HTTPException

from app.database import tasks
from app.models import Task
import app.database as db

router = APIRouter()

@router.get("/")
def home():
    return {
        "message": "Welcome to TaskVault!"
    }

@router.get("/tasks")
def get_tasks():
    return tasks

@router.post("/tasks")
def create_task(task: Task):
    task.id = db.next_task_id
    db.next_task_id += 1
    db.tasks.append(task)
    return {
        "message": "Task created successfully",
        "task": task,
        "task_id": task.id
    }

@router.get("/tasks/{task_id}")
def get_task(task_id: int):

    if task_id >= len(tasks):
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return tasks[task_id]

@router.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):

    if task_id >= len(tasks):
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    tasks[task_id] = updated_task

    return {
        "message": "Task updated successfully"
    }


@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    if task_id >= len(tasks):
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    deleted_task = tasks.pop(task_id)

    return {
        "message": "Task deleted",
        "task": deleted_task
    }

