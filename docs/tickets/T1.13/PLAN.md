# T1.13: Integration in dependency order, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [UC-F25-33](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md)
- [BR-F25-26](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md)
- [BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md)
- [🔀 FL-F25-08 The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📏 BR-F25-25 A handoff without its commits and checks is refused](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md)
- [📏 BR-F25-24 One role, one worktree, one starting commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-11 Agents metered and audited](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [🗃️ E-F25-21 Worker handoff](../../specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md)
- [🗃️ E-F25-19 Work contract](../../specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md)
- [🗃️ E-F25-20 Agent role](../../specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md)
- [🗃️ E-F25-10 Agent run](../../specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- [📜 D567 The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [S-F25-33](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-33-integration.md)
<!-- /ticket:specs -->

## Summary

T1.13 adds team integration to the harness, as a new subcommand of the existing ticket script: `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --ticket <ID> --contract <file> --handoff <file>...`. The logic goes in a new module, `.claude/scripts/team/integration.py`. The command creates the branch `feature/team-<ID>-integration` from the contract's starting commit. It cherry-picks the commits of the accepted handoffs in the contract's dependency order, inside a temporary worktree that is always removed. On a clean integration it runs the required checks once and records the head as the candidate (or as a rejected candidate if a check fails). On a conflict it aborts the pick and stops, then writes the conflict, with its files, roles and commits, for the architect. It also puts the contract back to Draft, and it never edits a file, merges or pushes. Its records go under `<git common dir>/erp/<ID>/team/`.

Wave 1 has four test-writer tasks:

- K01: the shared helpers and the clean path.
- K02: the conflicting path, including the new approval and the reuse of the commits applied before the conflict.
- K03: the refusals of the preconditions.
- K04: a test on the integrator's agent definition.

Wave 2 has two implementer tasks: K05 writes the module and the ticket_tree.py subcommand, and K06 updates `.claude/agents/integrator.md` for its release-engineer role. Wave 3 has one doc-writer task, K07, which adds the harness mechanism to the "DevOps agents as a team" paragraph of `docs/technical/operations/devops.md`.

No task is needed under TKT-29: `.claude/` is excluded from it, and no test folder the ticket touches has a README. The ticket touches no screen (it lists `➖ No screen`), so no Playwright task is needed.

## Assumptions

- The ticket was written without running check_ticket.py (no shell available): link paths and link texts follow the specification page names and titles but are unchecked.
- Roadmap row says 'built on ticket_tree.py integrate' and no specification names the script's files; the ticket extends the harness in .claude and adds no second set of agents.
- Running the required checks once on the integration branch and recording the candidate commit are taken as part of this ticket (UC-F25-33 steps 4 and 5); the verification itself is T1.14.
- Maintainer re-approval of a changed contract is T1.07; this ticket only sends the conflict back to the architect and stops.
- No screen: .claude only; S-F25-33 Integration belongs to T1.34 in frontend/devops.
- No budget touched: neither the roadmap row nor the specifications give the ticket a non-functional measure.
- The tests-evidences folder holds a .gitkeep so it exists in git.
- Design-page links carry no heading anchor, to avoid a wrong anchor.
- No format is fixed yet for the work-contract and worker-handoff files: T1.07 and T1.10 have no PLAN.md. The plan fixes JSON files whose fields are the field names of E-F25-19 and E-F25-21 in snake_case (contract: ticket, version, state, starting_commit, tasks [{id, role, depends_on}], required_checks; handoff: contract {ticket, version}, role, worktree, branch, starting_commit, commits, changed_files, checks [{command, exit_code}], blockers, state). If T1.07 or T1.10 deliver other names, K05 reports the difference and a follow-up aligns them.
- 'Built on ticket_tree.py integrate' is read as a new subcommand of the same script: `ticket_tree.py integrate-team`, with its logic in a new `.claude/scripts/team/integration.py`. The existing `integrate` (uncommitted patches, TKT-5) is unchanged, because today's ticket waves depend on it. The new module does not import ticket_tree, which would be a circular import.
- The integration branch is `feature/team-<ID>-integration`, not the wireframe example `team/314/integration` of S-F25-33. The repository's GitFlow hooks only allow `feature/`, `bugfix/`, `hotfix/`, `support/` and `release/` names (TKT-15).
- The dependency order works at the level of roles, because one handoff holds one role's commits. Role A goes before role B when a task of B depends, directly or transitively, on a task of A. Independent roles go by their smallest task number, compared as numbers (flow 2a). A cycle between roles is refused.
- On a conflict, the integration puts the contract file back to Draft and keeps its version. The architect's revision raises the version, and the maintainer's re-approval is T1.07's gate. This ticket only refuses to integrate a contract that is not Approved, or a handoff of another contract version.
- Commits applied before a conflict are reused on a re-run (BR-F25-26, last example). They are kept only when they are the first commits of the new order and the branch head is the last of them; otherwise the run is refused and nothing changes. Resuming an interrupted run from its checkpoint stays with T1.15.
- The required checks run once through the shell, in the temporary integration worktree at the head. They have no timeout of their own, since the run's time and budget limits (flow 4e) belong to T1.15. A failing check records a rejected candidate (flow 4a), and verification and repair stay with T1.14.
- The audit of BR-F25-11 is an `events` list in `<git common dir>/erp/<ID>/team/integration.json`, and 'sent to the architect' is `conflict.json` beside it. Neither is a tracked file. The metered E-F25-10 agent run record is T1.12's and the workflow's, and the notifications are the console's (T1.34).
- A handoff already in state Integrated is accepted on a re-run, as the E-F25-21 lifecycle allows (Accepted becomes Integrated when its commits are applied).
- The tool restrictions of the release engineer role ('no write tool on the workers' files') belong to T1.05. This ticket only documents in `.claude/agents/integrator.md` that a team conflict is never resolved, and the command enforces it by aborting the pick.
- No README task (TKT-29): `.claude/` is excluded, and `tests/harness/` has no README. No Playwright task: the ticket touches no screen (`➖ No screen`, S-F25-33 is T1.34's).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04) | 4 of 4 |
| 2 | [K05](#k05), [K06](#k06) | 2 of 2 |
| 3 | [K07](#k07) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: shared helpers and the clean integration in dependency order | 🧪 test-writer | none | [K05](#k05) |
| 1 | [K02](#k02) Tests: a conflicting pick goes back to the architect and needs a new approval | 🧪 test-writer | none | [K05](#k05) |
| 1 | [K03](#k03) Tests: the integration refuses to start without its preconditions | 🧪 test-writer | none | [K05](#k05) |
| 1 | [K04](#k04) Test: the integrator's definition sends a team conflict back to the architect | 🧪 test-writer | none | [K06](#k06) |
| 2 | [K05](#k05) Team integration in dependency order: the module and the ticket_tree.py integrate-team command | 🐍 implementer | [K01](#k01), [K02](#k02), [K03](#k03) | [K07](#k07) |
| 2 | [K06](#k06) Integrator definition: the release engineer's team integration never resolves a conflict | 🐍 implementer | [K04](#k04) | none |
| 3 | [K07](#k07) DevOps design page: how the harness integrates the team's commits | 📝 doc-writer | [K05](#k05) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: shared helpers and the clean integration in dependency order"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: a conflicting pick goes back to the architect and needs a new approval"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: the integration refuses to start without its preconditions"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Test: the integrator's definition sends a team conflict back to the architect"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K05["K05 · 🐍 implementer<br/>Team integration in dependency order: the module and the ticket_tree.py integrate-team command"]:::implementer
    K06["K06 · 🐍 implementer<br/>Integrator definition: the release engineer's team integration never resolves a conflict"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K07["K07 · 📝 doc-writer<br/>DevOps design page: how the harness integrates the team's commits"]:::doc_writer
  end
  K01 --> K05
  K02 --> K05
  K03 --> K05
  K04 --> K06
  K05 --> K07
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: shared helpers and the clean integration in dependency order

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K05](#k05) |

**Files** (only this task may change them in its wave):

- `tests/harness/team_integration/helpers.py`
- `tests/harness/team_integration/test_team_integration_clean.py`

**Done when:** `uv run ruff check tests/harness/team_integration` and `uv run ruff format --check tests/harness/team_integration` pass, and `uv run pytest tests/harness/team_integration/test_team_integration_clean.py --collect-only -q` collects every test (they fail until K05).

**Brief:**

Write the shared test helpers and the clean-path tests of the team integration of T1.13. These are tests only, written first: they fail until K05 lands.

Specifications applied:
- UC-F25-33: docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md (main flow 1 to 5, alternative flows 1a, 2a and 4a, criteria 1, 4 and 5)
- BR-F25-24: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-11: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md
- E-F25-19: docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md
- E-F25-21: docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md
- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md
- Ticket: docs/tickets/T1.13/TICKET.md, criteria 1, 3, 4, 7 and 8.

THE INTERFACE (shared by K01, K02, K03 and K05):

Command: `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --ticket <ID> --contract <contract.json> --handoff <h.json> [--handoff ...]`. It runs from any checkout of the repository, and no `prepare` is needed.

Contract file (E-F25-19, JSON): `{"ticket": "T9.01", "version": 1, "state": "Approved", "starting_commit": "<sha>", "tasks": [{"id": "T0", "role": "Test Engineer", "depends_on": []}], "required_checks": ["<shell command>"]}`.

Handoff file (E-F25-21, JSON): `{"contract": {"ticket": "T9.01", "version": 1}, "role": ..., "worktree": ..., "branch": ..., "starting_commit": ..., "commits": [shas in order], "changed_files": [...], "checks": [{"command": ..., "exit_code": 0}], "blockers": [], "state": "Accepted"}`.

Order of the picks:
- Role A comes before role B when a task of B depends, directly or transitively, on a task of A.
- Roles that do not depend on each other follow their smallest task number, compared as numbers (T2 before T10).
- Within a handoff, its commits go in the listed order.

Branch: `feature/team-<ID>-integration`, created from the contract's starting commit, even when the base branch moved. The picks use `git cherry-pick` in a temporary worktree, which is always removed. The branch is kept, and each commit keeps its author and message.

Clean result:
- Each required check runs once, through the shell, at the head, and its exit code is recorded in order.
- When all exit codes are 0: `result` is `candidate`, `candidate` is the head sha, and the exit code is 0.
- When any check fails: `result` is `rejected`, `rejected_candidate` is the head sha, `candidate` is null, and the exit code is 1.
- Every handoff whose commits were all applied gets `state` `Integrated` in its file.

Conflict result (exit 1):
- The pick is aborted and the integration stops. The branch head is the last clean pick.
- `result` is `conflict`. `conflict` is `{files, roles, commits, sent_to: "architect"}`. It also goes to `<git common dir>/erp/<ID>/team/conflict.json`.
- The contract file's `state` becomes `Draft`, with its version unchanged.
- No check runs and `candidate` is null.

The JSON on stdout is also written to `<git common dir>/erp/<ID>/team/integration.json`. Its keys:
- `result`, `ticket`, `contract_version`, `branch`, `starting_commit`
- `order`: a list of `{place (1-based), role, source_commit, commit (picked sha or null), message, result: applied|aborted|waiting}`
- `checks`: a list of `{command, exit_code}`
- `candidate`, `rejected_candidate`, `conflict` (or null), `contract_state`
- `events`: a list of `{event: branch_created|commit_applied|pick_aborted|checks_run|candidate_recorded|candidate_rejected|contract_back_to_draft, ...}`

Refusal: exit 1, a line on stderr, and nothing created. The command never merges, never pushes and never changes the base branch or the main checkout.

HELPERS that K02 and K03 import from `tests.harness.team_integration.helpers`. Write exactly these names and signatures; you may reuse `tests.harness.ticket_tree.helpers` (GIT_ENV, environment, git):
- Constants: `TICKET = "T9.01"`, `BASE = "develop"`, `INTEGRATION_BRANCH = "feature/team-T9.01-integration"`, `TEST_ENGINEER = "Test Engineer"`, `BACKEND_ENGINEER = "Backend Engineer"`, `FRONTEND_ENGINEER = "Frontend Engineer"`, `SHARED_FILE = "shared.txt"`.
- `git(cwd: Path, *args: str) -> str`.
- `make_repo(base: Path) -> Path`: a repository at `base / "main"` on `develop`, with one commit holding `shared.txt` = "a\nb\nc\n".
- `role_commits(main: Path, branch: str, start: str, commits: List[Tuple[str, Dict[str, str]]]) -> List[str]`: creates `branch` from `start` without changing the main checkout (through a temporary worktree it removes), makes one commit per (message, files), and returns the shas in order.
- `write_contract(folder: Path, starting_commit: str, tasks: List[Dict[str, JsonValue]], required_checks: List[str], version: int = 1, state: str = "Approved") -> Path`.
- `write_handoff(folder: Path, role: str, branch: str, starting_commit: str, commits: List[str], state: str = "Accepted", version: int = 1) -> Path`.
- `integrate(main: Path, contract: Path, handoffs: List[Path]) -> subprocess.CompletedProcess[str]`: runs the command with a timeout of 120 s.
- `read_json(path: Path) -> Dict[str, JsonValue]`.
- `integration_record(main: Path) -> Dict[str, JsonValue]` and `conflict_record(main: Path) -> Dict[str, JsonValue]`: read `.git/erp/T9.01/team/integration.json` and `conflict.json`.
- `worktree_paths(main: Path) -> List[str]`: from `git worktree list --porcelain`.
- `three_roles(main: Path, folder: Path, required_checks: List[str]) -> Tuple[Path, List[Path], Dict[str, List[str]]]`: the Test Engineer T0 (adds `tests.txt`), the Backend Engineer T1 depending on T0 (two commits: `backend.txt`, then a second line to it), and the Frontend Engineer T3 depending on T1 (adds `frontend.txt`), each on its own branch from HEAD. It returns the contract, the handoffs listed Frontend, Test, Backend (on purpose out of order), and the shas per role.
- `conflicting_roles(main: Path, folder: Path, required_checks: List[str]) -> Tuple[Path, List[Path], Dict[str, List[str]]]`: Test T0 adds `tests.txt`; Backend T1 (depends on T0) sets line 2 of `shared.txt` to `backend`; Frontend T3 (depends on T1) has two commits, first `frontend.txt` (applies cleanly), then line 2 of `shared.txt` set to `frontend` (conflicts).

TESTS in `test_team_integration_clean.py`, one class `TestTeamIntegrationClean`, names written as sentences:
- Criterion 4: the commits are applied in the order T0, T1, T3 on a branch whose parent chain starts at the starting commit. Check the messages from `git log --reverse start..branch`, and check `order` places 1 to 4.
- Criteria 1 and 7: with checks `true`, exit 0, `result` is `candidate`, `candidate` is the branch head, every check has exit code 0, `integration.json` equals stdout, and every handoff file has state `Integrated`.
- Flow 2a: two roles with no dependency (tasks T10 and T2, handoffs given T10 first) are applied T2 first.
- Flow 1a: a commit added on `develop` after the starting commit is not on the integration branch, and the branch starts from the starting commit.
- Flow 4a: a check `false` gives exit 1, `result` `rejected`, `rejected_candidate` equal to the head, and `candidate` null.
- Criterion 8 and BR-F25-05: the `develop` sha and `git status --porcelain` of the main checkout are the same before and after, no branch but the integration branch changed, and no worktree is left besides the main one (TKT-27).
- BR-F25-11: `events` holds `branch_created`, one `commit_applied` per pick with its place, `checks_run` and `candidate_recorded`.

Rules: AGENT.md "Tests" (no docstrings or banners needed, sentences as names, one class per file, no `|` in types, `typing` generics). No mock: use real git repositories in `tmp_path`.

### <a id="k02"></a>K02: Tests: a conflicting pick goes back to the architect and needs a new approval

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K05](#k05) |

**Files** (only this task may change them in its wave):

- `tests/harness/team_integration/test_team_integration_conflict.py`

**Done when:** `uv run ruff check tests/harness/team_integration/test_team_integration_conflict.py` and `uv run ruff format --check tests/harness/team_integration/test_team_integration_conflict.py` pass, and `uv run pytest tests/harness/team_integration/test_team_integration_conflict.py --collect-only -q` collects every test once K01's helpers are integrated (they fail until K05).

**Brief:**

Write the conflicting-path tests of the team integration of T1.13. These are tests only, written first: they fail until K05 lands.

Specifications applied:
- UC-F25-33: docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md (error flows 3e and 3f, failed postcondition, criteria 2, 3 and 5)
- BR-F25-26: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md (every row of its examples)
- BR-F25-23: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-11: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md
- E-F25-19 (lifecycle Approved to Draft on a conflict): docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md
- E-F25-21: docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md
- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md
- Ticket: docs/tickets/T1.13/TICKET.md, criteria 2, 3, 5, 6 and 8.

The interface:
- Command: `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --ticket <ID> --contract <file> --handoff <file>...`.
- On a conflict, the command runs `git cherry-pick --abort` and stops, with exit 1. The branch `feature/team-<ID>-integration` keeps only the picks applied cleanly before.
- The stdout JSON, also written to `<git common dir>/erp/<ID>/team/integration.json`, has `result` `conflict`. In its `order`, the conflicted entry has `result` `aborted` and the later entries `waiting`. `checks` is empty, `candidate` is null and `contract_state` is `Draft`.
- `conflict` is `{files, roles, commits, sent_to: "architect"}`. Its roles and commits are those of the aborted commit and of the applied commits that changed those files. It is also written to `<git common dir>/erp/<ID>/team/conflict.json`.
- The contract file's `state` becomes `Draft`, with its version unchanged.
- `events` holds `pick_aborted` and `contract_back_to_draft`.
- A contract that is not `Approved`, or a handoff whose `contract.version` differs from the contract's, is refused: exit 1, nothing changed.
- On a re-run, when the branch exists, the commits recorded as applied must be the first commits of the new order, with the branch head on the last of them. They are kept, not picked again, and the integration continues after them.
- Nothing is merged or pushed, and the base branch and the main checkout never change.

Import from `tests.harness.team_integration.helpers`, which K01 writes in the same wave, exactly: `TICKET`, `BASE`, `INTEGRATION_BRANCH`, `BACKEND_ENGINEER`, `FRONTEND_ENGINEER`, `SHARED_FILE`, `git`, `make_repo`, `role_commits`, `write_contract`, `write_handoff`, `integrate`, `read_json`, `integration_record`, `conflict_record`, `worktree_paths`, and `conflicting_roles(main, folder, required_checks) -> Tuple[contract, handoffs, shas per role]`. In that scenario, Test T0 adds `tests.txt`, Backend T1 sets line 2 of `shared.txt` to `backend`, and Frontend T3 first adds `frontend.txt` (clean), then sets line 2 of `shared.txt` to `frontend` (conflicts). Do not write the helpers yourself. If one is missing or wrong when you check, report it in `blocked_by` (TKT-19).

TESTS, one class `TestTeamIntegrationConflict`:
- Criteria 2 and 5: exit 1. The branch head is the pick of Frontend's first commit, and its tree has no conflict marker (`git grep -n '<<<<<<<' <branch>` finds nothing). `git status --porcelain` of the main checkout is unchanged, no worktree is left, and `order` results are applied, applied, applied, aborted.
- The conflict holds `files` == [`shared.txt`], the roles Backend and Frontend, both conflicting commits, and `sent_to` `architect`, in stdout and in `conflict.json`.
- No check runs after a conflict: the check is a command that writes a file at an absolute path in `tmp_path`, and the file does not exist afterwards. `candidate` is null.
- Criteria 3 and 6: the contract file is back to `Draft`. Running again with the same files is refused and the branch head does not move. A revised contract at version 2 in state `Proposed` is refused. Version 2 `Approved` with the version 1 handoffs is refused.
- BR-F25-26, last example: once version 2 is `Approved`, with a new Frontend handoff whose second commit no longer touches `shared.txt` and every handoff at version 2, the integration exits 0. The earlier picks keep their shas (not picked again), and a candidate is recorded.
- Criterion 8: the `develop` sha is the same after the conflict and after the re-run.
- BR-F25-11: `events` holds `pick_aborted` with the conflict, and `contract_back_to_draft`.

Rules: AGENT.md "Tests". No mock: real git repositories in `tmp_path`.

### <a id="k03"></a>K03: Tests: the integration refuses to start without its preconditions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K05](#k05) |

**Files** (only this task may change them in its wave):

- `tests/harness/team_integration/test_team_integration_refusals.py`

**Done when:** `uv run ruff check tests/harness/team_integration/test_team_integration_refusals.py` and `uv run ruff format --check tests/harness/team_integration/test_team_integration_refusals.py` pass, and `uv run pytest tests/harness/team_integration/test_team_integration_refusals.py --collect-only -q` collects every case once K01's helpers are integrated (they fail until K05).

**Brief:**

Write the precondition tests of the team integration of T1.13. These are tests only, written first: they fail until K05 lands.

Specifications applied:
- UC-F25-33 (preconditions, error flow 1e): docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md
- BR-F25-25: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md
- BR-F25-23: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md
- BR-F25-24: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md
- E-F25-19 (tasks with no cycle): docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md
- E-F25-21: docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md
- Ticket: docs/tickets/T1.13/TICKET.md.

The interface: `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --ticket <ID> --contract <file> --handoff <file>...` refuses, with exit 1, a non-empty stderr and nothing created, when any of these holds:
- the contract `state` is not `Approved`;
- a role with tasks in the contract has no handoff;
- a handoff's `state` is neither `Accepted` nor `Integrated`;
- a handoff's `starting_commit` differs from the contract's;
- a handoff's `contract.version` differs from the contract's `version`;
- a handoff's role has no task in the contract;
- the role dependencies form a cycle;
- the starting commit does not exist.

"Nothing created" means: no branch `feature/team-T9.01-integration`, no `.git/erp/T9.01/team/integration.json`, no worktree left, and the `develop` sha and the main checkout's `git status --porcelain` unchanged.

Import from `tests.harness.team_integration.helpers`, which K01 writes in the same wave, exactly: `TICKET`, `BASE`, `INTEGRATION_BRANCH`, `TEST_ENGINEER`, `BACKEND_ENGINEER`, `FRONTEND_ENGINEER`, `git`, `make_repo`, `role_commits(main, branch, start, commits) -> List[str]`, `write_contract(folder, starting_commit, tasks, required_checks, version=1, state="Approved") -> Path`, `write_handoff(folder, role, branch, starting_commit, commits, state="Accepted", version=1) -> Path`, `integrate(main, contract, handoffs)`, `worktree_paths`. Do not write the helpers. If one is missing or wrong, report it in `blocked_by` (TKT-19).

TESTS, one class `TestTeamIntegrationRefusals`:
- Use `pytest.mark.parametrize` for the contract states `Draft`, `Proposed`, `Refused`, `Closed`, `Abandoned`, and for the handoff states `Submitted`, `Refused`, `Blocked`, `Abandoned`.
- One test for each other case above: a missing handoff, another starting commit, another contract version, a role without a task, a cycle (Backend T1 depends on Frontend T2, which depends on T1), and an unknown starting commit (40 zeros).
- Each case asserts the exit code, a non-empty stderr and "nothing created" through one shared private method of the class.

Rules: AGENT.md "Tests". No mock.

### <a id="k04"></a>K04: Test: the integrator's definition sends a team conflict back to the architect

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `tests/harness/wiring/test_agent_definitions.py`

**Done when:** `uv run ruff check tests/harness/wiring/test_agent_definitions.py` passes, and `uv run pytest tests/harness/wiring/test_agent_definitions.py -n 2` shows only the new test failing.

**Brief:**

Add one test to `TestAgentDefinitions` in `tests/harness/wiring/test_agent_definitions.py`: `test_the_integrator_sends_a_team_conflict_back_to_the_architect`. It reads `agent_body(agent_path("integrator"))` and asserts that the body contains these three exact strings:
- `ticket_tree.py integrate-team`
- `goes back to the architect`
- `never edits a file, chooses a side or merges`

The integrator is the release engineer of the agent team (the role mapping of T1.05). On a team integration, a conflicted pick is aborted and never resolved by it.

Specifications applied:
- BR-F25-26: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md
- UC-F25-33 ("AI involvement" and "Permissions"): docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md
- E-F25-20: docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md

Change nothing else in the file. Keep the existing tests and the import groups as they are. The test fails until K06 updates the agent definition.

### <a id="k05"></a>K05: Team integration in dependency order: the module and the ticket_tree.py integrate-team command

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01), [K02](#k02), [K03](#k03) | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/team/integration.py`
- `.claude/scripts/tickets/ticket_tree.py`

**Done when:** `uv run pytest tests/harness/team_integration -n 2`, `uv run pytest tests/harness/ticket_tree -n 2` and `uv run pytest tests/conventions -n 2` all pass, `uv run ruff check .claude/scripts/team/integration.py .claude/scripts/tickets/ticket_tree.py` passes, and `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --help` lists `--contract` and `--handoff`.

**Brief:**

Implement the release engineer's integration of T1.13 in the harness. It is built on `ticket_tree.py integrate`: the same script and the same state folder, but a new subcommand. The existing `integrate` command, which serves today's TKT-5 waves, stays unchanged.

Specifications applied:
- UC-F25-33: docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md
- FL-F25-08: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md
- BR-F25-26: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md
- BR-F25-23: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md
- BR-F25-25: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md
- BR-F25-24: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- BR-F25-11: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md
- E-F25-19: docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md
- E-F25-20: docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md
- E-F25-21: docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md
- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md
- DevOps: docs/technical/operations/devops.md
- Rules: TKT-5, TKT-15, TKT-27 of .claude/rules/tickets.md

FILES:
- `.claude/scripts/team/integration.py` (new): every rule of the integration. Module-level functions with Google docstrings, in the style of `ticket_tree.py`. It must NOT import `ticket_tree`, because that import would be circular and give it a second `TicketTreeError` class. It holds its own small `git()` helper and its own `TeamIntegrationError(Exception)`, and exposes `integrate_team(top: Path, ticket: str, contract: Path, handoffs: List[Path]) -> Tuple[Dict[str, JsonData], int]`.
- `.claude/scripts/tickets/ticket_tree.py`: add the `integrate-team` subcommand (`--ticket`, `--contract`, `--handoff` repeated and required) to `parser()` and `main()`. Put `.claude/scripts/team` on `sys.path` as `tickets.py` does for its groups. Catch `TeamIntegrationError` like `TicketTreeError` (`❌` on stderr, exit 1), and describe the command in `USAGE`.

BEHAVIOUR. Make the tests of K01, K02 and K03 pass without changing them:
1. Refuse before creating anything, with exit 1 and a reason on stderr, in any of these cases:
   - the contract is not `Approved` (BR-F25-23);
   - a role with tasks has no handoff, or a handoff is neither `Accepted` nor `Integrated` (BR-F25-25, flow 1e);
   - a handoff's starting commit or `contract.version` differs from the contract's (BR-F25-24, BR-F25-23);
   - a handoff's role has no task;
   - the role dependencies form a cycle;
   - the starting commit is unknown.
2. Order the picks:
   - Role A comes before role B when a task of B depends, directly or transitively, on a task of A.
   - Roles that do not depend on each other follow their smallest task number, compared as numbers (flow 2a).
   - Within a role, its handoff's commits go in the listed order.
3. Create `feature/team-<ID>-integration` from the contract's starting commit, never from the base head (flow 1a). The name is GitFlow-compliant (TKT-15). If the branch exists, apply step 7 instead.
4. Pick each commit with `git cherry-pick`, which keeps its author and message. The picks run in a temporary worktree beside the main checkout, `<parent>/.<repository>-erp-team/<ID>-<pid>`. Remove it in a `finally`, whatever happens, and run `git worktree prune` (TKT-27). Never pass `--no-verify`.
5. On a failed pick:
   - Read the unmerged files (`git diff --name-only --diff-filter=U`), then run `git cherry-pick --abort` and stop.
   - Mark that entry `aborted` and the later ones `waiting`.
   - Build the conflict `{files, roles, commits, sent_to: "architect"}`, with the aborted commit and the applied commits that changed those files.
   - Write `<git common dir>/erp/<ID>/team/conflict.json`.
   - Set the contract file's `state` to `Draft`, keeping every other field and the version (E-F25-19 lifecycle). The architect's revision raises the version, under T1.07.
   - Run no check, and exit 1.
6. After a clean last pick:
   - Run every `required_checks` command once, through the shell, in the temporary worktree at the head, and record the exit codes in order (step 4).
   - When all are 0, record the head as `candidate`, `result` `candidate`, exit 0. Otherwise record it as `rejected_candidate`, `result` `rejected`, exit 1 (flow 4a).
   - Set `state` `Integrated` in each handoff file whose commits were all applied (E-F25-21 lifecycle).
7. Re-run on an existing branch:
   - The commits recorded as applied in `integration.json` must be the first commits of the new order, and the branch head must be the pick of the last of them. They are kept, not picked again, and the integration continues after them (BR-F25-26: commits applied before the conflict are reused).
   - Otherwise refuse, with nothing changed.
8. Write the result to stdout and to `<git common dir>/erp/<ID>/team/integration.json`. Its keys:
   - `result`, `ticket`, `contract_version`, `branch`, `starting_commit`
   - `order` [{place, role, source_commit, commit, message, result}], `checks` [{command, exit_code}]
   - `candidate`, `rejected_candidate`, `conflict`, `contract_state`
   - `events`, the BR-F25-11 audit: branch_created, commit_applied with its place, pick_aborted with its conflict, checks_run with the exit codes, candidate_recorded or candidate_rejected, contract_back_to_draft.
9. Never merge, push, move the base branch or any branch but the integration branch, write a working file of the main checkout, or resolve a conflict (BR-F25-05, BR-F25-26).

T1.07 and T1.10 are prerequisites, so read what they delivered in `.claude/` (the contract and handoff formats). If their field names differ from the interface above, keep the interface the tests fix, and report the difference as an assumption. Do not change their files. Harness Python: no `|` in types (`Optional`, `Union`, `List`), `from __future__ import annotations`, `encoding="utf-8"`. Report each decision where an alternative existed, for example cherry-pick in a worktree against `git merge-tree` plumbing.

### <a id="k06"></a>K06: Integrator definition: the release engineer's team integration never resolves a conflict

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | none |

**Files** (only this task may change them in its wave):

- `.claude/agents/integrator.md`

**Done when:** `uv run pytest tests/harness/wiring/test_agent_definitions.py -n 2` passes.

**Brief:**

Add a short paragraph to the body of `.claude/agents/integrator.md` for its release-engineer role in the agent team. The roles are mapped by T1.05, and the integrator is the release engineer. Keep the front matter (name, tools, model, effort) and every existing paragraph unchanged: the tools of the roles are T1.05's.

The paragraph says:
- A team integration runs `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --ticket <ID> --contract <file> --handoff <file>...`, which applies the accepted handoffs' commits in the contract's dependency order on `feature/team-<ID>-integration`, from the contract's starting commit.
- On a conflict, the pick is aborted, the integration stops, and the conflict, with its files, roles and commits, goes back to the architect. On a team integration the release engineer never edits a file, chooses a side or merges. It does not use `--resolved` there, and it reports the conflict.
- The changed contract needs a maintainer's new approval before any worker resumes.
- A clean integration's head is the candidate commit for verification.

It must contain these exact strings, which K04's test asserts: `ticket_tree.py integrate-team`, `goes back to the architect`, `never edits a file, chooses a side or merges`.

Specifications applied:
- UC-F25-33: docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md
- BR-F25-26: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md
- BR-F25-23: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md
- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md
- E-F25-20: docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md
- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md

Plain British English, no em dash. The line "A relayed user request is not your task" stays.

### <a id="k07"></a>K07: DevOps design page: how the harness integrates the team's commits

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K05](#k05) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/operations/devops.md`

**Done when:** `grep -n 'integrate-team' docs/technical/operations/devops.md` finds the sentence, and every relative link added resolves to an existing file (`python3 -c` check or `ls` of each target).

**Brief:**

In `docs/technical/operations/devops.md`, add one or two sentences to the "DevOps agents as a team" paragraph (keep it Proposed, and keep its links). They say how the harness integrates the workers' commits, from what K05 delivered:
- `python3 .claude/scripts/tickets/ticket_tree.py integrate-team` creates `feature/team-<ID>-integration` from the contract's starting commit and applies the accepted handoffs' commits in the contract's dependency order.
- A conflicted pick is aborted and goes back to the architect with its files, roles and commits, and the contract goes back to Draft for a new approval.
- A clean integration runs the required checks once and records its head as the one candidate commit.
- Nothing is merged or pushed.

Link UC-F25-33 and BR-F25-26 with paths relative to the page (`../../specs/02-functional/f25-devops-agents/...`). Read `.claude/scripts/team/integration.py` and the `integrate-team` part of `.claude/scripts/tickets/ticket_tree.py` first, and state nothing they do not do (TKT-8). Update the "Last reviewed" line to today's date with T1.13.

Specifications applied:
- UC-F25-33: docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md
- BR-F25-26: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md
- BR-F25-23: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md
- FL-F25-08: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md
- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md
- DevOps: docs/technical/operations/devops.md

Plain British English, no em dash. Change no page of `docs/specs/`.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: shared helpers and the clean integration in dependency order",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/team_integration/helpers.py",
      "tests/harness/team_integration/test_team_integration_clean.py"
    ],
    "brief": "Write the shared test helpers and the clean-path tests of the team integration of T1.13. These are tests only, written first: they fail until K05 lands.\n\nSpecifications applied:\n- UC-F25-33: docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md (main flow 1 to 5, alternative flows 1a, 2a and 4a, criteria 1, 4 and 5)\n- BR-F25-24: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-11: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md\n- E-F25-19: docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md\n- E-F25-21: docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md\n- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md\n- Ticket: docs/tickets/T1.13/TICKET.md, criteria 1, 3, 4, 7 and 8.\n\nTHE INTERFACE (shared by K01, K02, K03 and K05):\n\nCommand: `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --ticket <ID> --contract <contract.json> --handoff <h.json> [--handoff ...]`. It runs from any checkout of the repository, and no `prepare` is needed.\n\nContract file (E-F25-19, JSON): `{\"ticket\": \"T9.01\", \"version\": 1, \"state\": \"Approved\", \"starting_commit\": \"<sha>\", \"tasks\": [{\"id\": \"T0\", \"role\": \"Test Engineer\", \"depends_on\": []}], \"required_checks\": [\"<shell command>\"]}`.\n\nHandoff file (E-F25-21, JSON): `{\"contract\": {\"ticket\": \"T9.01\", \"version\": 1}, \"role\": ..., \"worktree\": ..., \"branch\": ..., \"starting_commit\": ..., \"commits\": [shas in order], \"changed_files\": [...], \"checks\": [{\"command\": ..., \"exit_code\": 0}], \"blockers\": [], \"state\": \"Accepted\"}`.\n\nOrder of the picks:\n- Role A comes before role B when a task of B depends, directly or transitively, on a task of A.\n- Roles that do not depend on each other follow their smallest task number, compared as numbers (T2 before T10).\n- Within a handoff, its commits go in the listed order.\n\nBranch: `feature/team-<ID>-integration`, created from the contract's starting commit, even when the base branch moved. The picks use `git cherry-pick` in a temporary worktree, which is always removed. The branch is kept, and each commit keeps its author and message.\n\nClean result:\n- Each required check runs once, through the shell, at the head, and its exit code is recorded in order.\n- When all exit codes are 0: `result` is `candidate`, `candidate` is the head sha, and the exit code is 0.\n- When any check fails: `result` is `rejected`, `rejected_candidate` is the head sha, `candidate` is null, and the exit code is 1.\n- Every handoff whose commits were all applied gets `state` `Integrated` in its file.\n\nConflict result (exit 1):\n- The pick is aborted and the integration stops. The branch head is the last clean pick.\n- `result` is `conflict`. `conflict` is `{files, roles, commits, sent_to: \"architect\"}`. It also goes to `<git common dir>/erp/<ID>/team/conflict.json`.\n- The contract file's `state` becomes `Draft`, with its version unchanged.\n- No check runs and `candidate` is null.\n\nThe JSON on stdout is also written to `<git common dir>/erp/<ID>/team/integration.json`. Its keys:\n- `result`, `ticket`, `contract_version`, `branch`, `starting_commit`\n- `order`: a list of `{place (1-based), role, source_commit, commit (picked sha or null), message, result: applied|aborted|waiting}`\n- `checks`: a list of `{command, exit_code}`\n- `candidate`, `rejected_candidate`, `conflict` (or null), `contract_state`\n- `events`: a list of `{event: branch_created|commit_applied|pick_aborted|checks_run|candidate_recorded|candidate_rejected|contract_back_to_draft, ...}`\n\nRefusal: exit 1, a line on stderr, and nothing created. The command never merges, never pushes and never changes the base branch or the main checkout.\n\nHELPERS that K02 and K03 import from `tests.harness.team_integration.helpers`. Write exactly these names and signatures; you may reuse `tests.harness.ticket_tree.helpers` (GIT_ENV, environment, git):\n- Constants: `TICKET = \"T9.01\"`, `BASE = \"develop\"`, `INTEGRATION_BRANCH = \"feature/team-T9.01-integration\"`, `TEST_ENGINEER = \"Test Engineer\"`, `BACKEND_ENGINEER = \"Backend Engineer\"`, `FRONTEND_ENGINEER = \"Frontend Engineer\"`, `SHARED_FILE = \"shared.txt\"`.\n- `git(cwd: Path, *args: str) -> str`.\n- `make_repo(base: Path) -> Path`: a repository at `base / \"main\"` on `develop`, with one commit holding `shared.txt` = \"a\\nb\\nc\\n\".\n- `role_commits(main: Path, branch: str, start: str, commits: List[Tuple[str, Dict[str, str]]]) -> List[str]`: creates `branch` from `start` without changing the main checkout (through a temporary worktree it removes), makes one commit per (message, files), and returns the shas in order.\n- `write_contract(folder: Path, starting_commit: str, tasks: List[Dict[str, JsonValue]], required_checks: List[str], version: int = 1, state: str = \"Approved\") -> Path`.\n- `write_handoff(folder: Path, role: str, branch: str, starting_commit: str, commits: List[str], state: str = \"Accepted\", version: int = 1) -> Path`.\n- `integrate(main: Path, contract: Path, handoffs: List[Path]) -> subprocess.CompletedProcess[str]`: runs the command with a timeout of 120 s.\n- `read_json(path: Path) -> Dict[str, JsonValue]`.\n- `integration_record(main: Path) -> Dict[str, JsonValue]` and `conflict_record(main: Path) -> Dict[str, JsonValue]`: read `.git/erp/T9.01/team/integration.json` and `conflict.json`.\n- `worktree_paths(main: Path) -> List[str]`: from `git worktree list --porcelain`.\n- `three_roles(main: Path, folder: Path, required_checks: List[str]) -> Tuple[Path, List[Path], Dict[str, List[str]]]`: the Test Engineer T0 (adds `tests.txt`), the Backend Engineer T1 depending on T0 (two commits: `backend.txt`, then a second line to it), and the Frontend Engineer T3 depending on T1 (adds `frontend.txt`), each on its own branch from HEAD. It returns the contract, the handoffs listed Frontend, Test, Backend (on purpose out of order), and the shas per role.\n- `conflicting_roles(main: Path, folder: Path, required_checks: List[str]) -> Tuple[Path, List[Path], Dict[str, List[str]]]`: Test T0 adds `tests.txt`; Backend T1 (depends on T0) sets line 2 of `shared.txt` to `backend`; Frontend T3 (depends on T1) has two commits, first `frontend.txt` (applies cleanly), then line 2 of `shared.txt` set to `frontend` (conflicts).\n\nTESTS in `test_team_integration_clean.py`, one class `TestTeamIntegrationClean`, names written as sentences:\n- Criterion 4: the commits are applied in the order T0, T1, T3 on a branch whose parent chain starts at the starting commit. Check the messages from `git log --reverse start..branch`, and check `order` places 1 to 4.\n- Criteria 1 and 7: with checks `true`, exit 0, `result` is `candidate`, `candidate` is the branch head, every check has exit code 0, `integration.json` equals stdout, and every handoff file has state `Integrated`.\n- Flow 2a: two roles with no dependency (tasks T10 and T2, handoffs given T10 first) are applied T2 first.\n- Flow 1a: a commit added on `develop` after the starting commit is not on the integration branch, and the branch starts from the starting commit.\n- Flow 4a: a check `false` gives exit 1, `result` `rejected`, `rejected_candidate` equal to the head, and `candidate` null.\n- Criterion 8 and BR-F25-05: the `develop` sha and `git status --porcelain` of the main checkout are the same before and after, no branch but the integration branch changed, and no worktree is left besides the main one (TKT-27).\n- BR-F25-11: `events` holds `branch_created`, one `commit_applied` per pick with its place, `checks_run` and `candidate_recorded`.\n\nRules: AGENT.md \"Tests\" (no docstrings or banners needed, sentences as names, one class per file, no `|` in types, `typing` generics). No mock: use real git repositories in `tmp_path`.",
    "done_when": "`uv run ruff check tests/harness/team_integration` and `uv run ruff format --check tests/harness/team_integration` pass, and `uv run pytest tests/harness/team_integration/test_team_integration_clean.py --collect-only -q` collects every test (they fail until K05).",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: a conflicting pick goes back to the architect and needs a new approval",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/team_integration/test_team_integration_conflict.py"
    ],
    "brief": "Write the conflicting-path tests of the team integration of T1.13. These are tests only, written first: they fail until K05 lands.\n\nSpecifications applied:\n- UC-F25-33: docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md (error flows 3e and 3f, failed postcondition, criteria 2, 3 and 5)\n- BR-F25-26: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md (every row of its examples)\n- BR-F25-23: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-11: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md\n- E-F25-19 (lifecycle Approved to Draft on a conflict): docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md\n- E-F25-21: docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md\n- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md\n- Ticket: docs/tickets/T1.13/TICKET.md, criteria 2, 3, 5, 6 and 8.\n\nThe interface:\n- Command: `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --ticket <ID> --contract <file> --handoff <file>...`.\n- On a conflict, the command runs `git cherry-pick --abort` and stops, with exit 1. The branch `feature/team-<ID>-integration` keeps only the picks applied cleanly before.\n- The stdout JSON, also written to `<git common dir>/erp/<ID>/team/integration.json`, has `result` `conflict`. In its `order`, the conflicted entry has `result` `aborted` and the later entries `waiting`. `checks` is empty, `candidate` is null and `contract_state` is `Draft`.\n- `conflict` is `{files, roles, commits, sent_to: \"architect\"}`. Its roles and commits are those of the aborted commit and of the applied commits that changed those files. It is also written to `<git common dir>/erp/<ID>/team/conflict.json`.\n- The contract file's `state` becomes `Draft`, with its version unchanged.\n- `events` holds `pick_aborted` and `contract_back_to_draft`.\n- A contract that is not `Approved`, or a handoff whose `contract.version` differs from the contract's, is refused: exit 1, nothing changed.\n- On a re-run, when the branch exists, the commits recorded as applied must be the first commits of the new order, with the branch head on the last of them. They are kept, not picked again, and the integration continues after them.\n- Nothing is merged or pushed, and the base branch and the main checkout never change.\n\nImport from `tests.harness.team_integration.helpers`, which K01 writes in the same wave, exactly: `TICKET`, `BASE`, `INTEGRATION_BRANCH`, `BACKEND_ENGINEER`, `FRONTEND_ENGINEER`, `SHARED_FILE`, `git`, `make_repo`, `role_commits`, `write_contract`, `write_handoff`, `integrate`, `read_json`, `integration_record`, `conflict_record`, `worktree_paths`, and `conflicting_roles(main, folder, required_checks) -> Tuple[contract, handoffs, shas per role]`. In that scenario, Test T0 adds `tests.txt`, Backend T1 sets line 2 of `shared.txt` to `backend`, and Frontend T3 first adds `frontend.txt` (clean), then sets line 2 of `shared.txt` to `frontend` (conflicts). Do not write the helpers yourself. If one is missing or wrong when you check, report it in `blocked_by` (TKT-19).\n\nTESTS, one class `TestTeamIntegrationConflict`:\n- Criteria 2 and 5: exit 1. The branch head is the pick of Frontend's first commit, and its tree has no conflict marker (`git grep -n '<<<<<<<' <branch>` finds nothing). `git status --porcelain` of the main checkout is unchanged, no worktree is left, and `order` results are applied, applied, applied, aborted.\n- The conflict holds `files` == [`shared.txt`], the roles Backend and Frontend, both conflicting commits, and `sent_to` `architect`, in stdout and in `conflict.json`.\n- No check runs after a conflict: the check is a command that writes a file at an absolute path in `tmp_path`, and the file does not exist afterwards. `candidate` is null.\n- Criteria 3 and 6: the contract file is back to `Draft`. Running again with the same files is refused and the branch head does not move. A revised contract at version 2 in state `Proposed` is refused. Version 2 `Approved` with the version 1 handoffs is refused.\n- BR-F25-26, last example: once version 2 is `Approved`, with a new Frontend handoff whose second commit no longer touches `shared.txt` and every handoff at version 2, the integration exits 0. The earlier picks keep their shas (not picked again), and a candidate is recorded.\n- Criterion 8: the `develop` sha is the same after the conflict and after the re-run.\n- BR-F25-11: `events` holds `pick_aborted` with the conflict, and `contract_back_to_draft`.\n\nRules: AGENT.md \"Tests\". No mock: real git repositories in `tmp_path`.",
    "done_when": "`uv run ruff check tests/harness/team_integration/test_team_integration_conflict.py` and `uv run ruff format --check tests/harness/team_integration/test_team_integration_conflict.py` pass, and `uv run pytest tests/harness/team_integration/test_team_integration_conflict.py --collect-only -q` collects every test once K01's helpers are integrated (they fail until K05).",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: the integration refuses to start without its preconditions",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/team_integration/test_team_integration_refusals.py"
    ],
    "brief": "Write the precondition tests of the team integration of T1.13. These are tests only, written first: they fail until K05 lands.\n\nSpecifications applied:\n- UC-F25-33 (preconditions, error flow 1e): docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md\n- BR-F25-25: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md\n- BR-F25-23: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md\n- BR-F25-24: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md\n- E-F25-19 (tasks with no cycle): docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md\n- E-F25-21: docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md\n- Ticket: docs/tickets/T1.13/TICKET.md.\n\nThe interface: `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --ticket <ID> --contract <file> --handoff <file>...` refuses, with exit 1, a non-empty stderr and nothing created, when any of these holds:\n- the contract `state` is not `Approved`;\n- a role with tasks in the contract has no handoff;\n- a handoff's `state` is neither `Accepted` nor `Integrated`;\n- a handoff's `starting_commit` differs from the contract's;\n- a handoff's `contract.version` differs from the contract's `version`;\n- a handoff's role has no task in the contract;\n- the role dependencies form a cycle;\n- the starting commit does not exist.\n\n\"Nothing created\" means: no branch `feature/team-T9.01-integration`, no `.git/erp/T9.01/team/integration.json`, no worktree left, and the `develop` sha and the main checkout's `git status --porcelain` unchanged.\n\nImport from `tests.harness.team_integration.helpers`, which K01 writes in the same wave, exactly: `TICKET`, `BASE`, `INTEGRATION_BRANCH`, `TEST_ENGINEER`, `BACKEND_ENGINEER`, `FRONTEND_ENGINEER`, `git`, `make_repo`, `role_commits(main, branch, start, commits) -> List[str]`, `write_contract(folder, starting_commit, tasks, required_checks, version=1, state=\"Approved\") -> Path`, `write_handoff(folder, role, branch, starting_commit, commits, state=\"Accepted\", version=1) -> Path`, `integrate(main, contract, handoffs)`, `worktree_paths`. Do not write the helpers. If one is missing or wrong, report it in `blocked_by` (TKT-19).\n\nTESTS, one class `TestTeamIntegrationRefusals`:\n- Use `pytest.mark.parametrize` for the contract states `Draft`, `Proposed`, `Refused`, `Closed`, `Abandoned`, and for the handoff states `Submitted`, `Refused`, `Blocked`, `Abandoned`.\n- One test for each other case above: a missing handoff, another starting commit, another contract version, a role without a task, a cycle (Backend T1 depends on Frontend T2, which depends on T1), and an unknown starting commit (40 zeros).\n- Each case asserts the exit code, a non-empty stderr and \"nothing created\" through one shared private method of the class.\n\nRules: AGENT.md \"Tests\". No mock.",
    "done_when": "`uv run ruff check tests/harness/team_integration/test_team_integration_refusals.py` and `uv run ruff format --check tests/harness/team_integration/test_team_integration_refusals.py` pass, and `uv run pytest tests/harness/team_integration/test_team_integration_refusals.py --collect-only -q` collects every case once K01's helpers are integrated (they fail until K05).",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Test: the integrator's definition sends a team conflict back to the architect",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/wiring/test_agent_definitions.py"
    ],
    "brief": "Add one test to `TestAgentDefinitions` in `tests/harness/wiring/test_agent_definitions.py`: `test_the_integrator_sends_a_team_conflict_back_to_the_architect`. It reads `agent_body(agent_path(\"integrator\"))` and asserts that the body contains these three exact strings:\n- `ticket_tree.py integrate-team`\n- `goes back to the architect`\n- `never edits a file, chooses a side or merges`\n\nThe integrator is the release engineer of the agent team (the role mapping of T1.05). On a team integration, a conflicted pick is aborted and never resolved by it.\n\nSpecifications applied:\n- BR-F25-26: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md\n- UC-F25-33 (\"AI involvement\" and \"Permissions\"): docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md\n- E-F25-20: docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md\n\nChange nothing else in the file. Keep the existing tests and the import groups as they are. The test fails until K06 updates the agent definition.",
    "done_when": "`uv run ruff check tests/harness/wiring/test_agent_definitions.py` passes, and `uv run pytest tests/harness/wiring/test_agent_definitions.py -n 2` shows only the new test failing.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Team integration in dependency order: the module and the ticket_tree.py integrate-team command",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K02",
      "K03"
    ],
    "files": [
      ".claude/scripts/team/integration.py",
      ".claude/scripts/tickets/ticket_tree.py"
    ],
    "brief": "Implement the release engineer's integration of T1.13 in the harness. It is built on `ticket_tree.py integrate`: the same script and the same state folder, but a new subcommand. The existing `integrate` command, which serves today's TKT-5 waves, stays unchanged.\n\nSpecifications applied:\n- UC-F25-33: docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md\n- FL-F25-08: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md\n- BR-F25-26: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md\n- BR-F25-23: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md\n- BR-F25-25: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md\n- BR-F25-24: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- BR-F25-11: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md\n- E-F25-19: docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md\n- E-F25-20: docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md\n- E-F25-21: docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md\n- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md\n- DevOps: docs/technical/operations/devops.md\n- Rules: TKT-5, TKT-15, TKT-27 of .claude/rules/tickets.md\n\nFILES:\n- `.claude/scripts/team/integration.py` (new): every rule of the integration. Module-level functions with Google docstrings, in the style of `ticket_tree.py`. It must NOT import `ticket_tree`, because that import would be circular and give it a second `TicketTreeError` class. It holds its own small `git()` helper and its own `TeamIntegrationError(Exception)`, and exposes `integrate_team(top: Path, ticket: str, contract: Path, handoffs: List[Path]) -> Tuple[Dict[str, JsonData], int]`.\n- `.claude/scripts/tickets/ticket_tree.py`: add the `integrate-team` subcommand (`--ticket`, `--contract`, `--handoff` repeated and required) to `parser()` and `main()`. Put `.claude/scripts/team` on `sys.path` as `tickets.py` does for its groups. Catch `TeamIntegrationError` like `TicketTreeError` (`❌` on stderr, exit 1), and describe the command in `USAGE`.\n\nBEHAVIOUR. Make the tests of K01, K02 and K03 pass without changing them:\n1. Refuse before creating anything, with exit 1 and a reason on stderr, in any of these cases:\n   - the contract is not `Approved` (BR-F25-23);\n   - a role with tasks has no handoff, or a handoff is neither `Accepted` nor `Integrated` (BR-F25-25, flow 1e);\n   - a handoff's starting commit or `contract.version` differs from the contract's (BR-F25-24, BR-F25-23);\n   - a handoff's role has no task;\n   - the role dependencies form a cycle;\n   - the starting commit is unknown.\n2. Order the picks:\n   - Role A comes before role B when a task of B depends, directly or transitively, on a task of A.\n   - Roles that do not depend on each other follow their smallest task number, compared as numbers (flow 2a).\n   - Within a role, its handoff's commits go in the listed order.\n3. Create `feature/team-<ID>-integration` from the contract's starting commit, never from the base head (flow 1a). The name is GitFlow-compliant (TKT-15). If the branch exists, apply step 7 instead.\n4. Pick each commit with `git cherry-pick`, which keeps its author and message. The picks run in a temporary worktree beside the main checkout, `<parent>/.<repository>-erp-team/<ID>-<pid>`. Remove it in a `finally`, whatever happens, and run `git worktree prune` (TKT-27). Never pass `--no-verify`.\n5. On a failed pick:\n   - Read the unmerged files (`git diff --name-only --diff-filter=U`), then run `git cherry-pick --abort` and stop.\n   - Mark that entry `aborted` and the later ones `waiting`.\n   - Build the conflict `{files, roles, commits, sent_to: \"architect\"}`, with the aborted commit and the applied commits that changed those files.\n   - Write `<git common dir>/erp/<ID>/team/conflict.json`.\n   - Set the contract file's `state` to `Draft`, keeping every other field and the version (E-F25-19 lifecycle). The architect's revision raises the version, under T1.07.\n   - Run no check, and exit 1.\n6. After a clean last pick:\n   - Run every `required_checks` command once, through the shell, in the temporary worktree at the head, and record the exit codes in order (step 4).\n   - When all are 0, record the head as `candidate`, `result` `candidate`, exit 0. Otherwise record it as `rejected_candidate`, `result` `rejected`, exit 1 (flow 4a).\n   - Set `state` `Integrated` in each handoff file whose commits were all applied (E-F25-21 lifecycle).\n7. Re-run on an existing branch:\n   - The commits recorded as applied in `integration.json` must be the first commits of the new order, and the branch head must be the pick of the last of them. They are kept, not picked again, and the integration continues after them (BR-F25-26: commits applied before the conflict are reused).\n   - Otherwise refuse, with nothing changed.\n8. Write the result to stdout and to `<git common dir>/erp/<ID>/team/integration.json`. Its keys:\n   - `result`, `ticket`, `contract_version`, `branch`, `starting_commit`\n   - `order` [{place, role, source_commit, commit, message, result}], `checks` [{command, exit_code}]\n   - `candidate`, `rejected_candidate`, `conflict`, `contract_state`\n   - `events`, the BR-F25-11 audit: branch_created, commit_applied with its place, pick_aborted with its conflict, checks_run with the exit codes, candidate_recorded or candidate_rejected, contract_back_to_draft.\n9. Never merge, push, move the base branch or any branch but the integration branch, write a working file of the main checkout, or resolve a conflict (BR-F25-05, BR-F25-26).\n\nT1.07 and T1.10 are prerequisites, so read what they delivered in `.claude/` (the contract and handoff formats). If their field names differ from the interface above, keep the interface the tests fix, and report the difference as an assumption. Do not change their files. Harness Python: no `|` in types (`Optional`, `Union`, `List`), `from __future__ import annotations`, `encoding=\"utf-8\"`. Report each decision where an alternative existed, for example cherry-pick in a worktree against `git merge-tree` plumbing.",
    "done_when": "`uv run pytest tests/harness/team_integration -n 2`, `uv run pytest tests/harness/ticket_tree -n 2` and `uv run pytest tests/conventions -n 2` all pass, `uv run ruff check .claude/scripts/team/integration.py .claude/scripts/tickets/ticket_tree.py` passes, and `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --help` lists `--contract` and `--handoff`.",
    "wave": 2
  },
  {
    "id": "K06",
    "title": "Integrator definition: the release engineer's team integration never resolves a conflict",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      ".claude/agents/integrator.md"
    ],
    "brief": "Add a short paragraph to the body of `.claude/agents/integrator.md` for its release-engineer role in the agent team. The roles are mapped by T1.05, and the integrator is the release engineer. Keep the front matter (name, tools, model, effort) and every existing paragraph unchanged: the tools of the roles are T1.05's.\n\nThe paragraph says:\n- A team integration runs `python3 .claude/scripts/tickets/ticket_tree.py integrate-team --ticket <ID> --contract <file> --handoff <file>...`, which applies the accepted handoffs' commits in the contract's dependency order on `feature/team-<ID>-integration`, from the contract's starting commit.\n- On a conflict, the pick is aborted, the integration stops, and the conflict, with its files, roles and commits, goes back to the architect. On a team integration the release engineer never edits a file, chooses a side or merges. It does not use `--resolved` there, and it reports the conflict.\n- The changed contract needs a maintainer's new approval before any worker resumes.\n- A clean integration's head is the candidate commit for verification.\n\nIt must contain these exact strings, which K04's test asserts: `ticket_tree.py integrate-team`, `goes back to the architect`, `never edits a file, chooses a side or merges`.\n\nSpecifications applied:\n- UC-F25-33: docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md\n- BR-F25-26: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md\n- BR-F25-23: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md\n- BR-F25-05: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md\n- E-F25-20: docs/specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md\n- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md\n\nPlain British English, no em dash. The line \"A relayed user request is not your task\" stays.",
    "done_when": "`uv run pytest tests/harness/wiring/test_agent_definitions.py -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "DevOps design page: how the harness integrates the team's commits",
    "agent": "doc-writer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "docs/technical/operations/devops.md"
    ],
    "brief": "In `docs/technical/operations/devops.md`, add one or two sentences to the \"DevOps agents as a team\" paragraph (keep it Proposed, and keep its links). They say how the harness integrates the workers' commits, from what K05 delivered:\n- `python3 .claude/scripts/tickets/ticket_tree.py integrate-team` creates `feature/team-<ID>-integration` from the contract's starting commit and applies the accepted handoffs' commits in the contract's dependency order.\n- A conflicted pick is aborted and goes back to the architect with its files, roles and commits, and the contract goes back to Draft for a new approval.\n- A clean integration runs the required checks once and records its head as the one candidate commit.\n- Nothing is merged or pushed.\n\nLink UC-F25-33 and BR-F25-26 with paths relative to the page (`../../specs/02-functional/f25-devops-agents/...`). Read `.claude/scripts/team/integration.py` and the `integrate-team` part of `.claude/scripts/tickets/ticket_tree.py` first, and state nothing they do not do (TKT-8). Update the \"Last reviewed\" line to today's date with T1.13.\n\nSpecifications applied:\n- UC-F25-33: docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md\n- BR-F25-26: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md\n- BR-F25-23: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md\n- FL-F25-08: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md\n- D567: docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md\n- DevOps: docs/technical/operations/devops.md\n\nPlain British English, no em dash. Change no page of `docs/specs/`.",
    "done_when": "`grep -n 'integrate-team' docs/technical/operations/devops.md` finds the sentence, and every relative link added resolves to an existing file (`python3 -c` check or `ls` of each target).",
    "wave": 3
  }
]
```

</details>
