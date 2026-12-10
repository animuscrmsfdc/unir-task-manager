# Tasks

Implementation order. Spec: `docs/spec.md`.

## T-01 — Models and enums
- **What:** Define the `Priority` and `Status` enums, the `TaskInput` model (limits, `extra="forbid"`, defaults) and the `Task` output model.
- **Files:** `app/models.py`
- **Criteria:** AC-02, AC-04, AC-05, AC-06, AC-07, AC-08, AC-09, AC-10, AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18, AC-19
- **Done when:** invalid bodies listed in those criteria are rejected and enum values are accepted by the models.

## T-02 — JSON storage
- **What:** Implement load at startup, save after every write, and `configure`, `reset`, `reload`.
- **Files:** `app/storage.py`
- **Criteria:** AC-34, AC-35, AC-36, AC-37, AC-38, AC-39, AC-40, AC-41
- **Done when:** state survives `reload()`, a missing file gives an empty state, and `reset()` empties the data.

## T-03 — Create and read endpoints
- **What:** Implement `POST /tasks`, `GET /tasks` and `GET /tasks/{id}` with the 404 body.
- **Files:** `app/routers/tasks.py`
- **Criteria:** AC-01, AC-02, AC-03, AC-20, AC-21, AC-22, AC-23, AC-24
- **Done when:** the endpoints return the codes and bodies of those criteria.

## T-04 — Update and delete endpoints
- **What:** Implement `PUT /tasks/{id}` (full replacement) and `DELETE /tasks/{id}` (204, empty body).
- **Files:** `app/routers/tasks.py`
- **Criteria:** AC-25, AC-26, AC-27, AC-28, AC-29, AC-30, AC-31, AC-32, AC-33
- **Done when:** the endpoints return the codes and bodies of those criteria.

## T-05 — Wire the app
- **What:** Register the tasks router in the FastAPI app and install the custom 422 handler (`detail` items with only `type`, `loc`, `msg`; no `input`/`ctx`; non-finite `effort_hours` gives 422, not 500).
- **Files:** `app/main.py`
- **Criteria:** AC-01 to AC-43 (all go through the app); AC-42 and AC-43 are specific to the 422 handler
- **Done when:** `.venv/bin/python -m pytest -v` passes and `.venv/bin/python -m fastapi dev app/main.py` starts without errors (NFR-02).

## T-06 — Requirements
- **What:** Keep `requirements.txt` (`fastapi[standard]`, unpinned) and `requirements-dev.txt` as in `AGENTS.md`.
- **Files:** `requirements.txt`, `requirements-dev.txt`
- **Criteria:** none (NFR-01)
- **Done when:** `pip install -r requirements-dev.txt` succeeds in `.venv`.

## T-07 — README
- **What:** Write installation and run instructions, name the AI assistant used and add two or three representative prompts.
- **Files:** `README.md`
- **Criteria:** none (NFR-03)
- **Done when:** the README contains installation, run command, assistant used and 2-3 prompts.

## T-08 — Delivery package
- **What:** Produce the zip `actmod2_name_surname.zip` excluding `.venv`, `.git`, `__pycache__` and `tasks.json`.
- **Files:** none in the repository
- **Criteria:** none (NFR-04)
- **Done when:** the zip contains the project, `requirements.txt` and `README.md` and none of the excluded items.

## Coverage check
AC-01 T-03 · AC-02 T-01/T-03 · AC-03 T-03 · AC-04..AC-19 T-01 · AC-20..AC-24 T-03 · AC-25..AC-33 T-04 · AC-34..AC-41 T-02 · AC-42, AC-43 T-05. All 43 criteria are covered.
