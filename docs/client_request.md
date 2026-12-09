# Client request: Task manager API (Module 2, Deliverable 1)

Source: `PA01_entregable1.pdf` (Programa Avanzado en Inteligencia Artificial para Programar).

## Context

This project will grow module by module into an intelligent task manager (AI integration, database,
agents, container deployment). The domain is a web application where users create, read, update and
delete work tasks. This first deliverable builds the foundation: a REST API to manage tasks.

## Objectives

- Create a well-structured, multi-file Python project with FastAPI.
- Define Pydantic data models for input and output validation.
- Implement CRUD endpoints for tasks.
- Store data provisionally in memory (dict or list) or in a JSON file.
- Use AI assistants (Cursor, Claude Code) to generate and review code.

## Business requirements

### Project structure

Multi-file FastAPI project. Recommended minimum structure:

- `main.py`: application entry point; registers the router.
- `models.py`: Pydantic models representing tasks.
- `router.py` or `routes.py`: endpoint definitions.
- `storage.py` or `repository.py`: storage logic (in memory or JSON).

Flask is allowed by the client as an alternative with an equivalent structure and endpoints. This
project uses FastAPI.

### Task model

Minimum fields:

| Field | Description |
| ----- | ----------- |
| `id` | Unique identifier (auto-incremented integer or UUID) |
| `title` | Short title of the task (required) |
| `description` | Long text describing the task (may be empty initially) |
| `priority` | One of: low, medium, high, blocking (the PDF gives them in Spanish: `baja`, `media`, `alta`, `bloqueante`; this project uses the English values `low`, `medium`, `high`, `blocking`) |
| `effort_hours` | Decimal number with the estimated hours |
| `status` | One of: pending, in progress, in review, completed (the PDF gives them in Spanish: `pendiente`, `en progreso`, `en revisión`, `completada`; this project uses `pending`, `in_progress`, `in_review`, `completed`) |
| `assigned_to` | Name of the assigned person (string) |

Validation: types are validated and values outside the `priority` and `status` enums are rejected.

### Endpoints

| Method and path | Purpose | Success code |
| --------------- | ------- | ------------ |
| `POST /tasks` | Create a task | 201 |
| `GET /tasks` | List all tasks | 200 |
| `GET /tasks/{id}` | Get a task by id | 200 |
| `PUT /tasks/{id}` | Update an existing task | 200 |
| `DELETE /tasks/{id}` | Delete a task | 204 |

Any operation on an `id` that does not exist returns 404.

### Persistence

Data is kept in memory or in a JSON file, and must be retrievable with a GET after a POST in the
same session.

### Startup and AI usage documentation

- The project starts with `fastapi dev` without errors.
- `README.md` documents which AI assistant was used and two or three representative prompts.

## Deliverable

A `.zip` containing the project folder with all the Python files needed to run it, a
`requirements.txt` with the dependencies, and a short `README.md` with installation and run
instructions.

## Evaluation criteria (10 points, 2 per criterion)

1. **FastAPI project structure**: at least three files (main, models, router/storage), `requirements.txt`, and a README with run instructions.
2. **`Task` model with Pydantic**: all required fields; types validated; values outside the `priority` and `status` enums rejected.
3. **Working CRUD endpoints**: the five endpoints work with the correct HTTP codes (201 on create, 200 on read, 204 on delete, 404 when the id does not exist).
4. **Data persistence**: data stored in memory or a JSON file, and returned by GET after a POST in the same session.
5. **Startup and AI usage documentation**: starts with `fastapi dev` without errors; README documents the AI assistant used and two or three representative prompts.
