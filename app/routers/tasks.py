from uuid import UUID, uuid4

from fastapi import APIRouter, HTTPException, Response

from app import storage
from app.models import Task, TaskInput

router = APIRouter(prefix="/tasks")


def find(task_id):
    for task in storage.tasks:
        if task["id"] == str(task_id):
            return task
    raise HTTPException(status_code=404, detail="Task not found")


@router.post("", status_code=201)
def create_task(data: TaskInput):
    task = Task(id=uuid4(), **data.model_dump())
    storage.tasks.append(task.model_dump(mode="json"))
    storage.save()
    return task


@router.get("")
def list_tasks():
    return storage.tasks


@router.get("/{task_id}")
def get_task(task_id: UUID):
    return find(task_id)


@router.put("/{task_id}")
def replace_task(task_id: UUID, data: TaskInput):
    task = find(task_id)
    task.update(data.model_dump(mode="json"))
    storage.save()
    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: UUID):
    task = find(task_id)
    storage.tasks.remove(task)
    storage.save()
    return Response(status_code=204)
