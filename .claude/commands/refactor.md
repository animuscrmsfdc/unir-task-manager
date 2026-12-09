---
description: Refactors the code in app/ (typing, Annotated, response_model and docstrings) without changing behavior
argument-hint: "[file or folder, defaults to app/]"
---

Delegate this task to the `refactorer` subagent. Do not do it yourself in the main thread.

Prerequisite: the tests must be green. If they are not, do not launch the subagent and tell me.

Refactor scope: $ARGUMENTS

If the scope is empty, use all of `app/`.

When the subagent finishes, show me its report as is: the table of changes per file, the pytest
result before and after and the mypy output. Do not chain other agents: I validate the result
(and I can then ask for `qa-tester` in refactor phase).
