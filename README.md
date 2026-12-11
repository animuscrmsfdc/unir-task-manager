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
source .venv/bin/activate             # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt   # runtime only: requirements.txt
```

Start the API (leave it running in this terminal):

```bash
fastapi dev app/main.py            # http://127.0.0.1:8000
# if your shell picks up a global FastAPI instead of the venv's:
python -m fastapi dev app/main.py
```

Tasks are stored in `tasks.json` (created on the first write, git-ignored). Delete it to start
from an empty list. Stop the API with `Ctrl+C`.

### Try the API with Swagger

1. Open http://127.0.0.1:8000/docs.
2. Expand `POST /tasks`, click **Try it out**, enter `{"title": "Write report"}` and click **Execute**.
   The response is `201` with the task and its generated `id` (a UUID). Copy the `id`.
3. Use `GET /tasks`, `GET /tasks/{id}`, `PUT /tasks/{id}` and `DELETE /tasks/{id}` the same way
   (paste the `id` into the path field). A made-up id gives `404`, an invalid value (for example
   `"priority": "urgent"`) gives `422`.

### Try the API with curl

[curl/tasks.sh](curl/tasks.sh) has one command per case, each with its expected status code in the
comment above it. Open a second terminal, select a line and run it. Run the first one
(*Create a task and keep its id*) before the others: it stores the id in `$ID`.

```bash
ID=$(curl -s -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d '{"title":"Write report"}' | python3 -c 'import sys,json; print(json.load(sys.stdin)["id"])')
curl http://127.0.0.1:8000/tasks               # list (200)
curl http://127.0.0.1:8000/tasks/$ID           # get one (200)
curl -i -X DELETE http://127.0.0.1:8000/tasks/$ID   # delete (204)
curl http://127.0.0.1:8000/tasks/$ID           # now 404
```

### Tests and checks

```bash
python -m pytest -v                # run the tests (they use a temporary file, never tasks.json)
python -m mypy app                 # type check
python -m ruff check .             # lint
```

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
refactorer). See [AGENTS.md](AGENTS.md) for the workflow and rules,
[docs/dev-history.md](docs/dev-history.md) for how each cycle was built and
[docs/prompt_log.md](docs/prompt_log.md) for every prompt, in order.

Every step followed the same loop, driven by short prompts: one agent per step, a new branch and
pull request per step, a human review before the next step, and the change entering through the
spec before the tests and the code. Representative prompts, verbatim and in the order they were
sent (the full list is in [docs/prompt_log.md](docs/prompt_log.md)):

**1. A change that goes spec, then tests, then code (one full cycle).** The developer found that
FastAPI's default 422 handler crashes with a 500 on `NaN`. Instead of accepting the fix, I
challenged it against the client request and the spec, then sent it through every agent in order.
The cycle produced AC-42 and AC-43 and spec v1.2.

> is the custom 422 handler a conflict with the client request or the spec? tell me what is the impact of your point to review
>
> run the architect to update the spec
>
> run the tester to add tests for AC-42 and AC-43
>
> first go with red phase for the two new tests
>
> if the remaining relevant issues are fixed now, then commit these changes and push to the feature branch

Why it works: the question asks for impact before any change, the agents run one at a time, the new
tests must be seen failing against the old behavior (red phase), and the commit is conditional on
nothing relevant being left open.

**2. Check the work against what the client asked for.** Done twice: once after the tests and once
before delivery, so the evaluation criteria are traced to tests and then to the running app.

> confirm that tests are reflecting the evaluation criteria in @docs/client_request.md until now
>
> the final steps are: review the evaluation criteria from client requests to the current codebase to ensure 100% accomplishment.

**3. Turn a QA report into small, disciplined cycles.** After the qa-tester reported warnings, I
asked for a triage (fix the cheap ones, ignore the rest), a dedicated branch for each change, and a
record of every cycle so the process is repeatable.

> run the tester agent, create a new branch if files are going to be created or updated
>
> set up Ruff on a new branch first
>
> create a new branch to fix the warnings or ignore them if minor or not easily solveable. Also add a new dev-history.md file to capture all the cycles of how we built the solution
>
> add to AGENTS.MD the rule that for every cycle you must add it to dev-history.md. Then commit and push the refactor. Then run the qa-tester, hightlight only relevant facts

Why it works: each prompt names the agent or action, the branch rule and the stop condition, and the
process rule is written into [AGENTS.md](AGENTS.md) so it applies to later cycles without repeating it.
