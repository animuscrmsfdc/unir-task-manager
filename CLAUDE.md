@AGENTS.md

## Claude Code

- Project: task manager API with persistence in `tasks.json`. The client request is `docs/client_request.md`.

- Subagents live in `.claude/agents/`, the spec and skeleton skills in `.claude/skills/`, and the refactor in `/refactor`.
- Launch only one workflow subagent at a time and stop when it finishes so the human can validate its report. Do not chain architect -> tester -> developer automatically.
- Always use the `.venv/bin/python` interpreter by path; never bare `python`, `pip` or `pytest`.
- Do not modify `docs/client_request.md`.
