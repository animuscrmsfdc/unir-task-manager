---
name: architecture-skill
description: Creates the empty skeleton of a Python/FastAPI project (app/, tests/, storage with configure, reset and reload) so the tests can import the project and fail on an assertion, not on an ImportError. Use it after generating spec.md and tasks.md, or when asked to create the project folder structure.
---

# Empty FastAPI skeleton

The full folder structure is in `AGENTS.md` ("Project structure" section). Here only the minimum is
created so the tests can **import** the project and fail for the right reason (an assertion), not
with an `ImportError`.

## Files

- `app/__init__.py`, `app/routers/__init__.py` and `tests/__init__.py`: empty.
- `app/main.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="...")
```

- `app/storage.py`:

```python
def configure(path):
    pass


def reset():
    pass


def reload():
    pass
```

`configure` and `reload` are only created if the spec includes them in its "Test contract": the
persistence tests need them and without them they would fail with `AttributeError` instead of an
assertion.

Replace `"..."` with the real title of the API. Nothing else: no models, no endpoints, no
`app/routers/tasks.py`, no logic in the `storage.py` functions, no `tests/conftest.py` and no tests
(those belong to the tester and the developer). No type annotations, comments or docstrings
(`AGENTS.md` rules).
