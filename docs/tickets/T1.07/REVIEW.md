# T1.07: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets`

## What changed

- Scripts in `.claude/scripts/contracts/` build the work contract of a ticket from the Architect's task graph (E-F25-19). The tooling, not the agent, maps roles, gives each role its files and, for a bug, puts the failing test first.
- The contract check flags each file owned by two roles, each file with no owner, each criterion with no task or no check, and a fix that does not follow a failing test (BR-F25-22). An overlap can never be accepted.
- The lifecycle runs propose, then approve, revise, refuse or accept-gap, then change and gate. An approval holds for one version and one SHA-256 digest of the content. Any change returns the contract to Draft with a new version. An agent or a non-maintainer is refused and audited. The approval label put back, or a ticket out of Ready, refuses the approval and stops the run (exit 3) (UC-F25-30, BR-F25-23, BR-F25-07).
- `work-contract.yml` runs start, architect, propose and decide. A maintainer decides with `/contract ...` comments. Only the bot's latest marker counts as the contract. An approval is recorded as the commit status `work-contract/#<issue>` on the starting commit, and only `decide` may write it. `work-contract-gate.yml` is the reusable gate that worker jobs wait for.
- Fix since the last round (K15): T1.04's `agent.yml` gets an optional upload step, so the Architect's three files reach `propose`. Callers that pass no artifact see no change.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. A file owned by two roles is flagged with the file and both roles, and the contract cannot be approved | test_a_path_under_two_roles_gives_one_overlap_flag, test_the_roles_of_an_overlap_are_both_roles_sorted, test_an_overlap_left_refuses_the_approval_and_names_the_file_and_both_roles; tests-evidences/pytest.txt | ✅ Pass |
| 2. An unowned file, or a criterion with no task or no check, is listed as a gap | test_a_study_note_file_no_role_owns_gives_an_unowned_file_gap, test_a_task_file_no_role_owns_gives_an_unowned_file_gap, test_a_criterion_without_a_known_task_gives_a_gap, test_a_criterion_with_an_empty_check_gives_a_gap | ✅ Pass |
| 3. A ticket with the approval label: the start is refused and no contract is written | test_a_refused_start_posts_one_reason_and_writes_nothing, test_the_reason_of_a_label_refusal_names_the_label, test_a_ticket_awaiting_maintainer_approval_is_refused, test_build_with_the_approval_label_writes_no_contract | ✅ Pass |
| 4. Bug ticket: the first task is the failing test and every fix depends on it | test_the_first_test_engineer_task_is_moved_first_with_a_failing_test, test_every_backend_and_frontend_task_depends_on_it, test_a_fix_that_does_not_depend_on_the_failing_test_gives_a_gap | ✅ Pass |
| 5. A proposed contract shows the starting commit and one owner per file of the study note | test_the_state_the_version_and_the_starting_commit_are_shown, test_a_file_with_one_owner_shows_it, test_a_file_of_the_study_note_without_an_owner_is_marked_as_a_gap | ✅ Pass |
| 6. Approving a contract with an overlap is refused and the overlap is shown | test_an_overlap_is_refused_with_the_file_and_both_roles, test_an_overlap_can_never_be_accepted | ✅ Pass |
| 7. An agent or a non-maintainer approving is refused and audited | test_an_agent_or_a_non_maintainer_is_refused_and_audited, test_a_non_maintainer_or_a_bot_is_refused_and_audited, test_decide_by_a_non_maintainer_exits_one_and_audits_the_attempt | ✅ Pass |
| 8. A Proposed contract with no approval: no worker starts | test_a_proposed_contract_may_not_start, test_a_proposed_contract_is_refused, test_a_missing_status_is_refused, test_a_status_created_by_another_login_is_refused | ✅ Pass |
| 9. A change to an approved contract returns it to Draft until a new approval | test_the_architect_changing_an_approved_contract_raises_the_version_and_returns_it_to_draft, test_a_change_after_the_approval_closes_the_gate_until_a_new_approval, test_a_newer_draft_version_is_refused | ✅ Pass |
| 10. Approval label put back: the approval is refused and the run stops | test_the_approval_label_put_back_refuses_the_approval_and_stops_the_run, test_decide_with_the_label_back_exits_three, test_the_label_back_or_a_lost_ready_status_stops_the_run | ✅ Pass |

All checks pass: 2806 passed and 4 skipped in tests-evidences/pytest.txt, plus ruff, mypy and the folder-structure check, all run after the K15 change.

## Look at first

- **Who may approve, and how an approval is bound:** `.github/scripts/work_contract_github.py`, read line by line.
  - `_contract`: only the latest comment by `github-actions[bot]` that holds the marker is the contract.
  - `_is_maintainer`: the repository role must be admin or maintain, and any `[bot]` login is refused.
  - `_approve_status` and `_status_matches`: the version and the first 12 characters of the digest go into the commit status, and the gate requires a status created by the bot.
  - The gate also checks `contract_lifecycle.gate`: the digest, the version, the label and Ready.
- **The order of the refusals in `decide`:** `.claude/scripts/contracts/contract_lifecycle.py`, function `decide`. Actor first, then label and status (stops the run), then state, version, comment, and the overlap before open gaps.
- **Permissions in the workflows:** `.github/workflows/work-contract.yml`.
  - Only `decide` holds `statuses: write`.
  - The comment body reaches the script through `env` and a file, never interpolated into `run`.
  - `decide` runs one at a time per issue.
- **The K15 change to T1.04's reusable workflow:** `.github/workflows/agent.yml`. The upload step is skipped when no artifact is named and fails when a file is missing.

## Assumptions accepted

- K15, upload-artifact pinned to cf430e0 (v7.0.2): accepted. It is the version the other workflows pin.
- K15, artifact name `work-contract-architect`: accepted. `propose` downloads every artifact with merge-multiple.
- TICKET.md, DevOps linked as the design page: accepted. It describes the team under an approved contract.
- TICKET.md, criteria scoped to .claude and .github, with the screens left to T1.34: accepted. This matches the roadmap and the use cases.
- TICKET.md, the start is refused in the .github workflow while the label is on: accepted. BR-F25-23 asks for the tooling to enforce it.
- K15 decisions (`if-no-files-found: error`, no `always()` on the upload, paths as a multi-line string): sound. A failed agent run leaves no partial files that could become a contract.

## Follow-ups

- The Architect cannot read the ticket. It gets only the issue number, has no `gh` or GitHub tool, and is never given `ticket.json`. Hand it the ticket's title and body, marked as data (`.github/workflows/work-contract.yml`).
- `docs/technical/operations/devops.md` says the check refuses overlaps and gaps. In the code, the check flags them and the approval refuses them.
- `/contract approve` with no version is refused as 'version None'. Name the missing version and the expected form.
- The seven follow-ups already in PROGRESS.md still stand:
  - reading the board column with GITHUB_TOKEN;
  - a revision rebuilds version 1 instead of using `change`;
  - the order of the jq merge, and `kind` coming from the agent;
  - the Architect's write access in roles.json;
  - binding the approval to the digest in the command;
  - auditing a failed permission lookup;
  - the `ContractTransitionRefused` registry;
  - the `issue` dispatch input type.
