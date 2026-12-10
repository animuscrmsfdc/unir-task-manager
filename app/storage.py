"""Persistence of tasks in a JSON file, kept in memory and saved after each write."""

import json
from pathlib import Path
from typing import Any

path: Path = Path("tasks.json")
tasks: list[dict[str, Any]] = json.loads("[]")


def load() -> None:
    """Load tasks from the JSON file, or start empty if it does not exist."""
    global tasks
    if path.exists():
        with open(path, encoding="utf-8") as f:
            tasks = json.load(f)
    else:
        tasks = []


def save() -> None:
    """Write the in-memory tasks to the JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f)


def configure(new_path: str | Path) -> None:
    """Point storage at a different JSON file."""
    global path
    path = Path(new_path)


def reset() -> None:
    """Empty the task list and save it."""
    global tasks
    tasks = []
    save()


def reload() -> None:
    """Reload tasks from the JSON file."""
    load()


load()
