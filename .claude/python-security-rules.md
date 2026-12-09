# Security rules (scoped to this project)

The API has five CRUD endpoints, no authentication, no database and no outbound calls; its only
state is `tasks.json`. Only the rules below apply. Anything else (authentication, authorization,
cryptography, CORS, security headers, rate limiting, pagination, SSRF, SQL, templates, file
uploads, secrets management) is **not applicable unless the spec explicitly adds it**; do not
implement it on your own. Based on OWASP API Top 10 and CWE Top 25.

**MUST** = mandatory, **SHOULD** = recommended unless justified.

## 1. Input validation (architect: put the limits in the spec; developer: implement them)

- MUST validate every body and path parameter with Pydantic (type, range, length, enum).
- MUST reject unknown fields in input models (`model_config = ConfigDict(extra="forbid")`) and never
  accept `id` from the client (mass assignment).
- MUST bound free text and numbers: `title` non-empty with a maximum length, `description` with a
  maximum length, `effort_hours` >= 0 and finite (reject `NaN` and `inf`). The exact limits come from
  the spec; if it has none, record that as an open question.
- MUST use allowlists: `priority` and `status` are enums; any other value gives 422.
- MUST NOT use `assert` for validation (stripped by `python -O`).

## 2. Safe data handling

- MUST read and write `tasks.json` only with the `json` module; never `eval`, `exec`, `pickle` or
  `yaml.load`, and never `shell=True`.
- MUST keep the storage path fixed or set by the app/tests, never taken from a request.
- MUST NOT build file paths from user input.

## 3. Errors

- MUST return the status codes and messages defined in the spec; never expose stack traces,
  internal paths or exception text in a response.
- MUST NOT use a bare `except:` or `except Exception: pass`; catch specific exceptions.
- SHOULD NOT log full request bodies.

## 4. Output

- SHOULD return only the `Task` fields defined in the spec (output model separate from input; in the
  refactor phase via `response_model`).

## 5. Dependencies and environment

- MUST install only into `.venv` and add only dependencies the spec needs, unpinned as in `AGENTS.md`.
- MUST NOT commit `tasks.json` or environment files (see `.gitignore`); never read or write them.

## 6. Security tests (tester, only for limits stated in the spec)

Parametrized 422 cases: unknown field, `id` in the body, empty or oversized `title`, negative or
non-numeric `effort_hours`, invalid `priority`/`status`, wrong JSON types.

## Review checklist (qa-tester)

- [ ] Input models: `extra="forbid"`, enums, length and range limits as in the spec, no client `id`.
- [ ] No `eval`/`exec`/`pickle`/`shell=True`; JSON only via `json`.
- [ ] No stack traces or exception text in responses; no bare `except`.
- [ ] No extra security features beyond the spec (CORS, auth, headers, rate limits...).
- [ ] No dependencies outside what the spec needs; nothing installed outside `.venv`.
