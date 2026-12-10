"""CRUD endpoints for tasks."""

from typing import Annotated, Any
from uuid import UUID, uuid4

from fastapi import APIRouter, HTTPException, Path, Response

from app import storage
from app.models import Task, TaskInput

router = APIRouter(prefix="/tasks")

TaskId = Annotated[UUID, Path()]


def find(task_id: UUID) -> dict[str, Any]:
    """Return the stored task with the given id or raise 404."""
    for task in storage.tasks:
        if task["id"] == str(task_id):
            return task
    raise HTTPException(status_code=404, detail="Task not found")


@router.post("", status_code=201, response_model=Task)
def create_task(data: TaskInput) -> Task:
    """Create a task and persist it."""
    task = Task(id=uuid4(), **data.model_dump())
    storage.tasks.append(task.model_dump(mode="json"))
    storage.save()
    return task


@router.get("", response_model=list[Task])
def list_tasks() -> list[dict[str, Any]]:
    """List all tasks."""
    return storage.tasks


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: TaskId) -> dict[str, Any]:
    """Return one task by id."""
    return find(task_id)


@router.put("/{task_id}", response_model=Task)
def replace_task(task_id: TaskId, data: TaskInput) -> dict[str, Any]:
    """Replace the editable fields of a task."""
    task = find(task_id)
    task.update(data.model_dump(mode="json"))
    storage.save()
    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: TaskId) -> Response:
    """Delete a task by id."""
    task = find(task_id)
    storage.tasks.remove(task)
    storage.save()
    return Response(status_code=204)
