---
name: spec-template
description: Template and rules for writing or updating docs/spec.md in Python/FastAPI projects following SDD. Always use it when a new feature must be specified, an existing one modified, or acceptance criteria written before implementing.
---

# Spec Template (SDD · FastAPI)

The spec is the project's **single source of truth**. The developer implements what it says and QA audits against it.
Golden rule: **change always enters through the spec, never through the code.**

## When to use this skill

- A new feature must be defined.
- A requirement changes (before touching code).
- The current spec is incomplete or ambiguous and must be normalized.

## Process

1. **Read the context**: `docs/spec.md` if it exists, `AGENTS.md` / `CLAUDE.md` and the user's request.
2. **Detect gaps**: if information that changes the contract is missing (fields, validations, error codes, permissions, persistence), do not invent requirements. If a human is available, **ask them before writing**; a subagent cannot ask, so:
   - Record the question in *Open questions and assumptions* with the simplest assumption and write the acceptance criterion on that assumption, marking it `(assumption)`.
3. **Write or update** `docs/spec.md` following the template below, without omitting sections (if one does not apply, write `N/A`).
4. **Update the change history** at the end of the spec.
5. **Run the final checklist** before closing the spec.

## Writing rules

- Describe **what** the system must do, not **how** to implement it. No code, internal function names or folder structure (unless it is a requirement).
- What is contract and must be exact: paths, HTTP methods, field names and types, required-ness, default values, constraints, status codes and error bodies.
- Field names are in `snake_case`, in English and without accents or special characters (`AGENTS.md` rule), and match the JSON exactly.
- The client's brief is `docs/client_request.md`; every requirement in it must map to a section, rule or CA of the spec, and anything it does not say is an open question, not an invention.
- The template examples use generic names: replace them with the project's real domain (`/tasks`, `title`, `priority`…) and with the literal messages the client asks for.
- Use **MUST** for what is mandatory and **MAY** for what is optional. Avoid "should", "usually", "fast", "etc.".
- Each **acceptance criterion**:
  - has a unique and stable ID: `CA-01`, `CA-02`… (a removed ID is never reused);
  - is **atomic** (a single behavior) and **verifiable** with a single pytest test;
  - uses the *Given / When / Then* format with concrete values.
- Cover the happy paths **and** the error ones (422 validation, 404 not found, 409 conflict, etc.).
- Each CA states the HTTP code **and**, when the spec fixes it, the exact body (error message); this lets the tester check it and keeps the criterion from passing by accident.
- If a CA depends on an assumption, mark it `(assumption)`.
- What will not be done is written explicitly in *Out of scope*.

## `docs/spec.md` template

````markdown
# SPEC — <Project / feature name>

**Version:** 1.0
**Status:** Draft | Approved   <!-- the agent leaves Draft; only the human sets Approved -->
**Last updated:** YYYY-MM-DD

## 1. Goal
What problem it solves and for whom, in 2-4 sentences.

## 2. Scope
### Included
- ...
### Out of scope
- ...

## 3. Stack
Technologies and persistence fixed by the project (see `AGENTS.md`).

## 4. Data model
### <Entity>
| Field | Type | Required | Default | Constraints | Description |
|-------|------|----------|---------|-------------|-------------|
| id | int | Yes (generated) | — | > 0, unique | Identifier |
| name | str | Yes | — | 1-100 characters | Name |
| price | float | Yes | — | > 0 | Price in euros |
| stock | int | No | 0 | ≥ 0 | Units available |

### API schemas
| Schema | Use | Fields |
|--------|-----|--------|
| `<Entity>Create` | POST input | name, price, stock |
| `<Entity>Update` | PATCH input | all optional |
| `<Entity>Read` | Output | id, name, price, stock |

### Enums
Exact values of each enum as they appear in the JSON (see `AGENTS.md`: English, lowercase `snake_case`).

## 5. API contract
### 5.1 `POST /items` — Create item
- **Input:** `ItemCreate`
- **Success response:** `201 Created` → `ItemRead`
- **Errors:**
  | Code | When | Body |
  |------|------|------|
  | 422 | Validation failed | Standard FastAPI format |
  | 409 | An item with that `name` already exists | `{"detail": "Item already exists"}` |

### 5.2 `GET /items/{item_id}` — Get item
...

## 6. Business rules
- **BR-01:** ...
- **BR-02:** ...

## 7. Acceptance criteria
| ID | Endpoint / Rule | Given | When | Then |
|----|-----------------|-------|------|------|
| CA-01 | POST /items | no item exists | I send `{"name": "Keyboard", "price": 25.5}` | I get 201 and the body contains `id`, `name="Keyboard"`, `price=25.5`, `stock=0` |
| CA-02 | POST /items | — | I send `{"name": "", "price": 25.5}` | I get 422 |
| CA-03 | POST /items · BR-01 | an item with `name="Keyboard"` exists | I send another with `name="Keyboard"` | I get 409 with `{"detail": "Item already exists"}` |

## 8. Test contract
- How the app is imported (e.g. `from app.main import app`).
- How each test is isolated (e.g. `app.storage.reset()` empties the data and resets ids).

## 9. Open questions and assumptions
| Question | Question to the client | Assumption adopted |
|----------|------------------------|--------------------|
| ... | ... | ... |

## 10. Change history (optional, `N/A` if it does not apply)
| Version | Date | Change | Affected CAs |
|---------|------|--------|--------------|
| 1.0 | YYYY-MM-DD | Initial version | CA-01…CA-03 |
````

## Checklist before closing the spec

- [ ] All sections exist (with `N/A` where they do not apply).
- [ ] Each endpoint has method, path, input, success response with code and an error table.
- [ ] Each field has type, required-ness, default value and constraints.
- [ ] Each endpoint and each business rule is covered by at least one CA.
- [ ] There are CAs for the error cases, not only the happy path.
- [ ] Each CA is atomic, uses concrete values and can be verified with a single test.
- [ ] There are no vague terms ("fast", "adequate", "etc.", "should").
- [ ] There are no implementation details that are not contract.
- [ ] Unresolved questions are in *Open questions and assumptions*; CAs that depend on an assumption are marked `(assumption)`.
- [ ] The change history is up to date and removed CA IDs have not been reused.
