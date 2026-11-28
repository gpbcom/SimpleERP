## Review: T1.05 (round 3, confirm fixes)

**Verdict:** approve. The blocking finding from round 2 is fixed, and the fix adds no new blocking defect.

### What changed in this round
- In CI mode the Code Reviewer's Bash allow-list (`git diff`, `git log`, `git show`, `ticket_tree.py diff`) is now checked against each simple command with only its leading `NAME=value` assignments removed. Wrappers are no longer stripped before the check.
- A simple command that starts with a wrapper (`env`, `command`, `nohup`, `timeout`, `nice`, `xargs`, matched by basename) or with `eval` is refused for any role that has a `bash` list. This closes the `env -S` / `--split-string` route and the `xargs` route, where xargs adds words read from stdin.

### Acceptance criteria
| Criterion | Evidence | Result |
| --- | --- | --- |
| AC1: the Code Reviewer writes no file, and a write it attempts is refused (UC-F25-31, E-F25-20) | `tests/harness/guard_role/test_guard_role_reviewer.py::test_the_code_reviewer_cannot_run_a_command_that_writes`, now with the four wrapper cases; `tests-evidences/pytest.txt` (2291 passed, 3 skipped) | Met |
| The other criteria | Unchanged since the round 1 review; `tests-evidences/` was refreshed (ruff, mypy, pytest, structure with open tickets) | Met |

### What to look at first
- `.claude/hooks/guard_role.py`, `decide()`, around lines 285-298. This is the permission boundary of the Code Reviewer: assignments are stripped, wrappers and `eval` are refused, then the prefix and `writes_output()` checks run.
- `.claude/hooks/guard_role.py`, `without_assignments()`, around line 119. It removes nothing but the leading assignments.

### Assumptions accepted
None in this round.

### Follow-ups
- The `wrapped` test in `decide()` repeats what the prefix match already refuses. Document it as defence in depth, or remove it (K06).
- Add tests for `/usr/bin/env git diff`, `eval git diff` and `FOO=1 git diff` (allowed) (K02).
