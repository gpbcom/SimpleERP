## Review: T1.17 (round 2, confirm fixes)

**Verdict:** Approved. All 3 blocking findings from round 1 are fixed, and the fix diff adds no new blocking defect.

### What changed in this round
- The study prompt now tells the agent that `request` is the issue number, as a JSON integer. That matches what `study_note.py check` accepts (E-F25-04). Before this fix, `check` refused every real note.
- The agent now sees the issue title and body as fenced, labelled untrusted data. They travel only through the reusable workflow's `with: prompt` input, never through a shell step, so the agent can read what the customer asked (UC-F25-05 steps 1 and 2).
- The study-note script is now a `CiCommand` in `erp_ci/feature_study/commands/`, behind a thin command file. The ticket no longer adds a line to the harness backlog in pyproject.toml (TKT-33).

### Acceptance criteria (only the ones the fixes touch)
- AC1 and AC3 (the note is written, checked and posted): the prompt now pins `request` as the issue number (test_the_prompt_describes_request_as_the_issue_number). `check` agrees (tests/ci/feature_study/study_note/test_study_note_check.py). Met.
- AC1 (the agent reads the request): the title and body are fenced in the prompt (test_the_prompt_fences_the_title_and_body_as_untrusted_data), and no `run` or `env` holds customer text (test_no_run_step_holds_text_written_by_the_customer). Met.
- The checks pass: `tests-evidences/pytest.txt` shows 3908 passed and 4 skipped, with the harness-conventions tests now green. `ruff-check.txt` and `mypy.txt` are clean.

### What to look at first
- `.github/workflows/feature-study.yml`, the `prompt:` block of the study job: the customer's text goes into the `with:` input only. In `.github/workflows/agent.yml`, `inputs.prompt` is used only in the Claude Code action's `with: prompt`, never in a `run` step. The agent's tools stay read-only for GitHub, as before.
- `.github/scripts/erp_ci/feature_study/commands/study_note_command.py`, `_check_note`: `request` must be an integer equal to the issue number, and `bool` is refused.
- `.github/scripts/feature_study/study_note.py`: `parents[1]` resolves to `.github/scripts`, and the note and answer jobs do a full checkout, so the import works in CI.

### Assumptions accepted
- The issue text goes in through the existing `prompt` input rather than a new GitHub read tool. This keeps T1.04's agent.yml unchanged and keeps the text out of every shell step.

### Follow-ups
- A body that contains the END fence line closes the fence early. Use a per-run nonce in the fence lines, or say that only the last END line counts.
- `check` now writes one extra WARNING log line to stderr before the problem list.
- `--help` prints the whole class docstring, its `Attributes:` section included. Keep the usage text in its own string.
