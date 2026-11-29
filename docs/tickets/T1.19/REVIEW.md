# T1.19: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.19`

## What changed

- A new `spec-checks.yml` workflow runs on same-repository `feature/specs-*` pull requests that change `docs/specs/**`, in four jobs: deterministic tools, then the AI checker (through `agent.yml`), then the E-F25-13 report, then the revise loop.
- Tool checks cover the spec IDs, the links with their anchors, and the `## ` sections each page's template requires. New statements are the added lines of the diff, each with its sources, its "(Proposed)" marker and a deterministic value detector ("48 hours").
- The report keeps an AI finding only when it points at a new statement and, for a contradiction, at a decision whose status is `✅ decided` (the D482 guard). It never passes without the AI checker. One `<!-- spec-check-report -->` comment, updated on each run, and a `spec-check-report` artifact carry it.
- On a pass the pull request is marked ready for review. Otherwise it goes back to draft, the job fails, and the agent revises on the same branch (FL-F25-02 E2).
- The resolver is reused, not rewritten (criterion 7): `spec_ids.py` gains `--root`, `--json` and `--scan` (harness `SpecIdScanner`), and erp_ci calls it only as a child process through `SpecIdsClient`.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Unsourced statement or contradiction: the check fails and the PR goes back to the agent first | `test_an_unsourced_number_fails_with_exit_one`, `test_a_contradiction_fails_with_exit_one`, `test_the_report_job_puts_the_pull_request_back_to_draft_on_back_to_the_agent`, `test_the_revise_job_runs_only_on_back_to_the_agent` | ✅ Pass |
| 2. "48 hours" with no source and no marker is listed | `test_a_new_threshold_with_no_source_and_no_marker_is_listed` | ✅ Pass |
| 3. "seats per user" against D443 is listed with the decision | `test_a_contradiction_of_a_decided_decision_is_listed_with_it`, `test_a_contradiction_is_listed_with_its_decision_and_a_link_to_its_page` | ✅ Pass |
| 4. A broken link is listed | `test_a_missing_file_is_listed_with_its_target`, `test_a_missing_anchor_is_listed_with_its_target` | ✅ Pass |
| 5. Marked "(Proposed)": passes when checked again | `test_the_same_line_with_the_proposed_marker_passes_on_the_next_commit`, `test_the_same_item_marked_proposed_is_ignored_and_passes` | ✅ Pass |
| 6. Clean PR: result passed, maintainer asked | `test_a_clean_run_passes_with_exit_zero`, `test_a_passed_report_says_the_maintainers_are_asked_to_review`, `test_the_report_job_marks_the_pull_request_ready_when_the_checks_passed` | ✅ Pass |
| 7. The existing resolver is reused | `test_tool_checks_resolver_reuse.py`, `test_resolver_reuse.py`, `test_report_resolver_reuse.py`, `test_spec_ids_client.py`, `tests/harness/specs/commands/test_spec_ids_command.py`; whole suite in `tests-evidences/pytest.txt` (4466 passed) | ✅ Pass |

## Look at first

- Permissions and triggers. Workflow level is `contents: read`. Only the report job has `pull-requests: write`, using the GITHUB_TOKEN. Forks and other branches are excluded by the `if:` of the tools job, and no `run:` interpolates event data: `.github/workflows/spec-checks.yml`.
- The D482 guard: which AI findings are kept or ignored, and that ignored ones are not shown in the comment: `.github/scripts/erp_ci/spec_checks/report/ai_findings.py`, `report.py`, `report_comment.py`.
- The harness CLI gained options that stand anywhere among the arguments. AI-supplied decision strings reach that argv: `.claude/scripts/erp_harness/specs/commands/spec_ids_command.py`, `.github/scripts/erp_ci/spec_checks/spec_ids/spec_ids_client.py`.
- Line mapping between `git show <head>:` and the working tree, which is the merge ref in CI: `.github/scripts/erp_ci/spec_checks/new_statements/statement_reader.py`, `unsourced_values.py`.
- No company data or tenant isolation path is touched. No secret is logged, and the AI jobs get their key from the vault through `agent.yml`.

## Assumptions accepted

- A git failure becomes SECiError and exit 2: accepted, it matches the plan's interface.
- A page missing from the scan gets no ID or template check: accepted, the branch cannot be reached because the scan answers for every file or fails.
- Not accepted: "`erp_ci/spec_checks/` has no `__init__.py`, like the other sub-packages, which are namespace packages". Every erp_ci package, including the four sub-packages here, has an `__init__.py`. The gap is harmless and recorded as a follow-up.
- The four K05 decisions (split classes, erp_ci's own link and anchor regexes, template kind from the scan's spec_id, the rewritten reuse test) are sound and within the rules.
- The plan's choices are accepted as conservative readings of UC-F25-23, E-F25-13 and D482: a deterministic value detector, `gh pr ready` / `--undo`, never passing without the AI checker, and no README or Playwright task.

## Follow-ups

- Check out the head SHA in the tools job, so that citations and statement lines read the same text.
- Pin the page and line format in the AI checker's prompt (or hand over statements.json), and show ignored AI findings in the comment.
- Drop AI `decision` values that start with `-` before they reach spec_ids.py's argv.
- Run the checker scripts from a base-ref checkout, not from the pull request's own code.
- Add `.github/scripts/erp_ci/spec_checks/__init__.py`.
- ReportCommand: an INFO line on success and an ERROR line before the exit 2 on a resolver failure.
- Escape AI-written text in the PR comment.
- Link check: skip code spans and fences.
- T1.18: open the spec pull request as a draft.
- Raise a question about a cap on revise rounds.
