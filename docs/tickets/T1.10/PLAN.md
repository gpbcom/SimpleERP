# T1.10: Worker worktrees and committed handoffs, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [UC-F25-31](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)
- [E-F25-21](../../specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md)
- [UC-F25-32](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md)
- [DevOps](../../technical/operations/devops.md)
- [🔁 FL-F25-08 The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📏 BR-F25-24 One role, one worktree, one starting commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md)
- [📏 BR-F25-25 A handoff without its commits and checks is refused](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md)
- [📏 BR-F25-22 A contract gives each role its own files](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)
- [📜 D567 The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [🏗️ Development process](../../technical/delivery/development-process.md)
- [S-F25-31](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-31-agent-workers.md)
- [S-F25-32](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-32-worker-handoff.md)
- [BR-F25-08](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)
<!-- /ticket:specs -->

## Summary

T1.10 adds the agent team's worker worktrees and checked, committed handoffs to the harness in `.claude/scripts/team/`, using the git helpers of `ticket_tree.py` and changing nothing in that file. `worker_record.py` fixes the shared record formats (team record, worker marker, recorded checks, blockers, numbered handoffs) and the ownership lookup. `worker_contract.py` is the only reader of T1.07's approved contract. `worker_worktrees.py` creates one worktree and one `team/<ID>/<role>` branch per role with tasks, from the contract's starting commit. `worker_checks.py` records each check command with its exit code and commit. `worker_handoff.py` takes a worker's E-F25-21 handoff (submit), checks it against the branch, the recorded runs and the ownership (Accepted, Refused or Blocked, with the commits and the file and owner named), and lists the Accepted handoffs, the only ones integration may take. A PreToolUse hook, `.claude/hooks/guard_ownership.py`, refuses a write outside the role's files and records it as a blocker. `gitflow.py` lets `team/` branches commit locally and never be pushed. The hook is registered in `.claude/settings.json`, a new rule TKT-30 records the exception to TKT-5 and TKT-15 with its enforcers, and `docs/technical/` is updated. Wave 1 holds 8 test-writer tasks (one per behaviour). Wave 2 builds the record, the contract adapter and GitFlow. Wave 3 builds the worktrees, the hook, the check recorder and the handoff check. Wave 4 does the settings, the rules and the docs. No screen and no README of the layout is touched: `.claude/` is excluded from TKT-29 and `tests/` has no README.

## Assumptions

- The roadmap row and specifications give T1.10 no budget, so the ticket touches none.
- No screen: T1.10 changes only .claude; S-F25-31 and S-F25-32 are built by T1.34 (frontend/devops).
- The fix-test-first check of BR-F25-08 is not an acceptance criterion here; only file ownership refusal is, as the roadmap row states.
- The handoff format and storage are not settled by the specifications beyond E-F25-21's fields and its export as a file; left to the plan.
- The epic E1.2 has no own anchor on the phase page, so the epic link points at the epics table (#epics).
- Sprint dates and goal are taken from the phase page's sprint plan table.
- The format of T1.07's work contract was not known when this plan was written, because T1.07 had not been built. `worker_contract.py` is the only reader of it: it reuses T1.07's own loader and approval gate, and the K02 and K03 test fixtures write contracts in that format. If T1.07 ships no format that Python can read, those tasks report blocked rather than invent one.
- When the contract lists its required checks without a role, every role with tasks must run all of them. UC-F25-32 speaks of 'every required check of the role', and E-F25-19 lists required checks as one list of commands.
- The team record (`.git/erp/<ID>/team/team.json`) is the snapshot of the approved contract version, taken when the workers start, and the handoff check compares against it. A contract changed after approval falls to T1.07's gate (BR-F25-23).
- Handoffs, recorded check runs and refused writes are stored as JSON in the shared git directory, `.git/erp/<ID>/team/<role>/`, next to the existing pending patches of `ticket_tree.py`. E-F25-21 says the handoff is exported 'as a file with the run's evidence' and gives no format. Exporting it into the draft pull request's evidence is left to T1.15.
- Branch and worktree names follow the examples of E-F25-21: `team/<ID>/<role slug>` and `<main checkout name>-team/<ID>/<role slug>` beside the main checkout. Team branches commit locally and are never pushed, because integration (T1.13) is local and only the draft pull request (T1.15) reaches GitHub.
- Committed handoffs apply only to the agent team commands, the CI mode of D567 that T1.05 introduces. The local `/ticket-run` keeps the uncommitted hand-offs of TKT-5. A new rule, TKT-30, records the exception with its enforcers, and TKT-5 and TKT-15 point to it.
- Wiring these commands into the CI workflow and the role prompts is left to the CI mode of T1.05 and the workflow of T1.04. T1.10 delivers the commands, the hook and their tests.
- The PreToolUse hook cannot see writes made through Bash. Those are caught by the handoff check, which refuses a changed file the role does not own (acceptance criterion 5). The hook also refuses paths outside the worker's worktree. Outside team mode it never blocks.
- Any problem in a handoff refuses it. With no problem, a failed required check or any blocker makes it Blocked for the maintainer. A failed check with no blocker, or a write the hook refused that the handoff's blockers do not name, refuses it. BR-F25-25 says a summary may leave out what failed.
- A recorded check run counts only when it was made on the branch's last commit, so that exit codes are tied to the commits handed over.
- Exit codes of `worker_handoff.py check`: 0 when Accepted, 1 when Refused or Blocked, 2 for a usage error.
- The fix-test-first check of BR-F25-08 is left out, as the assumptions of TICKET.md say.
- Removing team worktrees and branches once their handoffs are integrated is left to T1.13. This ticket's tests make everything under pytest's `tmp_path` (TKT-27). The branch verdicts of `tickets.py branches` are not changed for `team/` branches. That is a possible follow-up.
- No README task is planned. TKT-29 leaves out `.claude/`, and neither `tests/` nor `tests/harness/` has a README.md. The new script names start with `worker_` so that they do not clash with files T1.07 may have put in `.claude/scripts/team/`.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K11](#k11) | 3 of 3 |
| 3 | [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) | 4 of 4 |
| 4 | [K16](#k16), [K17](#k17), [K18](#k18) | 3 of 3 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: the worker record formats and ownership lookup | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K02](#k02) Tests: the facts read from the approved work contract | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K03](#k03) Tests: one worktree and one branch per role from the starting commit | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K04](#k04) Tests: a write outside the role's files is refused and recorded as a blocker | 🧪 test-writer | none | [K13](#k13) |
| 1 | [K05](#k05) Tests: each check run recorded with its command, exit code and commit | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K06](#k06) Tests: the handoff check on commits, starting commit, worktree and branch | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K07](#k07) Tests: the handoff check on changed files, ownership, checks and blockers | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K08](#k08) Tests: team branches commit locally, are never pushed, and the ownership hook is registered | 🧪 test-writer | none | [K11](#k11), [K16](#k16) |
| 2 | [K09](#k09) The worker record: formats, paths and ownership lookup | 🐍 implementer | [K01](#k01) | [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) |
| 2 | [K10](#k10) The contract facts adapter over T1.07's approved contract | 🐍 implementer | [K02](#k02) | [K12](#k12) |
| 2 | [K11](#k11) GitFlow hooks: team branches commit locally and are never pushed | 🐍 implementer | [K08](#k08) | [K17](#k17), [K18](#k18) |
| 3 | [K12](#k12) Worker worktrees: one worktree and branch per role from the contract's starting commit | 🐍 implementer | [K03](#k03), [K09](#k09), [K10](#k10) | [K17](#k17), [K18](#k18) |
| 3 | [K13](#k13) Ownership hook: refuse a write outside the role's files and record the blocker | 🐍 implementer | [K04](#k04), [K09](#k09) | [K16](#k16), [K17](#k17), [K18](#k18) |
| 3 | [K14](#k14) Check recorder: each required check run with its command, exit code and commit | 🐍 implementer | [K05](#k05), [K09](#k09) | [K17](#k17), [K18](#k18) |
| 3 | [K15](#k15) Handoff submit and check: Accepted, Refused or Blocked against the branch, the runs and the ownership | 🐍 implementer | [K06](#k06), [K07](#k07), [K09](#k09) | [K17](#k17), [K18](#k18) |
| 4 | [K16](#k16) Register the ownership hook in the project settings | 🐍 implementer | [K08](#k08), [K13](#k13) | none |
| 4 | [K17](#k17) Rule TKT-30 and its enforcers, with the TKT-5 and TKT-15 exceptions | 🐍 implementer | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) | none |
| 4 | [K18](#k18) Design pages: the agent team's worktrees, recorded checks and handoff check | 📝 doc-writer | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: the worker record formats and ownership lookup"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: the facts read from the approved work contract"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: one worktree and one branch per role from the starting commit"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: a write outside the role's files is refused and recorded as a blocker"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: each check run recorded with its command, exit code and commit"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: the handoff check on commits, starting commit, worktree and branch"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: the handoff check on changed files, ownership, checks and blockers"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: team branches commit locally, are never pushed, and the ownership hook is registered"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>The worker record: formats, paths and ownership lookup"]:::implementer
    K10["K10 · 🐍 implementer<br/>The contract facts adapter over T1.07's approved contract"]:::implementer
    K11["K11 · 🐍 implementer<br/>GitFlow hooks: team branches commit locally and are never pushed"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K12["K12 · 🐍 implementer<br/>Worker worktrees: one worktree and branch per role from the contract's starting commit"]:::implementer
    K13["K13 · 🐍 implementer<br/>Ownership hook: refuse a write outside the role's files and record the blocker"]:::implementer
    K14["K14 · 🐍 implementer<br/>Check recorder: each required check run with its command, exit code and commit"]:::implementer
    K15["K15 · 🐍 implementer<br/>Handoff submit and check: Accepted, Refused or Blocked against the branch, the runs and the ownership"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K16["K16 · 🐍 implementer<br/>Register the ownership hook in the project settings"]:::implementer
    K17["K17 · 🐍 implementer<br/>Rule TKT-30 and its enforcers, with the TKT-5 and TKT-15 exceptions"]:::implementer
    K18["K18 · 📝 doc-writer<br/>Design pages: the agent team's worktrees, recorded checks and handoff check"]:::doc_writer
  end
  K01 --> K09
  K02 --> K10
  K08 --> K11
  K03 --> K12
  K09 --> K12
  K10 --> K12
  K04 --> K13
  K09 --> K13
  K05 --> K14
  K09 --> K14
  K06 --> K15
  K07 --> K15
  K09 --> K15
  K08 --> K16
  K13 --> K16
  K11 --> K17
  K12 --> K17
  K13 --> K17
  K14 --> K17
  K15 --> K17
  K11 --> K18
  K12 --> K18
  K13 --> K18
  K14 --> K18
  K15 --> K18
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: the worker record formats and ownership lookup

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/harness/worker_record/test_worker_record.py`
- `tests/harness/worker_record/helpers.py`

**Done when:** `uv run pytest tests/harness/worker_record -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_record.py` does not exist yet; `uv run ruff check tests/harness/worker_record` and `uv run ruff format --check tests/harness/worker_record` pass.

**Brief:**

Write the failing tests of `.claude/scripts/team/worker_record.py`, the module that fixes the formats every other part of T1.10 reads and writes. Specifications: BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md, UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.

Interface to test. Load the module by path with `importlib.util.spec_from_file_location` in `helpers.py`, since harness scripts are not packages. These are plain functions, in the style of `.claude/scripts/tickets/ticket_tree.py`:
- `role_slug(role)`: lower-case, each run of characters other than a-z and 0-9 becomes one '-', trimmed. 'Backend Engineer' gives 'backend-engineer'.
- `branch_name(ticket, role)` gives 'team/&lt;ID>/&lt;slug>'.
- `worktree_path(main, ticket, role)` gives `main.parent / f"{main.name}-team" / ticket / slug`.
- `team_dir(top, ticket)` gives '&lt;git common dir>/erp/&lt;ID>/team'.
- `role_dir(top, ticket, role)` gives '&lt;team dir>/&lt;slug>'.
- `save_team(top, ticket, record)` and `load_team(top, ticket)` write and read 'team.json'. Loading a missing or invalid file raises `TeamRecordError`.
- `owner_of(path, ownership)`: an entry ending with '/' owns every file under that folder, any other entry owns exactly that repository-relative path. It returns the role, or None.
- `write_marker(top, ticket, role)` and `read_marker(top)` write and read '&lt;worktree own git dir>/erp-team-role.json' = {"ticket", "role"}. `read_marker` returns None in a checkout without a marker.
- `append_entry(path, entry)` and `read_entries(path)` handle a JSON list file, created when missing. `read_entries` gives [] when the file is missing.

Cases: the slugs, the branch and the worktree path; exact-file and folder ownership; nested folders; an unowned path gives None; the team record round trip from the main checkout and from a linked worktree (both resolve the same common git dir); a missing record raises `TeamRecordError`; the marker is written in the worktree's own git dir, not the main checkout's; entries are appended in order.

Test rules: AGENT.md "Tests": one `TestWorkerRecord` class, test names written as sentences, real git repositories in `tmp_path` (copy the GIT_ENV pattern of tests/harness/ticket_tree/helpers.py into this folder's helpers.py), no `unittest.mock`, no `|` in any annotation, at most five Python files per folder. Everything is made under `tmp_path` (TKT-27).

### <a id="k02"></a>K02: Tests: the facts read from the approved work contract

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `tests/harness/worker_contract/test_worker_contract.py`
- `tests/harness/worker_contract/helpers.py`

**Done when:** `uv run pytest tests/harness/worker_contract -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_contract.py` does not exist yet; `uv run ruff check tests/harness/worker_contract` and `uv run ruff format --check tests/harness/worker_contract` pass.

**Brief:**

Write the failing tests of `.claude/scripts/team/worker_contract.py`, the only part of T1.10 that reads T1.07's work contract. Specifications: BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md. The contract fields are in docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md.

T1.07 (a prerequisite, merged before this ticket starts) delivered the contract, its file format, its loader and its approval gate. Read docs/tickets/T1.07/TICKET.md, its EXPLAIN.md, and its code and tests under `.claude/` and `tests/harness/`. Find them with grep for 'E-F25-19', 'file ownership' or 'starting commit'. In this folder's helpers.py, write a fixture contract in exactly that format.

Interface to test (load the module by path with importlib): `load_contract(path, top)` returns a dict with these keys:
- "path" (str) and "version" (int or None);
- "starting_commit": the full 40-hex sha, resolved with `git rev-parse --verify <value>^{commit}` in `top`;
- "ownership": {role: [paths]}, for every role;
- "tasks": {role: [task ids]}, for the roles with tasks only;
- "required_checks": {role: [command strings]}. When the contract lists its required checks without a role, every role with tasks gets all of them.

It raises `ContractFactsError` when:
- the file is unreadable;
- the contract is not Approved (use T1.07's own gate);
- the starting commit does not resolve.

Cases: an approved contract with three roles that have tasks and one role (Code Reviewer) without; an abbreviated starting commit resolved to its full sha; a Draft or Proposed contract refused; an unknown commit refused; per-role and contract-wide required checks.

Test rules: AGENT.md "Tests": one `TestWorkerContract` class, sentences as names, real git repositories in `tmp_path`, no mocks, no `|` unions. If T1.07 delivered no format that Python can read, report the task blocked and name what is missing (TKT-19). Do not invent a format.

### <a id="k03"></a>K03: Tests: one worktree and one branch per role from the starting commit

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `tests/harness/worker_worktrees/test_worker_worktrees.py`
- `tests/harness/worker_worktrees/helpers.py`

**Done when:** `uv run pytest tests/harness/worker_worktrees -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_worktrees.py` does not exist yet; `uv run ruff check tests/harness/worker_worktrees` and `uv run ruff format --check tests/harness/worker_worktrees` pass.

**Brief:**

Write the failing tests of `.claude/scripts/team/worker_worktrees.py`. They cover acceptance criterion 1 of docs/tickets/T1.10/TICKET.md and the examples of BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md. Also apply UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (main flow 1, alternative 1a), FL-F25-08 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md and D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.

Run the script as a subprocess, as tests/harness/ticket_tree/helpers.py runs ticket_tree.py. The command is `python3 .claude/scripts/team/worker_worktrees.py start --ticket T9.01 --contract <path>`, run from the main checkout. It prints JSON {"started": bool, "starting_commit", "workers": [{"role", "worktree", "branch"}], "skipped": [roles without tasks]}. A failure goes to stderr with exit code 1. `status --ticket T9.01` prints the team record.

Write the fixture contract in T1.07's format: read docs/tickets/T1.07/ and its code under `.claude/` to find it. The contract is approved, has a starting commit, and has three roles with tasks (Test Engineer, Backend Engineer, Frontend Engineer) and a Code Reviewer without tasks.

Formats, fixed by the plan:
- branch 'team/&lt;ID>/&lt;slug>', where the slug is the role lower-cased with each run of non-alphanumerics replaced by '-';
- worktree '&lt;main parent>/&lt;main name>-team/&lt;ID>/&lt;slug>';
- team record '&lt;git common dir>/erp/&lt;ID>/team/team.json' = {"ticket", "contract": {"path", "version"}, "starting_commit" (full sha), "ownership": {role: [paths]} for every role, "roles": {role: {"slug", "worktree", "branch", "tasks", "required_checks"}} for the roles with tasks, "created_at"};
- marker '&lt;worktree own git dir>/erp-team-role.json' = {"ticket", "role"}.

Cases:
- Three roles with tasks give three distinct worktrees and three distinct branches, each with HEAD equal to the contract's starting commit, even after the main checkout gained a newer commit (a worker from the latest head is not allowed).
- No two roles share a worktree or a branch.
- The Code Reviewer, which has no task, gets no worktree and is listed under skipped.
- team.json and each marker hold the values above.
- A second start keeps everything (started false, nothing recreated, TKT-23).
- A team record already written with another starting commit is refused with exit 1, and no worktree is added.
- An existing team/ branch at another commit is refused.
- A contract that is not Approved is refused, and no worktree or branch is made.

Test rules: AGENT.md "Tests": one `TestWorkerWorktrees` class, sentences as names, real repositories and worktrees under `tmp_path` (TKT-27), no mocks, no `|` unions.

### <a id="k04"></a>K04: Tests: a write outside the role's files is refused and recorded as a blocker

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `tests/harness/guard_ownership/test_guard_ownership.py`
- `tests/harness/guard_ownership/helpers.py`

**Done when:** `uv run pytest tests/harness/guard_ownership -n 2` collects the tests and each fails only because `.claude/hooks/guard_ownership.py` does not exist yet; `uv run ruff check tests/harness/guard_ownership` and `uv run ruff format --check tests/harness/guard_ownership` pass.

**Brief:**

Write the failing tests of the PreToolUse hook `.claude/hooks/guard_ownership.py`. They cover acceptance criterion 2 of docs/tickets/T1.10/TICKET.md, BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md and UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (main flow step 4, error flow 4e). Also apply D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.

Run the hook as a subprocess, with Claude Code's payload on stdin: {"tool_name": "Write", "tool_input": {"file_path": &lt;absolute path>}, "cwd": &lt;folder>}. Edit and MultiEdit use `file_path`, NotebookEdit uses `notebook_path`. The hook always exits 0. A refusal prints {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": &lt;text>}}, as `.claude/hooks/guard_git.py` does. An allowed write prints nothing.

In helpers.py, build a team worktree by hand with git, without the worktree script:
- a repository with a main checkout;
- a linked worktree on 'team/T9.01/backend-engineer';
- the marker '&lt;worktree own git dir>/erp-team-role.json' = {"ticket": "T9.01", "role": "Backend Engineer"};
- the team record '&lt;git common dir>/erp/T9.01/team/team.json' = {"ticket", "contract": {"path", "version"}, "starting_commit", "ownership": {role: [paths]}, "roles": {role: {"slug", "worktree", "branch", "tasks", "required_checks"}}, "created_at"}.

An ownership entry ending in '/' owns the folder, any other entry owns the exact path.

Cases:
- A write to a file the role owns, directly or under an owned folder, is allowed.
- A write to a file of another role is denied. The reason names the file and its owner, and one entry {"file", "tool", "owner", "at"} is appended to '&lt;git common dir>/erp/T9.01/team/backend-engineer/blockers.json'.
- A file no role owns is denied, with owner null.
- A path outside the worktree, such as the main checkout, is denied and recorded.
- Every tool name (Write, Edit, MultiEdit, NotebookEdit) is guarded.
- Outside a team worktree (a plain checkout, or a worker worktree without a marker), anything is allowed and nothing is written.
- A marker whose team record is missing or unreadable denies the write (fail closed in team mode).
- An empty or malformed payload outside team mode prints nothing.

Test rules: AGENT.md "Tests": one `TestGuardOwnership` class, sentences as names, everything under `tmp_path`, no mocks, no `|` unions.

### <a id="k05"></a>K05: Tests: each check run recorded with its command, exit code and commit

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `tests/harness/worker_checks/test_worker_checks.py`
- `tests/harness/worker_checks/helpers.py`

**Done when:** `uv run pytest tests/harness/worker_checks -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_checks.py` does not exist yet; `uv run ruff check tests/harness/worker_checks` and `uv run ruff format --check tests/harness/worker_checks` pass.

**Brief:**

Write the failing tests of `.claude/scripts/team/worker_checks.py`, which records the check runs that the handoff check later compares with the handoff. Specifications: UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (main flow step 5, audit events: each check run with its exit code), UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md (main flow step 2, the recorded check runs), BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md, E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md.

Commands to test, run as subprocesses in a team worktree:
- `python3 .claude/scripts/team/worker_checks.py run --ticket T9.01 --command "<command string>"` runs the command through the shell at the worktree root. Its output passes through unchanged, and the script exits with the command's own exit code. It appends {"command": the string verbatim, "exit_code": int, "commit": full sha of HEAD, "at": ISO 8601 UTC} to '&lt;git common dir>/erp/T9.01/team/&lt;role slug>/checks.json'.
- `list --ticket T9.01` prints {"role", "checks": [...]}.

The role comes from the marker '&lt;worktree own git dir>/erp-team-role.json' = {"ticket", "role"}. The slug is the role lower-cased with each run of non-alphanumerics replaced by '-'. In helpers.py, build the team worktree by hand with git: a worktree on 'team/T9.01/backend-engineer' and the marker for 'Backend Engineer'.

Cases:
- A passing command records exit code 0.
- A failing command (`exit 3`) records 3 and the script exits 3.
- The commit recorded is HEAD at the time of the run, and moves after a new commit.
- Runs are appended in order.
- Outside a team worktree, the script exits 1 with a message on stderr and records nothing.
- A run for another ticket than the marker's is refused.

Test rules: AGENT.md "Tests": one `TestWorkerChecks` class, sentences as names, everything under `tmp_path`, no mocks, no `|` unions.

### <a id="k06"></a>K06: Tests: the handoff check on commits, starting commit, worktree and branch

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `tests/harness/worker_handoff/test_worker_handoff_commits.py`
- `tests/harness/worker_handoff/test_worker_handoff_accepted.py`
- `tests/harness/worker_handoff/helpers.py`

**Done when:** `uv run pytest tests/harness/worker_handoff -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_handoff.py` does not exist yet; `uv run ruff check tests/harness/worker_handoff` and `uv run ruff format --check tests/harness/worker_handoff` pass.

**Brief:**

Write the failing tests of `.claude/scripts/team/worker_handoff.py` for the commit facts. They cover acceptance criteria 3, 6 and 7 of docs/tickets/T1.10/TICKET.md. Specifications: BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md, BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md (error flows 1e and 2e, alternative 6a), E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.

Commands to test, run as subprocesses:
- `python3 .claude/scripts/team/worker_handoff.py submit --ticket T9.01 --file <handoff.json>` stores the worker's handoff as '&lt;git common dir>/erp/T9.01/team/&lt;slug>/handoffs/&lt;nn>.json' (01, 02, ...; earlier ones are kept). It adds "number", "handed_over_at" and "state": "Submitted", and prints {"role", "number", "state"}.
- `check --ticket T9.01 --role "<role>"` checks the latest submission. It writes back and prints "state" (Accepted, Refused or Blocked), "reason" (one sentence per problem, empty when Accepted), "problems" (list) and "checked_at". It exits 0 when Accepted and 1 when Refused or Blocked.
- `accepted --ticket T9.01` prints {"accepted": [{"role", "number", "commits"}]}: the only handoffs integration may take.

The handoff the worker writes is {"contract": {"path", "version"}, "role", "worktree", "branch", "starting_commit", "commits": [shas oldest first], "changed_files": [paths], "checks": [{"command", "exit_code"}], "blockers": [text]}.

In helpers.py, build by hand with git:
- a repository and its starting commit;
- a worktree on 'team/T9.01/backend-engineer' with 3 commits that change only owned files;
- the team record '&lt;git common dir>/erp/T9.01/team/team.json' = {"ticket", "contract", "starting_commit", "ownership": {role: [paths]} for three roles, "roles": {role: {"slug", "worktree", "branch", "tasks", "required_checks"}}, "created_at"};
- the recorded runs '&lt;team>/backend-engineer/checks.json' = [{"command", "exit_code": 0, "commit": branch tip, "at"}] for each required check;
- a builder for a complete, correct handoff.

Cases:
- AC3: a handoff that lists 2 commits while the branch holds 3 after the starting commit is Refused, and the reason names the missing sha.
- A listed commit not on the branch is Refused and named.
- Commits listed out of order are Refused.
- AC6: a handoff whose starting commit differs from the record's is Refused, and `accepted` does not list it.
- A worktree or a branch that is not the role's is Refused.
- A role without tasks in the record is Refused.
- An unresolvable sha is Refused and named.
- AC7: a complete handoff with every required check at exit code 0 is Accepted, exits 0, and `accepted` lists it with its commits.
- A refused handoff followed by a corrected one is Accepted, and both submissions stay on disk.

Test rules: AGENT.md "Tests": one `Test<Subject>` class per file, sentences as names, everything under `tmp_path`, no mocks, no `|` unions.

### <a id="k07"></a>K07: Tests: the handoff check on changed files, ownership, checks and blockers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `tests/harness/worker_handoff_evidence/test_worker_handoff_files.py`
- `tests/harness/worker_handoff_evidence/test_worker_handoff_checks.py`
- `tests/harness/worker_handoff_evidence/helpers.py`

**Done when:** `uv run pytest tests/harness/worker_handoff_evidence -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_handoff.py` does not exist yet; `uv run ruff check tests/harness/worker_handoff_evidence` and `uv run ruff format --check tests/harness/worker_handoff_evidence` pass.

**Brief:**

Write the failing tests of `.claude/scripts/team/worker_handoff.py` for the file, check and blocker facts. They cover acceptance criteria 4 and 5 of docs/tickets/T1.10/TICKET.md. Specifications: BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md (examples table), BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md (error flows 3e and 3f, alternative 1a), E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md (blockers are required when a check fails), D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.

The commands and formats are fixed by the plan:
- `python3 .claude/scripts/team/worker_handoff.py submit --ticket T9.01 --file <handoff.json>` stores '&lt;git common dir>/erp/T9.01/team/&lt;slug>/handoffs/&lt;nn>.json' with "state": "Submitted".
- `check --ticket T9.01 --role "<role>"` prints and writes back "state" (Accepted, Refused or Blocked), "reason" (one sentence per problem), "problems" and "checked_at". It exits 0 only when Accepted.
- The worker's handoff is {"contract": {"path", "version"}, "role", "worktree", "branch", "starting_commit", "commits", "changed_files", "checks": [{"command", "exit_code"}], "blockers": [text]}.
- The team record '&lt;team>/team.json' = {"ticket", "contract", "starting_commit", "ownership": {role: [paths]}, "roles": {role: {"slug", "worktree", "branch", "tasks", "required_checks"}}, "created_at"}. An ownership entry ending in '/' owns the folder.
- Recorded runs '&lt;team>/&lt;slug>/checks.json' = [{"command", "exit_code", "commit", "at"}].
- Recorded refused writes '&lt;team>/&lt;slug>/blockers.json' = [{"file", "tool", "owner", "at"}].

In this folder's helpers.py, build them by hand with git, as in a team worktree on 'team/T9.01/backend-engineer' from the starting commit.

Cases:
- AC5: a commit that changes a file the Frontend Engineer owns is Refused, and the reason names the file and 'Frontend Engineer'.
- A changed file no role owns is Refused.
- changed_files that differ from `git diff --name-only <start> <tip>` are Refused, naming the missing or extra file.
- AC4: a required check listed without exit_code is Refused.
- A required check missing from the handoff is Refused.
- A listed exit code that differs from the latest recorded run of that command is Refused.
- A required check with no recorded run is Refused.
- A recorded run made on an older commit than the branch tip is Refused.
- A required check at exit code 1 with a blocker is Blocked, not Accepted.
- A required check at exit code 1 without a blocker is Refused.
- A refused write recorded in blockers.json but not named in any of the handoff's blockers is Refused.
- The same refused write named in a blocker makes the handoff Blocked.
- A handoff with every file owned and every check at 0 and no blocker is Accepted.

Test rules: AGENT.md "Tests": one `Test<Subject>` class per file, sentences as names, everything under `tmp_path`, no mocks, no `|` unions.

### <a id="k08"></a>K08: Tests: team branches commit locally, are never pushed, and the ownership hook is registered

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `tests/harness/gitflow/test_gitflow.py`
- `tests/harness/gitflow/test_guard_hook.py`
- `tests/harness/wiring/test_harness_settings.py`

**Done when:** `uv run pytest tests/harness/gitflow/test_gitflow.py tests/harness/wiring/test_harness_settings.py -n 2` shows the new tests failing (team branches refused by pre-commit, hook not registered) and every existing test passing; `uv run pytest tests/harness/gitflow/test_guard_hook.py -n 2` runs; `uv run ruff check` and `uv run ruff format --check` pass on the three files.

**Brief:**

Add failing tests to three existing files for the GitFlow side and the wiring of T1.10. Specifications: BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md (each role commits on its own branch), UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (postcondition: each worker has committed on its own branch; main flow step 4: a write outside the role's files is refused by the tool), BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md, the hooks table of docs/technical/delivery/development-process.md. Rules: TKT-5 and TKT-15 of .claude/rules/tickets.md.

1. tests/harness/gitflow/test_gitflow.py, in its existing class and with its helpers:
   - a commit on 'team/T9.01/backend-engineer' passes `gitflow.py pre-commit`;
   - a push of a 'team/T9.01/backend-engineer' ref is refused by `pre-push`, with a reason saying team branches stay local;
   - a branch 'team/whatever' that does not match 'team/&lt;ticket ID>/&lt;slug>' is still refused as outside GitFlow;
   - the existing worker and GitFlow tests keep passing.
2. tests/harness/gitflow/test_guard_hook.py: `.claude/hooks/guard_git.py` does not refuse `git commit -m x` run in a folder on a team/ branch. This guards a behaviour that already holds, so it may pass now.
3. tests/harness/wiring/test_harness_settings.py: a PreToolUse entry whose matcher fully matches each of Edit, Write, MultiEdit and NotebookEdit runs a command containing "$CLAUDE_PROJECT_DIR" and '.claude/hooks/guard_ownership.py', with an integer timeout.

Do not change or remove existing tests. Follow AGENT.md "Tests": sentences as names, no mocks, no `|` unions.

### <a id="k09"></a>K09: The worker record: formats, paths and ownership lookup

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/team/worker_record.py`

**Done when:** `uv run pytest tests/harness/worker_record -n 2` passes; `uv run ruff check .claude/scripts/team/worker_record.py` and `uv run ruff format --check .claude/scripts/team/worker_record.py` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Create `.claude/scripts/team/worker_record.py`, the module that fixes the formats every part of T1.10 shares. Make the tests of tests/harness/worker_record/ pass without changing them. Specifications: BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md, the DevOps design page docs/technical/operations/devops.md.

Functions:
- `role_slug(role)`: lower-case, each run of characters other than a-z and 0-9 becomes one '-', trimmed.
- `branch_name(ticket, role)` gives 'team/&lt;ID>/&lt;slug>'.
- `worktree_path(main, ticket, role)` gives '&lt;main parent>/&lt;main name>-team/&lt;ID>/&lt;slug>'.
- `team_dir(top, ticket)` gives '&lt;git common dir>/erp/&lt;ID>/team'.
- `role_dir(top, ticket, role)` gives '&lt;team dir>/&lt;slug>'.
- `save_team(top, ticket, record)` and `load_team(top, ticket)` write and read 'team.json'. Loading raises `TeamRecordError` when the file is missing or invalid.
- `owner_of(path, ownership)`: an entry ending in '/' owns the folder, any other entry owns the exact path. It returns the role or None.
- `write_marker(top, ticket, role)` and `read_marker(top)` write and read '&lt;worktree own git dir>/erp-team-role.json' = {"ticket", "role"}.
- `append_entry(path, entry)` appends to a JSON list file under an `fcntl` lock. `read_entries(path)` reads it.
- Path helpers for the role folder's files: `checks.json`, `blockers.json` and `handoffs/`.

Team record shape: {"ticket", "contract": {"path", "version"}, "starting_commit", "ownership": {role: [paths]}, "roles": {role: {"slug", "worktree", "branch", "tasks", "required_checks"}}, "created_at"}.

Use the git helpers of `.claude/scripts/tickets/ticket_tree.py` (`git`, `git_dir`, `common_dir`, `state_dir`). Import it with `sys.path.insert` of its folder, as check_plan.py imports check_ticket. Do not change ticket_tree.py.

Style: the harness style of ticket_tree.py (module constants, functions with a one-line docstring, one error class). Use `typing` generics and never a `|` union (tests/conventions scans every Python file). Write files with encoding utf-8. Messages in British English full sentences, no em dashes.

### <a id="k10"></a>K10: The contract facts adapter over T1.07's approved contract

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/team/worker_contract.py`

**Done when:** `uv run pytest tests/harness/worker_contract -n 2` passes; `uv run ruff check .claude/scripts/team/worker_contract.py` and `uv run ruff format --check .claude/scripts/team/worker_contract.py` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Create `.claude/scripts/team/worker_contract.py`, the only reader of T1.07's work contract in T1.10. Make the tests of tests/harness/worker_contract/ pass without changing them. Specifications: BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (preconditions), D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md. The contract fields are in docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md.

`load_contract(path, top)` returns {"path", "version", "starting_commit" (full sha via `git rev-parse --verify <value>^{commit}` in top), "ownership": {role: [paths]} for every role, "tasks": {role: [ids]} for the roles with tasks, "required_checks": {role: [commands]}}. When the contract's checks carry no role, each role with tasks gets them all.

It raises `ContractFactsError` when the file is unreadable, when the contract is not Approved, or when the commit does not resolve.

Reuse T1.07's own loader and approval gate (find them under `.claude/` from docs/tickets/T1.07/EXPLAIN.md) rather than parse the contract a second time. Import by path with `sys.path.insert`, and do not change T1.07's files. If they cannot be imported, report blocked (TKT-19).

Style: harness style of `.claude/scripts/tickets/ticket_tree.py`, `typing` generics, no `|` union, British English messages, no em dashes.

### <a id="k11"></a>K11: GitFlow hooks: team branches commit locally and are never pushed

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K08](#k08) | [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/github/gitflow.py`

**Done when:** `uv run pytest tests/harness/gitflow -n 2` passes; `uv run ruff check .claude/scripts/github/gitflow.py` and `uv run ruff format --check .claude/scripts/github/gitflow.py` pass.

**Brief:**

Change `.claude/scripts/github/gitflow.py`, the script behind the git hooks of `.githooks/`, so that a role's branch 'team/&lt;ticket ID>/&lt;slug>' (pattern `^team/T\d+\.\d{2}/[a-z0-9]+(?:-[a-z0-9]+)*$`) may commit, as BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md and UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md require (each worker commits on its own branch). It is refused by `pre-push` with the reason that team branches stay local until the release engineer integrates them (D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md; integration is T1.13). Any other 'team/' name stays refused as outside GitFlow. `worktree-*` branches keep never committing (TKT-5), and nothing else changes. Update the module docstring's branch list. Make the new tests of tests/harness/gitflow/test_gitflow.py pass without changing them. Style: keep the file's style, no `|` union, British English, no em dashes.

### <a id="k12"></a>K12: Worker worktrees: one worktree and branch per role from the contract's starting commit

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K09](#k09), [K10](#k10) | [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/team/worker_worktrees.py`

**Done when:** `uv run pytest tests/harness/worker_worktrees -n 2` passes; `uv run ruff check .claude/scripts/team/worker_worktrees.py` and `uv run ruff format --check .claude/scripts/team/worker_worktrees.py` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Create `.claude/scripts/team/worker_worktrees.py`. Make the tests of tests/harness/worker_worktrees/ pass without changing them. It applies BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md and UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (main flow 1, alternative 1a, audit: each worktree and branch with its starting commit). Also apply FL-F25-08 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md and the DevOps design page docs/technical/operations/devops.md.

`start --ticket <ID> --contract <path>`, run from the main checkout or any folder of the repository:
1. Read the facts with `worker_contract.load_contract`. A contract that is not Approved, or a starting commit that does not resolve, is refused.
2. Refuse a team record already written with another starting commit.
3. For each role with tasks, create the worktree at `worker_record.worktree_path` on a new branch `worker_record.branch_name`, at the starting commit: `git worktree add -b <branch> <path> <sha>`. Never use the latest head.
4. Refuse an existing branch at another commit, or two roles that would share a slug.
5. Write each worker's marker. Turn the Git LFS filter off in each worker's own config, as `ticket_tree.py start` does, by reusing `skip_lfs` of `.claude/scripts/tickets/ticket_tree.py`. Do not change ticket_tree.py.
6. Write the team record with `worker_record.save_team`: ownership of every role, and the roles with tasks with their slug, worktree, branch, tasks and required checks.
7. Print JSON {"started", "starting_commit", "workers": [{"role", "worktree", "branch"}], "skipped"}.

A second run with the same contract keeps everything and reports started false (TKT-23). A role without a task gets no worktree. `status --ticket <ID>` prints the record. Failures go to stderr with exit 1. A start that fails part-way removes the worktrees and branches it created in that run (TKT-27).

Style: harness style of ticket_tree.py, argparse allowed (the harness keeps command lines), `typing` generics, no `|` union, British English messages, no em dashes.

### <a id="k13"></a>K13: Ownership hook: refuse a write outside the role's files and record the blocker

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K09](#k09) | [K16](#k16), [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `.claude/hooks/guard_ownership.py`

**Done when:** `uv run pytest tests/harness/guard_ownership -n 2` passes; `uv run ruff check .claude/hooks/guard_ownership.py` and `uv run ruff format --check .claude/hooks/guard_ownership.py` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Create the PreToolUse hook `.claude/hooks/guard_ownership.py`. Make the tests of tests/harness/guard_ownership/ pass without changing them. It applies BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md and UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (step 4 and error flow 4e: a write outside the role's files is refused by the tool and recorded as a blocker; audit: each write refused). Also apply D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.

It reads Claude Code's payload on stdin: `tool_name`, `tool_input.file_path` (or `notebook_path` for NotebookEdit), and `cwd`. It finds the git top of the target's folder (else of cwd) and reads the worker marker with `worker_record.read_marker`. Import `.claude/scripts/team/worker_record.py` by path, relative to the hook's own file.

Without a marker, it prints nothing and exits 0, whatever goes wrong: outside team mode it never blocks.

With a marker:
- It loads the team record. A missing or unreadable record denies the write.
- It denies a path outside the worker's worktree, or a path the role does not own (`worker_record.owner_of`).
- The output is the PreToolUse JSON {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": ...}}, as `.claude/hooks/guard_git.py` prints it. The reason names the file and its owner, or says that no role owns it.
- It appends {"file", "tool", "owner", "at"} to the role's `blockers.json` with `worker_record.append_entry`.

It always exits 0. Registering it in .claude/settings.json is another task.

Style: harness style of the other hooks, `typing` generics, no `|` union, British English, no em dashes.

### <a id="k14"></a>K14: Check recorder: each required check run with its command, exit code and commit

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K09](#k09) | [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/team/worker_checks.py`

**Done when:** `uv run pytest tests/harness/worker_checks -n 2` passes; `uv run ruff check .claude/scripts/team/worker_checks.py` and `uv run ruff format --check .claude/scripts/team/worker_checks.py` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Create `.claude/scripts/team/worker_checks.py`. Make the tests of tests/harness/worker_checks/ pass without changing them. It applies UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (step 5; audit: each check run with its exit code), UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md (step 2: the recorded check runs), BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md and E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md.

`run --ticket <ID> --command "<string>"`, run in a team worktree:
- It reads the role from `worker_record.read_marker`. Without a marker, or with a marker of another ticket, it exits 1 with a message on stderr.
- It runs the string through the shell at the worktree root, with its output inherited.
- It appends {"command": verbatim, "exit_code", "commit": full sha of HEAD, "at": ISO 8601 UTC} to the role's `checks.json` with `worker_record.append_entry`.
- It exits with the command's exit code, failed runs recorded too.

`list --ticket <ID>` prints {"role", "checks"}.

Import worker_record by path. Style: harness style of `.claude/scripts/tickets/ticket_tree.py`, `typing` generics, no `|` union, British English, no em dashes.

### <a id="k15"></a>K15: Handoff submit and check: Accepted, Refused or Blocked against the branch, the runs and the ownership

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K06](#k06), [K07](#k07), [K09](#k09) | [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/team/worker_handoff.py`

**Done when:** `uv run pytest tests/harness/worker_handoff tests/harness/worker_handoff_evidence -n 2` passes; `uv run ruff check .claude/scripts/team/worker_handoff.py` and `uv run ruff format --check .claude/scripts/team/worker_handoff.py` pass; `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Create `.claude/scripts/team/worker_handoff.py`, the deterministic handoff check. Make the tests of tests/harness/worker_handoff/ and tests/harness/worker_handoff_evidence/ pass without changing them. It applies:
- BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md;
- BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md;
- BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md;
- UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md (main flow 1 to 3 and 5, alternatives 1a and 6a, error flows 1e, 2e, 3e, 3f);
- E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md (fields and lifecycle);
- D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.

Commands:
- `submit --ticket <ID> --file <path>`: validates that the file is a JSON object with the E-F25-21 fields {"contract", "role", "worktree", "branch", "starting_commit", "commits", "changed_files", "checks", "blockers"}. It stores the handoff as the role's next `handoffs/<nn>.json`, keeping the earlier ones, adds "number", "handed_over_at" and "state": "Submitted", and prints {"role", "number", "state"}.
- `check --ticket <ID> --role <role>`: checks the latest submission against the team record (`worker_record.load_team`), the branch and the recorded runs. It collects every problem, each as one sentence naming the commit, file, owner or command:
  - role without tasks;
  - worktree, branch or contract not the record's;
  - starting commit not the record's;
  - any sha that does not resolve (`git rev-parse --verify <v>^{commit}`);
  - commits not exactly `git rev-list --reverse <start>..<branch>`: missing, extra and order;
  - changed_files not exactly `git diff --name-only <start> <tip>`;
  - a changed file owned by another role (name it and the owner) or by no role;
  - a required check of the role missing, with no integer exit_code, without a recorded run, whose latest recorded run is on another commit than the tip, or whose listed exit code differs from that run;
  - a required check that failed with no blocker;
  - a refused write of `blockers.json` that no handoff blocker names.

  Any problem gives Refused. With no problem, a failed required check or any blocker gives Blocked. Otherwise the handoff is Accepted. It writes back "state", "reason" (the sentences joined, empty when Accepted), "problems" and "checked_at", prints them, and exits 0 only when Accepted.
- `accepted --ticket <ID>`: prints {"accepted": [{"role", "number", "commits"}]}, the latest handoff of each role when it is Accepted. Integration (T1.13) takes only these, so nothing of a refused handoff is integrated.

The fix-test-first check of BR-F25-08 is out of scope (TICKET.md assumptions). Import worker_record by path. Style: harness style of `.claude/scripts/tickets/ticket_tree.py`, `typing` generics, no `|` union, British English, no em dashes.

### <a id="k16"></a>K16: Register the ownership hook in the project settings

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K08](#k08), [K13](#k13) | none |

**Files** (only this task may change them in its wave):

- `.claude/settings.json`

**Done when:** `uv run pytest tests/harness/wiring/test_harness_settings.py -n 2` passes and `python3 -c "import json; json.load(open('.claude/settings.json', encoding='utf-8'))"` exits 0.

**Brief:**

Register `.claude/hooks/guard_ownership.py` in `.claude/settings.json`, so that a worker's write outside its role's files is refused by the tool, as BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md and UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (step 4) require. Add a second PreToolUse entry, beside the Bash one: {"matcher": "Edit|Write|MultiEdit|NotebookEdit", "hooks": [{"type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/guard_ownership.py", "timeout": 10}]}. Change nothing else. Keep the file's four-space JSON indentation. Make the new test of tests/harness/wiring/test_harness_settings.py pass without changing it. The hook already exists (K13), so the entry never points at a missing script.

### <a id="k17"></a>K17: Rule TKT-30 and its enforcers, with the TKT-5 and TKT-15 exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) | none |

**Files** (only this task may change them in its wave):

- `.claude/rules/tickets.md`
- `.claude/rules/enforcement.json`
- `.claude/skills/ticket/SKILL.md`

**Done when:** `uv run pytest tests/harness/wiring -n 2` passes (test_enforcement.py included), and `grep -n 'tkt-30' .claude/rules/tickets.md` finds the summary row and the heading.

**Brief:**

Record T1.10's harness behaviour as a rule, as `.claude/rules/tickets.md` requires for any new harness behaviour ("the fix, a test that fails without it, and the rule, with its enforcers", TKT-22). Specifications: BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md, BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md, UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md, E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.

1. In .claude/rules/tickets.md:
   - add rule TKT-30, the next free ID, at the end: a summary row in the ID table and a section with **Rule**, **Why** and **Check**, in the file's style. Content: the agent team (the CI mode of D567) works in one worktree and one local 'team/&lt;ID>/&lt;role>' branch per role with tasks, from the approved contract's starting commit (`.claude/scripts/team/worker_worktrees.py`); a write outside the role's files is refused and recorded as a blocker (`.claude/hooks/guard_ownership.py`); each check run is recorded with its command, exit code and commit (`worker_checks.py`); the worker commits on its branch and submits an E-F25-21 handoff, which `worker_handoff.py check` accepts, refuses or blocks against the branch, the recorded runs and the ownership; only Accepted handoffs are listed for integration; team branches are never pushed (`gitflow.py`).
   - In TKT-5 and TKT-15, add one sentence each pointing to TKT-30 as the one place where workers commit, on local team/ branches. Change nothing else.
2. In .claude/rules/enforcement.json, add the "TKT-30" entry listing each script, the hook and the tests of tests/harness/worker_record/, worker_contract/, worker_worktrees/, guard_ownership/, worker_checks/, worker_handoff/, worker_handoff_evidence/ and the new gitflow tests, each with what it checks. Every path must exist.
3. In .claude/skills/ticket/SKILL.md, add the team scripts and the hook to its scripts and hooks tables, in their style.

British English, no em dashes.

### <a id="k18"></a>K18: Design pages: the agent team's worktrees, recorded checks and handoff check

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/delivery/development-process.md`
- `docs/technical/operations/devops.md`

**Done when:** Every relative link added in the two pages opens an existing file; `grep -n 'guard_ownership' docs/technical/delivery/development-process.md` finds the hooks row; `grep -n 'worker_handoff' docs/technical/operations/devops.md` finds the new sentence.

**Brief:**

Update two design pages of `docs/technical/` for what T1.10 delivers. The specifications of `docs/specs/` are read-only. Apply UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md, UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md, BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md, E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md, FL-F25-08 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.

1. docs/technical/delivery/development-process.md:
   - add a short section 'Agent team (CI mode)': one worktree and local `team/<ID>/<role>` branch per role from the contract's starting commit (`.claude/scripts/team/worker_worktrees.py`), check runs recorded (`worker_checks.py`), the handoff submitted and checked (`worker_handoff.py`, Accepted, Refused or Blocked), and only Accepted handoffs listed for integration (T1.13). Say that the local `/ticket-run` keeps its uncommitted hand-offs (TKT-5) and that TKT-30 holds the rule;
   - add a row to the Hooks table: PreToolUse (Edit, Write, MultiEdit, NotebookEdit), `.claude/hooks/guard_ownership.py`, refuses a team worker's write outside its role's files and records it as a blocker;
   - in the git hooks row, say that team/ branches commit locally and are never pushed;
   - update 'TKT-1 to TKT-26' to the current last rule ID;
   - update 'Last reviewed'.
2. docs/technical/operations/devops.md: after the paragraph on the agent team, add one or two sentences linking the harness side: the scripts of `.claude/scripts/team/` and the hook.

Read the delivered files before writing, and state only what they do (TKT-8). Every relative link must resolve. British English, no em dashes.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: the worker record formats and ownership lookup",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/worker_record/test_worker_record.py",
      "tests/harness/worker_record/helpers.py"
    ],
    "brief": "Write the failing tests of `.claude/scripts/team/worker_record.py`, the module that fixes the formats every other part of T1.10 reads and writes. Specifications: BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md, UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.\n\nInterface to test. Load the module by path with `importlib.util.spec_from_file_location` in `helpers.py`, since harness scripts are not packages. These are plain functions, in the style of `.claude/scripts/tickets/ticket_tree.py`:\n- `role_slug(role)`: lower-case, each run of characters other than a-z and 0-9 becomes one '-', trimmed. 'Backend Engineer' gives 'backend-engineer'.\n- `branch_name(ticket, role)` gives 'team/<ID>/<slug>'.\n- `worktree_path(main, ticket, role)` gives `main.parent / f\"{main.name}-team\" / ticket / slug`.\n- `team_dir(top, ticket)` gives '<git common dir>/erp/<ID>/team'.\n- `role_dir(top, ticket, role)` gives '<team dir>/<slug>'.\n- `save_team(top, ticket, record)` and `load_team(top, ticket)` write and read 'team.json'. Loading a missing or invalid file raises `TeamRecordError`.\n- `owner_of(path, ownership)`: an entry ending with '/' owns every file under that folder, any other entry owns exactly that repository-relative path. It returns the role, or None.\n- `write_marker(top, ticket, role)` and `read_marker(top)` write and read '<worktree own git dir>/erp-team-role.json' = {\"ticket\", \"role\"}. `read_marker` returns None in a checkout without a marker.\n- `append_entry(path, entry)` and `read_entries(path)` handle a JSON list file, created when missing. `read_entries` gives [] when the file is missing.\n\nCases: the slugs, the branch and the worktree path; exact-file and folder ownership; nested folders; an unowned path gives None; the team record round trip from the main checkout and from a linked worktree (both resolve the same common git dir); a missing record raises `TeamRecordError`; the marker is written in the worktree's own git dir, not the main checkout's; entries are appended in order.\n\nTest rules: AGENT.md \"Tests\": one `TestWorkerRecord` class, test names written as sentences, real git repositories in `tmp_path` (copy the GIT_ENV pattern of tests/harness/ticket_tree/helpers.py into this folder's helpers.py), no `unittest.mock`, no `|` in any annotation, at most five Python files per folder. Everything is made under `tmp_path` (TKT-27).",
    "done_when": "`uv run pytest tests/harness/worker_record -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_record.py` does not exist yet; `uv run ruff check tests/harness/worker_record` and `uv run ruff format --check tests/harness/worker_record` pass.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: the facts read from the approved work contract",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/worker_contract/test_worker_contract.py",
      "tests/harness/worker_contract/helpers.py"
    ],
    "brief": "Write the failing tests of `.claude/scripts/team/worker_contract.py`, the only part of T1.10 that reads T1.07's work contract. Specifications: BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md. The contract fields are in docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md.\n\nT1.07 (a prerequisite, merged before this ticket starts) delivered the contract, its file format, its loader and its approval gate. Read docs/tickets/T1.07/TICKET.md, its EXPLAIN.md, and its code and tests under `.claude/` and `tests/harness/`. Find them with grep for 'E-F25-19', 'file ownership' or 'starting commit'. In this folder's helpers.py, write a fixture contract in exactly that format.\n\nInterface to test (load the module by path with importlib): `load_contract(path, top)` returns a dict with these keys:\n- \"path\" (str) and \"version\" (int or None);\n- \"starting_commit\": the full 40-hex sha, resolved with `git rev-parse --verify <value>^{commit}` in `top`;\n- \"ownership\": {role: [paths]}, for every role;\n- \"tasks\": {role: [task ids]}, for the roles with tasks only;\n- \"required_checks\": {role: [command strings]}. When the contract lists its required checks without a role, every role with tasks gets all of them.\n\nIt raises `ContractFactsError` when:\n- the file is unreadable;\n- the contract is not Approved (use T1.07's own gate);\n- the starting commit does not resolve.\n\nCases: an approved contract with three roles that have tasks and one role (Code Reviewer) without; an abbreviated starting commit resolved to its full sha; a Draft or Proposed contract refused; an unknown commit refused; per-role and contract-wide required checks.\n\nTest rules: AGENT.md \"Tests\": one `TestWorkerContract` class, sentences as names, real git repositories in `tmp_path`, no mocks, no `|` unions. If T1.07 delivered no format that Python can read, report the task blocked and name what is missing (TKT-19). Do not invent a format.",
    "done_when": "`uv run pytest tests/harness/worker_contract -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_contract.py` does not exist yet; `uv run ruff check tests/harness/worker_contract` and `uv run ruff format --check tests/harness/worker_contract` pass.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: one worktree and one branch per role from the starting commit",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/worker_worktrees/test_worker_worktrees.py",
      "tests/harness/worker_worktrees/helpers.py"
    ],
    "brief": "Write the failing tests of `.claude/scripts/team/worker_worktrees.py`. They cover acceptance criterion 1 of docs/tickets/T1.10/TICKET.md and the examples of BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md. Also apply UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (main flow 1, alternative 1a), FL-F25-08 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md and D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.\n\nRun the script as a subprocess, as tests/harness/ticket_tree/helpers.py runs ticket_tree.py. The command is `python3 .claude/scripts/team/worker_worktrees.py start --ticket T9.01 --contract <path>`, run from the main checkout. It prints JSON {\"started\": bool, \"starting_commit\", \"workers\": [{\"role\", \"worktree\", \"branch\"}], \"skipped\": [roles without tasks]}. A failure goes to stderr with exit code 1. `status --ticket T9.01` prints the team record.\n\nWrite the fixture contract in T1.07's format: read docs/tickets/T1.07/ and its code under `.claude/` to find it. The contract is approved, has a starting commit, and has three roles with tasks (Test Engineer, Backend Engineer, Frontend Engineer) and a Code Reviewer without tasks.\n\nFormats, fixed by the plan:\n- branch 'team/<ID>/<slug>', where the slug is the role lower-cased with each run of non-alphanumerics replaced by '-';\n- worktree '<main parent>/<main name>-team/<ID>/<slug>';\n- team record '<git common dir>/erp/<ID>/team/team.json' = {\"ticket\", \"contract\": {\"path\", \"version\"}, \"starting_commit\" (full sha), \"ownership\": {role: [paths]} for every role, \"roles\": {role: {\"slug\", \"worktree\", \"branch\", \"tasks\", \"required_checks\"}} for the roles with tasks, \"created_at\"};\n- marker '<worktree own git dir>/erp-team-role.json' = {\"ticket\", \"role\"}.\n\nCases:\n- Three roles with tasks give three distinct worktrees and three distinct branches, each with HEAD equal to the contract's starting commit, even after the main checkout gained a newer commit (a worker from the latest head is not allowed).\n- No two roles share a worktree or a branch.\n- The Code Reviewer, which has no task, gets no worktree and is listed under skipped.\n- team.json and each marker hold the values above.\n- A second start keeps everything (started false, nothing recreated, TKT-23).\n- A team record already written with another starting commit is refused with exit 1, and no worktree is added.\n- An existing team/ branch at another commit is refused.\n- A contract that is not Approved is refused, and no worktree or branch is made.\n\nTest rules: AGENT.md \"Tests\": one `TestWorkerWorktrees` class, sentences as names, real repositories and worktrees under `tmp_path` (TKT-27), no mocks, no `|` unions.",
    "done_when": "`uv run pytest tests/harness/worker_worktrees -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_worktrees.py` does not exist yet; `uv run ruff check tests/harness/worker_worktrees` and `uv run ruff format --check tests/harness/worker_worktrees` pass.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: a write outside the role's files is refused and recorded as a blocker",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/guard_ownership/test_guard_ownership.py",
      "tests/harness/guard_ownership/helpers.py"
    ],
    "brief": "Write the failing tests of the PreToolUse hook `.claude/hooks/guard_ownership.py`. They cover acceptance criterion 2 of docs/tickets/T1.10/TICKET.md, BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md and UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (main flow step 4, error flow 4e). Also apply D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.\n\nRun the hook as a subprocess, with Claude Code's payload on stdin: {\"tool_name\": \"Write\", \"tool_input\": {\"file_path\": <absolute path>}, \"cwd\": <folder>}. Edit and MultiEdit use `file_path`, NotebookEdit uses `notebook_path`. The hook always exits 0. A refusal prints {\"hookSpecificOutput\": {\"hookEventName\": \"PreToolUse\", \"permissionDecision\": \"deny\", \"permissionDecisionReason\": <text>}}, as `.claude/hooks/guard_git.py` does. An allowed write prints nothing.\n\nIn helpers.py, build a team worktree by hand with git, without the worktree script:\n- a repository with a main checkout;\n- a linked worktree on 'team/T9.01/backend-engineer';\n- the marker '<worktree own git dir>/erp-team-role.json' = {\"ticket\": \"T9.01\", \"role\": \"Backend Engineer\"};\n- the team record '<git common dir>/erp/T9.01/team/team.json' = {\"ticket\", \"contract\": {\"path\", \"version\"}, \"starting_commit\", \"ownership\": {role: [paths]}, \"roles\": {role: {\"slug\", \"worktree\", \"branch\", \"tasks\", \"required_checks\"}}, \"created_at\"}.\n\nAn ownership entry ending in '/' owns the folder, any other entry owns the exact path.\n\nCases:\n- A write to a file the role owns, directly or under an owned folder, is allowed.\n- A write to a file of another role is denied. The reason names the file and its owner, and one entry {\"file\", \"tool\", \"owner\", \"at\"} is appended to '<git common dir>/erp/T9.01/team/backend-engineer/blockers.json'.\n- A file no role owns is denied, with owner null.\n- A path outside the worktree, such as the main checkout, is denied and recorded.\n- Every tool name (Write, Edit, MultiEdit, NotebookEdit) is guarded.\n- Outside a team worktree (a plain checkout, or a worker worktree without a marker), anything is allowed and nothing is written.\n- A marker whose team record is missing or unreadable denies the write (fail closed in team mode).\n- An empty or malformed payload outside team mode prints nothing.\n\nTest rules: AGENT.md \"Tests\": one `TestGuardOwnership` class, sentences as names, everything under `tmp_path`, no mocks, no `|` unions.",
    "done_when": "`uv run pytest tests/harness/guard_ownership -n 2` collects the tests and each fails only because `.claude/hooks/guard_ownership.py` does not exist yet; `uv run ruff check tests/harness/guard_ownership` and `uv run ruff format --check tests/harness/guard_ownership` pass.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: each check run recorded with its command, exit code and commit",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/worker_checks/test_worker_checks.py",
      "tests/harness/worker_checks/helpers.py"
    ],
    "brief": "Write the failing tests of `.claude/scripts/team/worker_checks.py`, which records the check runs that the handoff check later compares with the handoff. Specifications: UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (main flow step 5, audit events: each check run with its exit code), UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md (main flow step 2, the recorded check runs), BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md, E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md.\n\nCommands to test, run as subprocesses in a team worktree:\n- `python3 .claude/scripts/team/worker_checks.py run --ticket T9.01 --command \"<command string>\"` runs the command through the shell at the worktree root. Its output passes through unchanged, and the script exits with the command's own exit code. It appends {\"command\": the string verbatim, \"exit_code\": int, \"commit\": full sha of HEAD, \"at\": ISO 8601 UTC} to '<git common dir>/erp/T9.01/team/<role slug>/checks.json'.\n- `list --ticket T9.01` prints {\"role\", \"checks\": [...]}.\n\nThe role comes from the marker '<worktree own git dir>/erp-team-role.json' = {\"ticket\", \"role\"}. The slug is the role lower-cased with each run of non-alphanumerics replaced by '-'. In helpers.py, build the team worktree by hand with git: a worktree on 'team/T9.01/backend-engineer' and the marker for 'Backend Engineer'.\n\nCases:\n- A passing command records exit code 0.\n- A failing command (`exit 3`) records 3 and the script exits 3.\n- The commit recorded is HEAD at the time of the run, and moves after a new commit.\n- Runs are appended in order.\n- Outside a team worktree, the script exits 1 with a message on stderr and records nothing.\n- A run for another ticket than the marker's is refused.\n\nTest rules: AGENT.md \"Tests\": one `TestWorkerChecks` class, sentences as names, everything under `tmp_path`, no mocks, no `|` unions.",
    "done_when": "`uv run pytest tests/harness/worker_checks -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_checks.py` does not exist yet; `uv run ruff check tests/harness/worker_checks` and `uv run ruff format --check tests/harness/worker_checks` pass.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: the handoff check on commits, starting commit, worktree and branch",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/worker_handoff/test_worker_handoff_commits.py",
      "tests/harness/worker_handoff/test_worker_handoff_accepted.py",
      "tests/harness/worker_handoff/helpers.py"
    ],
    "brief": "Write the failing tests of `.claude/scripts/team/worker_handoff.py` for the commit facts. They cover acceptance criteria 3, 6 and 7 of docs/tickets/T1.10/TICKET.md. Specifications: BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md, BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md (error flows 1e and 2e, alternative 6a), E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.\n\nCommands to test, run as subprocesses:\n- `python3 .claude/scripts/team/worker_handoff.py submit --ticket T9.01 --file <handoff.json>` stores the worker's handoff as '<git common dir>/erp/T9.01/team/<slug>/handoffs/<nn>.json' (01, 02, ...; earlier ones are kept). It adds \"number\", \"handed_over_at\" and \"state\": \"Submitted\", and prints {\"role\", \"number\", \"state\"}.\n- `check --ticket T9.01 --role \"<role>\"` checks the latest submission. It writes back and prints \"state\" (Accepted, Refused or Blocked), \"reason\" (one sentence per problem, empty when Accepted), \"problems\" (list) and \"checked_at\". It exits 0 when Accepted and 1 when Refused or Blocked.\n- `accepted --ticket T9.01` prints {\"accepted\": [{\"role\", \"number\", \"commits\"}]}: the only handoffs integration may take.\n\nThe handoff the worker writes is {\"contract\": {\"path\", \"version\"}, \"role\", \"worktree\", \"branch\", \"starting_commit\", \"commits\": [shas oldest first], \"changed_files\": [paths], \"checks\": [{\"command\", \"exit_code\"}], \"blockers\": [text]}.\n\nIn helpers.py, build by hand with git:\n- a repository and its starting commit;\n- a worktree on 'team/T9.01/backend-engineer' with 3 commits that change only owned files;\n- the team record '<git common dir>/erp/T9.01/team/team.json' = {\"ticket\", \"contract\", \"starting_commit\", \"ownership\": {role: [paths]} for three roles, \"roles\": {role: {\"slug\", \"worktree\", \"branch\", \"tasks\", \"required_checks\"}}, \"created_at\"};\n- the recorded runs '<team>/backend-engineer/checks.json' = [{\"command\", \"exit_code\": 0, \"commit\": branch tip, \"at\"}] for each required check;\n- a builder for a complete, correct handoff.\n\nCases:\n- AC3: a handoff that lists 2 commits while the branch holds 3 after the starting commit is Refused, and the reason names the missing sha.\n- A listed commit not on the branch is Refused and named.\n- Commits listed out of order are Refused.\n- AC6: a handoff whose starting commit differs from the record's is Refused, and `accepted` does not list it.\n- A worktree or a branch that is not the role's is Refused.\n- A role without tasks in the record is Refused.\n- An unresolvable sha is Refused and named.\n- AC7: a complete handoff with every required check at exit code 0 is Accepted, exits 0, and `accepted` lists it with its commits.\n- A refused handoff followed by a corrected one is Accepted, and both submissions stay on disk.\n\nTest rules: AGENT.md \"Tests\": one `Test<Subject>` class per file, sentences as names, everything under `tmp_path`, no mocks, no `|` unions.",
    "done_when": "`uv run pytest tests/harness/worker_handoff -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_handoff.py` does not exist yet; `uv run ruff check tests/harness/worker_handoff` and `uv run ruff format --check tests/harness/worker_handoff` pass.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: the handoff check on changed files, ownership, checks and blockers",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/worker_handoff_evidence/test_worker_handoff_files.py",
      "tests/harness/worker_handoff_evidence/test_worker_handoff_checks.py",
      "tests/harness/worker_handoff_evidence/helpers.py"
    ],
    "brief": "Write the failing tests of `.claude/scripts/team/worker_handoff.py` for the file, check and blocker facts. They cover acceptance criteria 4 and 5 of docs/tickets/T1.10/TICKET.md. Specifications: BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md (examples table), BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md (error flows 3e and 3f, alternative 1a), E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md (blockers are required when a check fails), D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.\n\nThe commands and formats are fixed by the plan:\n- `python3 .claude/scripts/team/worker_handoff.py submit --ticket T9.01 --file <handoff.json>` stores '<git common dir>/erp/T9.01/team/<slug>/handoffs/<nn>.json' with \"state\": \"Submitted\".\n- `check --ticket T9.01 --role \"<role>\"` prints and writes back \"state\" (Accepted, Refused or Blocked), \"reason\" (one sentence per problem), \"problems\" and \"checked_at\". It exits 0 only when Accepted.\n- The worker's handoff is {\"contract\": {\"path\", \"version\"}, \"role\", \"worktree\", \"branch\", \"starting_commit\", \"commits\", \"changed_files\", \"checks\": [{\"command\", \"exit_code\"}], \"blockers\": [text]}.\n- The team record '<team>/team.json' = {\"ticket\", \"contract\", \"starting_commit\", \"ownership\": {role: [paths]}, \"roles\": {role: {\"slug\", \"worktree\", \"branch\", \"tasks\", \"required_checks\"}}, \"created_at\"}. An ownership entry ending in '/' owns the folder.\n- Recorded runs '<team>/<slug>/checks.json' = [{\"command\", \"exit_code\", \"commit\", \"at\"}].\n- Recorded refused writes '<team>/<slug>/blockers.json' = [{\"file\", \"tool\", \"owner\", \"at\"}].\n\nIn this folder's helpers.py, build them by hand with git, as in a team worktree on 'team/T9.01/backend-engineer' from the starting commit.\n\nCases:\n- AC5: a commit that changes a file the Frontend Engineer owns is Refused, and the reason names the file and 'Frontend Engineer'.\n- A changed file no role owns is Refused.\n- changed_files that differ from `git diff --name-only <start> <tip>` are Refused, naming the missing or extra file.\n- AC4: a required check listed without exit_code is Refused.\n- A required check missing from the handoff is Refused.\n- A listed exit code that differs from the latest recorded run of that command is Refused.\n- A required check with no recorded run is Refused.\n- A recorded run made on an older commit than the branch tip is Refused.\n- A required check at exit code 1 with a blocker is Blocked, not Accepted.\n- A required check at exit code 1 without a blocker is Refused.\n- A refused write recorded in blockers.json but not named in any of the handoff's blockers is Refused.\n- The same refused write named in a blocker makes the handoff Blocked.\n- A handoff with every file owned and every check at 0 and no blocker is Accepted.\n\nTest rules: AGENT.md \"Tests\": one `Test<Subject>` class per file, sentences as names, everything under `tmp_path`, no mocks, no `|` unions.",
    "done_when": "`uv run pytest tests/harness/worker_handoff_evidence -n 2` collects the tests and each fails only because `.claude/scripts/team/worker_handoff.py` does not exist yet; `uv run ruff check tests/harness/worker_handoff_evidence` and `uv run ruff format --check tests/harness/worker_handoff_evidence` pass.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: team branches commit locally, are never pushed, and the ownership hook is registered",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/gitflow/test_gitflow.py",
      "tests/harness/gitflow/test_guard_hook.py",
      "tests/harness/wiring/test_harness_settings.py"
    ],
    "brief": "Add failing tests to three existing files for the GitFlow side and the wiring of T1.10. Specifications: BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md (each role commits on its own branch), UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (postcondition: each worker has committed on its own branch; main flow step 4: a write outside the role's files is refused by the tool), BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md, the hooks table of docs/technical/delivery/development-process.md. Rules: TKT-5 and TKT-15 of .claude/rules/tickets.md.\n\n1. tests/harness/gitflow/test_gitflow.py, in its existing class and with its helpers:\n   - a commit on 'team/T9.01/backend-engineer' passes `gitflow.py pre-commit`;\n   - a push of a 'team/T9.01/backend-engineer' ref is refused by `pre-push`, with a reason saying team branches stay local;\n   - a branch 'team/whatever' that does not match 'team/<ticket ID>/<slug>' is still refused as outside GitFlow;\n   - the existing worker and GitFlow tests keep passing.\n2. tests/harness/gitflow/test_guard_hook.py: `.claude/hooks/guard_git.py` does not refuse `git commit -m x` run in a folder on a team/ branch. This guards a behaviour that already holds, so it may pass now.\n3. tests/harness/wiring/test_harness_settings.py: a PreToolUse entry whose matcher fully matches each of Edit, Write, MultiEdit and NotebookEdit runs a command containing \"$CLAUDE_PROJECT_DIR\" and '.claude/hooks/guard_ownership.py', with an integer timeout.\n\nDo not change or remove existing tests. Follow AGENT.md \"Tests\": sentences as names, no mocks, no `|` unions.",
    "done_when": "`uv run pytest tests/harness/gitflow/test_gitflow.py tests/harness/wiring/test_harness_settings.py -n 2` shows the new tests failing (team branches refused by pre-commit, hook not registered) and every existing test passing; `uv run pytest tests/harness/gitflow/test_guard_hook.py -n 2` runs; `uv run ruff check` and `uv run ruff format --check` pass on the three files.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "The worker record: formats, paths and ownership lookup",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      ".claude/scripts/team/worker_record.py"
    ],
    "brief": "Create `.claude/scripts/team/worker_record.py`, the module that fixes the formats every part of T1.10 shares. Make the tests of tests/harness/worker_record/ pass without changing them. Specifications: BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md, the DevOps design page docs/technical/operations/devops.md.\n\nFunctions:\n- `role_slug(role)`: lower-case, each run of characters other than a-z and 0-9 becomes one '-', trimmed.\n- `branch_name(ticket, role)` gives 'team/<ID>/<slug>'.\n- `worktree_path(main, ticket, role)` gives '<main parent>/<main name>-team/<ID>/<slug>'.\n- `team_dir(top, ticket)` gives '<git common dir>/erp/<ID>/team'.\n- `role_dir(top, ticket, role)` gives '<team dir>/<slug>'.\n- `save_team(top, ticket, record)` and `load_team(top, ticket)` write and read 'team.json'. Loading raises `TeamRecordError` when the file is missing or invalid.\n- `owner_of(path, ownership)`: an entry ending in '/' owns the folder, any other entry owns the exact path. It returns the role or None.\n- `write_marker(top, ticket, role)` and `read_marker(top)` write and read '<worktree own git dir>/erp-team-role.json' = {\"ticket\", \"role\"}.\n- `append_entry(path, entry)` appends to a JSON list file under an `fcntl` lock. `read_entries(path)` reads it.\n- Path helpers for the role folder's files: `checks.json`, `blockers.json` and `handoffs/`.\n\nTeam record shape: {\"ticket\", \"contract\": {\"path\", \"version\"}, \"starting_commit\", \"ownership\": {role: [paths]}, \"roles\": {role: {\"slug\", \"worktree\", \"branch\", \"tasks\", \"required_checks\"}}, \"created_at\"}.\n\nUse the git helpers of `.claude/scripts/tickets/ticket_tree.py` (`git`, `git_dir`, `common_dir`, `state_dir`). Import it with `sys.path.insert` of its folder, as check_plan.py imports check_ticket. Do not change ticket_tree.py.\n\nStyle: the harness style of ticket_tree.py (module constants, functions with a one-line docstring, one error class). Use `typing` generics and never a `|` union (tests/conventions scans every Python file). Write files with encoding utf-8. Messages in British English full sentences, no em dashes.",
    "done_when": "`uv run pytest tests/harness/worker_record -n 2` passes; `uv run ruff check .claude/scripts/team/worker_record.py` and `uv run ruff format --check .claude/scripts/team/worker_record.py` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "The contract facts adapter over T1.07's approved contract",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      ".claude/scripts/team/worker_contract.py"
    ],
    "brief": "Create `.claude/scripts/team/worker_contract.py`, the only reader of T1.07's work contract in T1.10. Make the tests of tests/harness/worker_contract/ pass without changing them. Specifications: BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (preconditions), D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md. The contract fields are in docs/specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md.\n\n`load_contract(path, top)` returns {\"path\", \"version\", \"starting_commit\" (full sha via `git rev-parse --verify <value>^{commit}` in top), \"ownership\": {role: [paths]} for every role, \"tasks\": {role: [ids]} for the roles with tasks, \"required_checks\": {role: [commands]}}. When the contract's checks carry no role, each role with tasks gets them all.\n\nIt raises `ContractFactsError` when the file is unreadable, when the contract is not Approved, or when the commit does not resolve.\n\nReuse T1.07's own loader and approval gate (find them under `.claude/` from docs/tickets/T1.07/EXPLAIN.md) rather than parse the contract a second time. Import by path with `sys.path.insert`, and do not change T1.07's files. If they cannot be imported, report blocked (TKT-19).\n\nStyle: harness style of `.claude/scripts/tickets/ticket_tree.py`, `typing` generics, no `|` union, British English messages, no em dashes.",
    "done_when": "`uv run pytest tests/harness/worker_contract -n 2` passes; `uv run ruff check .claude/scripts/team/worker_contract.py` and `uv run ruff format --check .claude/scripts/team/worker_contract.py` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "GitFlow hooks: team branches commit locally and are never pushed",
    "agent": "implementer",
    "depends_on": [
      "K08"
    ],
    "files": [
      ".claude/scripts/github/gitflow.py"
    ],
    "brief": "Change `.claude/scripts/github/gitflow.py`, the script behind the git hooks of `.githooks/`, so that a role's branch 'team/<ticket ID>/<slug>' (pattern `^team/T\\d+\\.\\d{2}/[a-z0-9]+(?:-[a-z0-9]+)*$`) may commit, as BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md and UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md require (each worker commits on its own branch). It is refused by `pre-push` with the reason that team branches stay local until the release engineer integrates them (D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md; integration is T1.13). Any other 'team/' name stays refused as outside GitFlow. `worktree-*` branches keep never committing (TKT-5), and nothing else changes. Update the module docstring's branch list. Make the new tests of tests/harness/gitflow/test_gitflow.py pass without changing them. Style: keep the file's style, no `|` union, British English, no em dashes.",
    "done_when": "`uv run pytest tests/harness/gitflow -n 2` passes; `uv run ruff check .claude/scripts/github/gitflow.py` and `uv run ruff format --check .claude/scripts/github/gitflow.py` pass.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Worker worktrees: one worktree and branch per role from the contract's starting commit",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K09",
      "K10"
    ],
    "files": [
      ".claude/scripts/team/worker_worktrees.py"
    ],
    "brief": "Create `.claude/scripts/team/worker_worktrees.py`. Make the tests of tests/harness/worker_worktrees/ pass without changing them. It applies BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md and UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (main flow 1, alternative 1a, audit: each worktree and branch with its starting commit). Also apply FL-F25-08 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md and the DevOps design page docs/technical/operations/devops.md.\n\n`start --ticket <ID> --contract <path>`, run from the main checkout or any folder of the repository:\n1. Read the facts with `worker_contract.load_contract`. A contract that is not Approved, or a starting commit that does not resolve, is refused.\n2. Refuse a team record already written with another starting commit.\n3. For each role with tasks, create the worktree at `worker_record.worktree_path` on a new branch `worker_record.branch_name`, at the starting commit: `git worktree add -b <branch> <path> <sha>`. Never use the latest head.\n4. Refuse an existing branch at another commit, or two roles that would share a slug.\n5. Write each worker's marker. Turn the Git LFS filter off in each worker's own config, as `ticket_tree.py start` does, by reusing `skip_lfs` of `.claude/scripts/tickets/ticket_tree.py`. Do not change ticket_tree.py.\n6. Write the team record with `worker_record.save_team`: ownership of every role, and the roles with tasks with their slug, worktree, branch, tasks and required checks.\n7. Print JSON {\"started\", \"starting_commit\", \"workers\": [{\"role\", \"worktree\", \"branch\"}], \"skipped\"}.\n\nA second run with the same contract keeps everything and reports started false (TKT-23). A role without a task gets no worktree. `status --ticket <ID>` prints the record. Failures go to stderr with exit 1. A start that fails part-way removes the worktrees and branches it created in that run (TKT-27).\n\nStyle: harness style of ticket_tree.py, argparse allowed (the harness keeps command lines), `typing` generics, no `|` union, British English messages, no em dashes.",
    "done_when": "`uv run pytest tests/harness/worker_worktrees -n 2` passes; `uv run ruff check .claude/scripts/team/worker_worktrees.py` and `uv run ruff format --check .claude/scripts/team/worker_worktrees.py` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Ownership hook: refuse a write outside the role's files and record the blocker",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K09"
    ],
    "files": [
      ".claude/hooks/guard_ownership.py"
    ],
    "brief": "Create the PreToolUse hook `.claude/hooks/guard_ownership.py`. Make the tests of tests/harness/guard_ownership/ pass without changing them. It applies BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md and UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (step 4 and error flow 4e: a write outside the role's files is refused by the tool and recorded as a blocker; audit: each write refused). Also apply D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.\n\nIt reads Claude Code's payload on stdin: `tool_name`, `tool_input.file_path` (or `notebook_path` for NotebookEdit), and `cwd`. It finds the git top of the target's folder (else of cwd) and reads the worker marker with `worker_record.read_marker`. Import `.claude/scripts/team/worker_record.py` by path, relative to the hook's own file.\n\nWithout a marker, it prints nothing and exits 0, whatever goes wrong: outside team mode it never blocks.\n\nWith a marker:\n- It loads the team record. A missing or unreadable record denies the write.\n- It denies a path outside the worker's worktree, or a path the role does not own (`worker_record.owner_of`).\n- The output is the PreToolUse JSON {\"hookSpecificOutput\": {\"hookEventName\": \"PreToolUse\", \"permissionDecision\": \"deny\", \"permissionDecisionReason\": ...}}, as `.claude/hooks/guard_git.py` prints it. The reason names the file and its owner, or says that no role owns it.\n- It appends {\"file\", \"tool\", \"owner\", \"at\"} to the role's `blockers.json` with `worker_record.append_entry`.\n\nIt always exits 0. Registering it in .claude/settings.json is another task.\n\nStyle: harness style of the other hooks, `typing` generics, no `|` union, British English, no em dashes.",
    "done_when": "`uv run pytest tests/harness/guard_ownership -n 2` passes; `uv run ruff check .claude/hooks/guard_ownership.py` and `uv run ruff format --check .claude/hooks/guard_ownership.py` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Check recorder: each required check run with its command, exit code and commit",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K09"
    ],
    "files": [
      ".claude/scripts/team/worker_checks.py"
    ],
    "brief": "Create `.claude/scripts/team/worker_checks.py`. Make the tests of tests/harness/worker_checks/ pass without changing them. It applies UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (step 5; audit: each check run with its exit code), UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md (step 2: the recorded check runs), BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md and E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md.\n\n`run --ticket <ID> --command \"<string>\"`, run in a team worktree:\n- It reads the role from `worker_record.read_marker`. Without a marker, or with a marker of another ticket, it exits 1 with a message on stderr.\n- It runs the string through the shell at the worktree root, with its output inherited.\n- It appends {\"command\": verbatim, \"exit_code\", \"commit\": full sha of HEAD, \"at\": ISO 8601 UTC} to the role's `checks.json` with `worker_record.append_entry`.\n- It exits with the command's exit code, failed runs recorded too.\n\n`list --ticket <ID>` prints {\"role\", \"checks\"}.\n\nImport worker_record by path. Style: harness style of `.claude/scripts/tickets/ticket_tree.py`, `typing` generics, no `|` union, British English, no em dashes.",
    "done_when": "`uv run pytest tests/harness/worker_checks -n 2` passes; `uv run ruff check .claude/scripts/team/worker_checks.py` and `uv run ruff format --check .claude/scripts/team/worker_checks.py` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Handoff submit and check: Accepted, Refused or Blocked against the branch, the runs and the ownership",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K07",
      "K09"
    ],
    "files": [
      ".claude/scripts/team/worker_handoff.py"
    ],
    "brief": "Create `.claude/scripts/team/worker_handoff.py`, the deterministic handoff check. Make the tests of tests/harness/worker_handoff/ and tests/harness/worker_handoff_evidence/ pass without changing them. It applies:\n- BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md;\n- BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md;\n- BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md;\n- UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md (main flow 1 to 3 and 5, alternatives 1a and 6a, error flows 1e, 2e, 3e, 3f);\n- E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md (fields and lifecycle);\n- D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.\n\nCommands:\n- `submit --ticket <ID> --file <path>`: validates that the file is a JSON object with the E-F25-21 fields {\"contract\", \"role\", \"worktree\", \"branch\", \"starting_commit\", \"commits\", \"changed_files\", \"checks\", \"blockers\"}. It stores the handoff as the role's next `handoffs/<nn>.json`, keeping the earlier ones, adds \"number\", \"handed_over_at\" and \"state\": \"Submitted\", and prints {\"role\", \"number\", \"state\"}.\n- `check --ticket <ID> --role <role>`: checks the latest submission against the team record (`worker_record.load_team`), the branch and the recorded runs. It collects every problem, each as one sentence naming the commit, file, owner or command:\n  - role without tasks;\n  - worktree, branch or contract not the record's;\n  - starting commit not the record's;\n  - any sha that does not resolve (`git rev-parse --verify <v>^{commit}`);\n  - commits not exactly `git rev-list --reverse <start>..<branch>`: missing, extra and order;\n  - changed_files not exactly `git diff --name-only <start> <tip>`;\n  - a changed file owned by another role (name it and the owner) or by no role;\n  - a required check of the role missing, with no integer exit_code, without a recorded run, whose latest recorded run is on another commit than the tip, or whose listed exit code differs from that run;\n  - a required check that failed with no blocker;\n  - a refused write of `blockers.json` that no handoff blocker names.\n\n  Any problem gives Refused. With no problem, a failed required check or any blocker gives Blocked. Otherwise the handoff is Accepted. It writes back \"state\", \"reason\" (the sentences joined, empty when Accepted), \"problems\" and \"checked_at\", prints them, and exits 0 only when Accepted.\n- `accepted --ticket <ID>`: prints {\"accepted\": [{\"role\", \"number\", \"commits\"}]}, the latest handoff of each role when it is Accepted. Integration (T1.13) takes only these, so nothing of a refused handoff is integrated.\n\nThe fix-test-first check of BR-F25-08 is out of scope (TICKET.md assumptions). Import worker_record by path. Style: harness style of `.claude/scripts/tickets/ticket_tree.py`, `typing` generics, no `|` union, British English, no em dashes.",
    "done_when": "`uv run pytest tests/harness/worker_handoff tests/harness/worker_handoff_evidence -n 2` passes; `uv run ruff check .claude/scripts/team/worker_handoff.py` and `uv run ruff format --check .claude/scripts/team/worker_handoff.py` pass; `uv run pytest tests/conventions -n 2` passes.",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "Register the ownership hook in the project settings",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K13"
    ],
    "files": [
      ".claude/settings.json"
    ],
    "brief": "Register `.claude/hooks/guard_ownership.py` in `.claude/settings.json`, so that a worker's write outside its role's files is refused by the tool, as BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md and UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md (step 4) require. Add a second PreToolUse entry, beside the Bash one: {\"matcher\": \"Edit|Write|MultiEdit|NotebookEdit\", \"hooks\": [{\"type\": \"command\", \"command\": \"python3 \\\"$CLAUDE_PROJECT_DIR\\\"/.claude/hooks/guard_ownership.py\", \"timeout\": 10}]}. Change nothing else. Keep the file's four-space JSON indentation. Make the new test of tests/harness/wiring/test_harness_settings.py pass without changing it. The hook already exists (K13), so the entry never points at a missing script.",
    "done_when": "`uv run pytest tests/harness/wiring/test_harness_settings.py -n 2` passes and `python3 -c \"import json; json.load(open('.claude/settings.json', encoding='utf-8'))\"` exits 0.",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "Rule TKT-30 and its enforcers, with the TKT-5 and TKT-15 exceptions",
    "agent": "implementer",
    "depends_on": [
      "K11",
      "K12",
      "K13",
      "K14",
      "K15"
    ],
    "files": [
      ".claude/rules/tickets.md",
      ".claude/rules/enforcement.json",
      ".claude/skills/ticket/SKILL.md"
    ],
    "brief": "Record T1.10's harness behaviour as a rule, as `.claude/rules/tickets.md` requires for any new harness behaviour (\"the fix, a test that fails without it, and the rule, with its enforcers\", TKT-22). Specifications: BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md, BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md, UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md, E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.\n\n1. In .claude/rules/tickets.md:\n   - add rule TKT-30, the next free ID, at the end: a summary row in the ID table and a section with **Rule**, **Why** and **Check**, in the file's style. Content: the agent team (the CI mode of D567) works in one worktree and one local 'team/<ID>/<role>' branch per role with tasks, from the approved contract's starting commit (`.claude/scripts/team/worker_worktrees.py`); a write outside the role's files is refused and recorded as a blocker (`.claude/hooks/guard_ownership.py`); each check run is recorded with its command, exit code and commit (`worker_checks.py`); the worker commits on its branch and submits an E-F25-21 handoff, which `worker_handoff.py check` accepts, refuses or blocks against the branch, the recorded runs and the ownership; only Accepted handoffs are listed for integration; team branches are never pushed (`gitflow.py`).\n   - In TKT-5 and TKT-15, add one sentence each pointing to TKT-30 as the one place where workers commit, on local team/ branches. Change nothing else.\n2. In .claude/rules/enforcement.json, add the \"TKT-30\" entry listing each script, the hook and the tests of tests/harness/worker_record/, worker_contract/, worker_worktrees/, guard_ownership/, worker_checks/, worker_handoff/, worker_handoff_evidence/ and the new gitflow tests, each with what it checks. Every path must exist.\n3. In .claude/skills/ticket/SKILL.md, add the team scripts and the hook to its scripts and hooks tables, in their style.\n\nBritish English, no em dashes.",
    "done_when": "`uv run pytest tests/harness/wiring -n 2` passes (test_enforcement.py included), and `grep -n 'tkt-30' .claude/rules/tickets.md` finds the summary row and the heading.",
    "wave": 4
  },
  {
    "id": "K18",
    "title": "Design pages: the agent team's worktrees, recorded checks and handoff check",
    "agent": "doc-writer",
    "depends_on": [
      "K11",
      "K12",
      "K13",
      "K14",
      "K15"
    ],
    "files": [
      "docs/technical/delivery/development-process.md",
      "docs/technical/operations/devops.md"
    ],
    "brief": "Update two design pages of `docs/technical/` for what T1.10 delivers. The specifications of `docs/specs/` are read-only. Apply UC-F25-31 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md, UC-F25-32 docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md, BR-F25-22 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md, BR-F25-24 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md, BR-F25-25 docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md, E-F25-21 docs/specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md, FL-F25-08 docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md, D567 docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md.\n\n1. docs/technical/delivery/development-process.md:\n   - add a short section 'Agent team (CI mode)': one worktree and local `team/<ID>/<role>` branch per role from the contract's starting commit (`.claude/scripts/team/worker_worktrees.py`), check runs recorded (`worker_checks.py`), the handoff submitted and checked (`worker_handoff.py`, Accepted, Refused or Blocked), and only Accepted handoffs listed for integration (T1.13). Say that the local `/ticket-run` keeps its uncommitted hand-offs (TKT-5) and that TKT-30 holds the rule;\n   - add a row to the Hooks table: PreToolUse (Edit, Write, MultiEdit, NotebookEdit), `.claude/hooks/guard_ownership.py`, refuses a team worker's write outside its role's files and records it as a blocker;\n   - in the git hooks row, say that team/ branches commit locally and are never pushed;\n   - update 'TKT-1 to TKT-26' to the current last rule ID;\n   - update 'Last reviewed'.\n2. docs/technical/operations/devops.md: after the paragraph on the agent team, add one or two sentences linking the harness side: the scripts of `.claude/scripts/team/` and the hook.\n\nRead the delivered files before writing, and state only what they do (TKT-8). Every relative link must resolve. British English, no em dashes.",
    "done_when": "Every relative link added in the two pages opens an existing file; `grep -n 'guard_ownership' docs/technical/delivery/development-process.md` finds the hooks row; `grep -n 'worker_handoff' docs/technical/operations/devops.md` finds the new sentence.",
    "wave": 4
  }
]
```

</details>
