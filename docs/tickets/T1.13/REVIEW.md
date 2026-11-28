# T1.13: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets`

## What changed

- `ticket_tree.py integrate-team` creates `feature/team-<ID>-integration` from the contract's starting commit. It cherry-picks each accepted handoff's commits in a temporary worktree beside the main checkout, and always removes that worktree. Roles follow the contract's dependency order; roles with no dependency between them follow their task number, compared as a number (T2 before T10).
- The contract's approval is judged by T1.07's `ContractLifecycle.gate` (state, approval record, version, digest), so a contract marked Approved by hand, or edited after its approval, is refused before anything is created.
- On a conflict, the pick is aborted and the run stops. `conflict.json` is written with the files, roles, commits and `sent_to: architect`. The contract goes back to Draft at the same version with its approval cleared. No check runs and no candidate is recorded.
- On a clean run, the contract's required checks run once. If every check exits with 0, the head is the candidate; otherwise it is a rejected candidate (UC-F25-33 4a). The handoffs become Integrated, and the record goes to `.git/erp/<ID>/team/integration.json`. Once a revision is approved, a re-run keeps the picks already applied when they are the first commits of the new order.
- The integrator becomes the release engineer of a team integration: it never uses `--resolved` there, and never edits a file, chooses a side or merges.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Clean integration gives one candidate commit | `test_a_clean_run_with_passing_checks_gives_a_candidate`, tests-evidences/pytest.txt | ✅ Pass |
| 2. Conflicting pick: run stops, nothing edited or merged, changed contract needs a new approval | `test_a_conflicting_pick_is_aborted_and_the_branch_keeps_the_clean_picks`, `test_the_contract_sent_back_to_draft_loses_its_approval`, `test_a_draft_set_to_approved_by_hand_is_refused` | ✅ Pass |
| 3. Tests cover the clean and the conflicting paths | tests/harness/team_integration/ (clean, conflict, refusals), tests-evidences/pytest.txt | ✅ Pass |
| 4. T0, T1, T3 applied in that order on a branch from the starting commit | `test_commits_are_applied_in_dependency_order_from_the_starting_commit`, `test_a_commit_added_to_the_base_after_the_starting_commit_is_left_out` | ✅ Pass |
| 5. Pick aborted, no file edited, conflict to the architect | `test_the_conflict_names_its_files_roles_and_commits`, `test_no_check_runs_after_a_conflict` | ✅ Pass |
| 6. No worker resumes before a maintainer approves the new version | `test_a_revised_contract_that_is_only_proposed_is_refused`, `test_an_approved_state_with_no_approval_record_is_refused`, `test_a_contract_changed_after_its_approval_is_refused` | ✅ Pass |
| 7. Every check at exit code 0 gives the head as candidate | `test_a_clean_run_with_passing_checks_gives_a_candidate`, `test_a_failing_check_rejects_the_candidate` | ✅ Pass |
| 8. Base branch unchanged | `test_the_main_checkout_and_the_other_branches_are_left_alone`, `test_an_approved_revision_keeps_the_earlier_picks_and_records_a_candidate` (develop sha) | ✅ Pass |

## Look at first

- **The approval gate:** `check_contract` and `back_to_draft` in `.claude/scripts/team/integration.py`, read against `gate` in `.claude/scripts/erp_harness/contracts/contract_lifecycle.py`. The gate gets empty labels and a Ready status, so it ignores a `needs-maintainer-approval` label put back on the ticket (see the follow-ups). Required checks run with `shell=True`, which is safe only because the contract is approved as it stands.
- **The TKT-33 exception:** the coordinator added `.claude/scripts/team/integration.py` to the TKT-33 backlog in `pyproject.toml`, because the ticket began before the rule. TKT-33 says the backlog never grows. The checks pass, but the person should decide whether to accept this exception or ask for the conversion to `erp_harness`.
- **Continuing after a revision:** `kept_picks` and `run_picks`. The picks already applied must be the first commits of the new order, and the branch head must be the last commit applied.
- **No merge, no push:** the only ref written is the integration branch (`worktree add -b` plus the cherry-picks in its worktree). The `finally` block of `integrate_team` removes the worktree and its folder (TKT-27).
- **Import at module level:** `.claude/scripts/tickets/ticket_tree.py` now imports `integration` (and through it `erp_harness`) whenever it loads, for every subcommand.

## Assumptions accepted

- The ticket extends `ticket_tree.py` in `.claude` with no second set of agents: accepted, under D567 and TKT-31.
- Running the required checks once and recording the candidate are part of the integration: accepted, under UC-F25-33 steps 4 and 5 and flow 4a. Verification stays with T1.14.
- Re-approval of a changed contract is T1.07's approval: accepted, since the integration now uses T1.07's gate and clears the approval when it goes back to Draft.

## Follow-ups

- Convert `integration.py` to `erp_harness` classes with an SE exception and logging, import it from there in `ticket_tree.py`, and drop its backlog line (TKT-33). This also brings `.claude/scripts/team/` back to five files.
- `docs/technical/operations/devops.md` line 56 still lists the integration as coming with T1.13.
- A branch created before a git failure is left with no record, and the next run refuses it.
- An empty `required_checks` gives a candidate with no checks run.
- The move back to Draft is not added to the contract's `audit` list, and no E-F25-10 agent run is recorded.
- The gate ignores the ticket's labels and status (BR-F25-07).
- The unused `CONTRACTS` constant in the test helpers, and the module-level `branches()` and `MESSAGES` in the clean tests.
