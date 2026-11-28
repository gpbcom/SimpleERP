# T1.10: Review note

**Verdict:** ✅ Approved (round 2, confirm fixes) · **Branch:** `feature/tickets`

## What changed

- When the handoff check lists the files a worker's branch changed, it no longer folds a rename into a single new path. A `git mv` out of another role's folder now shows the deleted file, so the check refuses the handoff and names that file and its owner (BR-F25-22, BR-F25-25, UC-F25-32 error flow 3e).
- The test helper builds the correct handoff with the same rename-free file list, so a correct worker's handoff still matches the check.
- The checks were run again on the ticket's own files: ruff, ruff format, mypy (575 files), and pytest (2937 passed, 4 skipped).

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Three roles with tasks each get their own worktree and branch from the same starting commit | test_three_roles_with_tasks_get_three_worktrees_from_the_starting_commit, test_no_two_roles_share_a_worktree_or_a_branch; tests-evidences/pytest.txt | ✅ Pass |
| 2. A write to a file the role does not own is refused and recorded as a blocker | test_a_write_to_a_file_of_another_role_is_denied_and_names_its_owner, test_a_denied_write_is_recorded_as_a_blocker; tests-evidences/pytest.txt | ✅ Pass |
| 3. A handoff that lists 2 of 3 commits is refused and the missing commit is named | test_a_handoff_missing_a_commit_of_the_branch_is_refused_and_names_it; tests-evidences/pytest.txt | ✅ Pass |
| 4. A required check with no exit code is refused | test_a_required_check_listed_without_an_exit_code_is_refused; tests-evidences/pytest.txt | ✅ Pass |
| 5. Commits that change another role's file are refused, with the file and its owner named | test_a_commit_changing_a_file_the_frontend_engineer_owns_is_refused, test_renaming_a_file_the_frontend_engineer_owns_into_the_backend_is_refused; tests-evidences/pytest.txt | ✅ Pass |
| 6. A starting commit that differs from the contract's is refused and nothing is integrated | test_a_starting_commit_that_differs_from_the_record_is_refused_and_not_accepted; tests-evidences/pytest.txt | ✅ Pass |
| 7. A complete handoff with every required check at exit code 0 is Accepted | test_a_handoff_with_every_file_owned_and_every_check_at_zero_is_accepted, test_a_complete_handoff_is_accepted_and_listed_with_its_commits; tests-evidences/pytest.txt | ✅ Pass |

## Look at first

- The ownership check on committed files: `file_problems` in .claude/scripts/team/worker_handoff.py (around line 157). This check is what catches writes made through Bash, which the Write/Edit hook (.claude/hooks/guard_ownership.py) never sees. Check that every path in the diff, including the old side of a move, goes through `owner_of`.
- The rename test in tests/harness/worker_handoff_evidence/test_worker_handoff_files.py, and the matching helper change in tests/harness/worker_handoff_evidence/helpers.py.

## Assumptions accepted

- No new assumption in this round. The round 1 assumptions stand.

## Follow-ups

- Optional: add a test that pins copy detection, a copy of another role's file run with `diff.renames=copies` in the config, so that a future git default cannot hide a copy's source. Today a copy shows as an added file and is checked correctly.
