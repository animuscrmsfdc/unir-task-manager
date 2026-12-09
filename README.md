# Task Manager API

REST API built with FastAPI to create, read, update and delete work tasks. Each task has an id,
title, description, priority (`low`, `medium`, `high`, `blocking`), estimated effort in hours,
status (`pending`, `in_progress`, `in_review`, `completed`) and an assignee. Data is persisted
in a local JSON file (`tasks.json`).

This is Deliverable 1 (Module 2) of the *Programa Avanzado en Inteligencia Artificial para
Programar*; the project will grow in later modules. The client's requirements are in
[docs/client_request.md](docs/client_request.md).

## Setup and run

Requires Python 3.13 or 3.14.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt   # runtime only: requirements.txt

fastapi dev app/main.py            # http://127.0.0.1:8000/docs
python -m pytest -v                # run the tests
python -m mypy app                 # type check
```

Tasks are stored in `tasks.json` (created on first write, git-ignored).

## Endpoints

| Method and path | Purpose |
| --------------- | ------- |
| `POST /tasks` | Create a task (201) |
| `GET /tasks` | List all tasks (200) |
| `GET /tasks/{id}` | Get a task (200, 404 if missing) |
| `PUT /tasks/{id}` | Update a task (200, 404 if missing) |
| `DELETE /tasks/{id}` | Delete a task (204, 404 if missing) |

## AI Tooling & Sample Prompts

The project was built with **Claude Code** (Anthropic's CLI/IDE coding assistant) following a
Spec-Driven Development workflow with specialized subagents (architect, tester, developer, QA,
refactorer). See [AGENTS.md](AGENTS.md) for the workflow and rules.

Sample prompts: _to be added at the end of the project._
