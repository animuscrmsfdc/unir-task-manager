import json
from pathlib import Path

path = Path("tasks.json")
tasks = json.loads("[]")


def load():
    global tasks
    if path.exists():
        with open(path, encoding="utf-8") as f:
            tasks = json.load(f)
    else:
        tasks = []


def save():
    with open(path, "w", encoding="utf-8") as f:
        json.dump(tasks, f)


def configure(new_path):
    global path
    path = Path(new_path)


def reset():
    global tasks
    tasks = []
    save()


def reload():
    load()


load()
