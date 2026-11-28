# T1.03: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets`

Round 2 only checked the fix for the one blocking finding of round 1. No full review was done again (TKT-12).

## What changed

- The guard's fallback sweep now runs once an hour, at minute 23. Before, it ran every 5 minutes, which would have used up the private repository's 2,000 free Actions minutes and stopped all CI.
- The label events and the forwarded `projects_v2_item` event still start the guard straight away. Only a card move that no event reports waits up to an hour for the sweep.
- A new workflow test fails if the sweep is scheduled more often than hourly.
- The page on the development process gives the new schedule and the reason for it.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. An agents' App removes the label: it is put back and reported | `test_an_app_that_removes_the_label_has_it_put_back_and_reported`, `test_the_report_is_appended_to_the_step_summary`, tests-evidences/pytest.txt | ✅ Pass |
| 2. A non-maintainer moves the card out of Backlog: it is moved back and reported | `test_a_labelled_card_moved_to_ready_goes_back_to_backlog`, `test_the_sweep_moves_back_only_labelled_cards_outside_backlog`, tests-evidences/pytest.txt | ✅ Pass |
| 3. The intake's App removes the label or moves the card: it is reverted like any non-maintainer | `test_an_app_that_removes_the_label_has_it_put_back_and_reported` (run once per App login), `test_a_labelled_card_moved_to_ready_goes_back_to_backlog`, tests-evidences/pytest.txt | ✅ Pass |
| 4. A maintainer (U47) removes the label: the removal stays and the card may go to Ready | `test_a_maintainer_may_remove_the_label`, `test_once_the_label_is_removed_a_move_to_ready_is_left_alone`, tests-evidences/pytest.txt | ✅ Pass |
| 5. The tests cover the label event and the project-status event | tests/ci/approval_guard/test_label_event.py, tests/ci/approval_guard/test_status_event.py, `test_the_project_status_event_starts_it_as_a_repository_dispatch`, tests-evidences/pytest.txt (2418 passed, 4 skipped) | ✅ Pass |

## Look at first

- The sweep schedule and the test that holds it to at most hourly: .github/workflows/approval-guard.yml:15 and tests/ci/approval_guard/test_approval_guard_workflow.py:30-34.
- Permissions are unchanged from round 1. The guard job may only read contents and write issues, and the board is reached through `PROJECT_TOKEN`: .github/workflows/approval-guard.yml and .github/scripts/approval_guard.py.

## Assumptions accepted

- An hourly sweep is enough. The native label and project-status events keep the 'within a minute' target of S05, and the sweep only catches moves that no event reported: accepted, because this is the trade-off round 1 asked for.

## Follow-ups

- The second assertion of `test_the_sweep_runs_at_most_hourly` is always true. The `minute.isdigit()` check is what enforces the rule.
- PLAN.md still says the sweep runs every 5 minutes. The explainer should record the change to hourly as a decision in IMPLEMENTATION.md.
- development-process.md:27 should be wrapped to the width of the rest of its paragraph.
