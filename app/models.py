"""Pydantic models and enums for tasks."""

from enum import Enum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Priority(str, Enum):
    """Task priority levels."""

    low = "low"
    medium = "medium"
    high = "high"
    blocking = "blocking"


class Status(str, Enum):
    """Task workflow states."""

    pending = "pending"
    in_progress = "in_progress"
    in_review = "in_review"
    completed = "completed"


class TaskInput(BaseModel):
    """Client-provided task fields (request body)."""

    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1, max_length=100)
    description: str = Field(default="", max_length=1000)
    priority: Priority = Priority.medium
    effort_hours: float = Field(default=0, ge=0, le=10000, allow_inf_nan=False)
    status: Status = Status.pending
    assigned_to: str = Field(default="", max_length=100)


class Task(TaskInput):
    """A stored task: input fields plus its generated id."""

    id: UUID
