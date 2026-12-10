# Task manager API with FastAPI

REST API to create, read, update and delete work tasks, persisted in `tasks.json`. Deliverable 1
(Module 2) of a program that grows into an AI-powered task manager. The client's requirements are in
`docs/client_request.md`. The project follows **SDD** (Spec-Driven Development): the spec is the
single source of truth and every change enters through the spec, never through the code.

## Workflow (SDD with subagents)

```text
architect -> [human OK] -> tester -> [human OK] -> developer -> [human OK] -> qa-tester -> [human OK] -> /refactor
```

- A human validates each step before the next. An agent never invokes the next one on its own.
- If a requirement changes: first `docs/spec.md` (and `docs/tasks.md`), then tests, then code.
- If a test or the spec looks wrong, the agent that notices **stops and explains it**; it does not
  fix it in an area that is not its own.

| Agent      | May write to                                                         | Never touches            |
| ---------- | -------------------------------------------------------------------- | ------------------------ |
| architect  | `docs/spec.md`, `docs/tasks.md`, `requirements.txt`, empty skeleton  | `docs/client_request.md` |
| tester     | `tests/`                                                             | `app/`, `docs/`          |
| developer  | `app/` (and `requirements.txt` if a dependency is needed)            | `tests/`, `docs/`        |
| qa-tester  | nothing (read-only, report in the reply)                             | everything               |
| refactorer | `app/`                                                               | `tests/`, `docs/`        |

`docs/client_request.md` is the client's input; nobody modifies it. Agents are defined in
`.claude/agents/`; `/refactor` launches the refactorer.

## Environment

- Python 3.13 or 3.14. Everything is installed in the project's `.venv`; **never** global `pip` or `sudo`.
- Every agent shell command runs in a fresh shell: always call the venv interpreter by path
  (`.venv/bin/python`; Windows `.venv\Scripts\python`). Examples below use the Linux/macOS path.
- Dependencies, unpinned: `requirements.txt` = `fastapi[standard]`; `requirements-dev.txt` =
  `-r requirements.txt`, `pytest`, `mypy`, `ruff`. Add only what the spec needs, in the same change.

| Action          | Command                                                        |
| --------------- | -------------------------------------------------------------- |
| Install         | `.venv/bin/python -m pip install -r requirements-dev.txt`      |
| Start the API   | `.venv/bin/python -m fastapi dev app/main.py` (/docs)          |
| Tests           | `.venv/bin/python -m pytest -v` (never bare `pytest`)          |
| Type check      | `.venv/bin/python -m mypy app`                                 |
| Lint            | `.venv/bin/python -m ruff check .` (config in `pyproject.toml`) |

## Project structure

```text
AGENTS.md  CLAUDE.md  README.md  requirements.txt  requirements-dev.txt
tasks.json                 # runtime data, created by the app (git-ignored)
.claude/                   # settings.json, hooks/, agents/, commands/refactor.md, skills/, python-security-rules.md
docs/                      # client_request.md (input), spec.md, tasks.md (architect), prompt_log.md
app/                       # __init__, main.py (app + routers), models.py (Pydantic + enums),
                           # storage.py (load/save tasks.json), routers/{__init__,tasks}.py
tests/                     # __init__, conftest.py (JSON isolated per test), test_tasks.py
```

## General rules

- Language: code and docs in English; identifiers without accents. Field names follow the client
  (`title`, `effort_hours`, `assigned_to`). Enums are lowercase `snake_case` English equivalents of the
  client's Spanish values: `priority` = `low`, `medium`, `high`, `blocking`; `status` = `pending`,
  `in_progress`, `in_review`, `completed`.
- On a client ambiguity, **do not invent**: record it in `docs/spec.md` (open questions), pick the
  simplest option and mark it as an assumption. If a human is available, ask first.
- Acceptance criteria have stable `AC-xx` IDs, used in `docs/tasks.md` and tests; never reuse a removed ID.
- Never modify a test to make it pass; if it looks wrong, stop and explain.
- Do no more than the spec asks: no database, no extra endpoints, no authentication. The only
  persistence is `tasks.json` (loaded at startup, saved after each write).
- Tests never touch the real `tasks.json`: `conftest.py` points storage at a temporary file and resets it per test.
- Security: follow `.claude/python-security-rules.md` (scoped to this project; features it lists as
  not applicable are not built unless the spec adds them).
- Delivery: `actmod2_name_surname.zip` with the project, `requirements.txt` and `README.md`, without
  `.venv`/`venv`, `.git`, `__pycache__` or `tasks.json`. The README documents the AI assistant used and
  two or three representative prompts.
- **Prompt log**: store every prompt the user sends in `docs/prompt_log.md`, appended chronologically.
  Each entry is a heading `## DD/MM/YYYY HH:mm` (local time, from `date '+%d/%m/%Y %H:%M'`, never
  guessed) followed by the prompt verbatim. Do it first when handling each prompt. Only the main
  session writes the log; subagents do not.
- **Development history**: at the end of every cycle (agent step, spec change, fix or maintenance),
  the main session adds it to `docs/dev-history.md`: what triggered it, who did what, decisions,
  results (tests, mypy, ruff) and the PR/commit. Update the pending list and the final results too.
- Each agent ends with a short report: what it created or changed, and test results if it ran them.

## Development rules (developer)

The code is deliberately "bare"; `/refactor` adds full typing and docs later. Do not anticipate them.

- Annotations **only** where FastAPI/Pydantic need them: model fields (`title: str = Field(...)`)
  and endpoint parameters (path, query, body).
- No return annotations, no annotations on helpers, `storage.py` or variables.
- No docstrings or explanatory comments.
- No `response_model`, `Annotated`, or explicit `Query()`/`Path()`.
- Direct, readable code; no abstractions the spec does not ask for.

## Refactor rules (refactorer, tests green before and after)

- Add full typing (returns, helpers, `storage.py`), `Annotated` with `Query()`/`Path()`,
  `response_model`, and short docstrings on modules, classes and public functions.
- No behavior change: do not touch routes, status codes, messages or model semantics; do not modify `tests/`.
- Exit criteria: `pytest` unchanged and `mypy app` clean.
- If a change alters behavior, breaks a test or reveals a spec error, do not apply it: report it as
  an "out-of-scope proposal" and resolve it through the normal flow (architect -> tester -> developer).
