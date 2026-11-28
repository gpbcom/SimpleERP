# T1.14: Plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📝 UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)
- [🗃️ E-F25-22](../../specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)
- [📝 UC-F25-35](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [📏 BR-F25-27: An approval belongs to one commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)
- [📏 BR-F25-28: Two repair cycles at most, then a maintainer decides](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)
- [🔀 FL-F25-08: The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📜 D567: The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
<!-- /ticket:specs -->

## Summary

T1.14 adds verification and repair cycles to the agent team's harness in `.claude`. Five new harness scripts carry it. `.claude/scripts/verification/check_runs.py` runs the work contract's required checks and saves the evidence. `signals.py` finds false-confidence signals. `weakening.py` finds weakened tests. `verification.py` holds the E-F25-22 record, its lifecycle and its commands (open, run, blocked, guard, verdict, sync, show). `.claude/scripts/repair/repair.py` runs the repair cycles: at most two, findings sent to the roles that own the files, a contract change when no role owns a file, a refused handoff when a test is weakened, and blockers to the maintainer. The roles' agent definitions are wired to these commands (verifier as test engineer, reviewer as code reviewer, integrator as release engineer, planner as architect). The DevOps design page is updated. Wave 1 has 8 test-writer tasks: one test folder per script, placed where the `pytest harness` hook of `.claude/hooks/layer-checks.json` looks for it, plus a roles test. Wave 2 builds the three helper modules in parallel. Wave 3 builds `verification.py`, wave 4 `repair.py`, and wave 5 the agent wiring and the doc page. There is no front end, so no Playwright task. There is no README task: TKT-29 leaves `.claude/` out and `tests/` has none. Every command, file path and JSON shape is written into the briefs, so the tests and the code match without reading each other.

## Assumptions

- The roadmap row names no technical requirement; the only design page found for the agent team's verification is docs/technical/operations/devops.md, which says the target design is specified and not built yet.
- No screen: the ticket works in .claude; screens S-F25-34 and S-F25-35 are built by T1.34.
- No budget touched: neither the roadmap row nor the specifications give this ticket a measure.
- Cycle numbering (0 for the first candidate, then 1 or 2) is taken from E-F25-22.
- BR-F25-28 lets a repository set fewer than two cycles; the ticket delivers two as the maximum only.
- The epic link points at the #epics section of the phase page since the epic row has no own anchor.
- check_ticket.py was not run by me; the workflow runs it. I added an empty tests-evidences/.gitkeep so the folder exists.
- The prerequisites T1.07 (work contract), T1.10 (handoffs) and T1.13 (candidate commit) have no plan yet, and the specifications settle no file format for them. So T1.14 fixes its own JSON input contract: `version`, `state`, `starting_commit`, `required_checks` [{name, command}], `acceptance_criteria` [{text, check}], `file_ownership` {role: [paths]}. Its field names come from E-F25-19. `load_contract` also accepts T1.07's format if one exists by then.
- The verification records, the repair state and the blockers are kept outside every tracked file, under `<git common dir>/erp/<ticket>/`, as the existing harness keeps its state in `.git/erp/<ID>/`. Keeping them on GitHub as run checkpoints is T1.15.
- The roles map onto the existing agents, as T1.05 maps them: the verifier is the test engineer, the reviewer the code reviewer, the integrator the release engineer and the planner the architect. No second set of agents is added, and only their definitions are extended.
- A required check 'cannot run' when it exits 126 or 127, cannot be started (OSError) or times out. The test engineer records other causes, such as a test stack that is down, with `verification.py blocked`.
- BR-F25-27 says any change to the code voids a verification. So `sync` supersedes a verification in any state but Superseded when the branch head moves, which is more than the Passed and Changes requested arrows of the E-F25-22 diagram.
- The test engineer runs the checks on the checkout whose HEAD is the candidate commit. Any change found there before or after the checks (source or test, tracked or untracked) is refused and recorded, and the verification goes back to Running. The script never reverts the edit itself.
- Weakening a test is detected from the diff: a removed assertion, an added skip or xfail marker, and any changed assertion line (counted as a possibly looser expected value). The last one is the conservative reading. A repair that really must change an expected value is refused and goes to the maintainer.
- The false-confidence signals are found from the changed files and the check commands: a front end changed with no passing Playwright check, Playwright specs that stub the network, or an acceptance criterion whose check never ran. Other signals are left to the code reviewer's reading.
- The repair limit is the constant two. A repository setting with fewer cycles (BR-F25-28, 'Configurable') is not delivered, as TICKET.md records.
- Sending the blockers to the maintainer means writing `blockers.json` and returning the escalation. Notifying the maintainer on GitHub, and chaining PASS to the draft pull request, belong to T1.15's workflow step. The screens S-F25-34 and S-F25-35 are T1.34.
- Audit events are kept in each record with role and time. Sending them to the closed service's audit is T1.12's agent run record.
- No TKT rule is added: BR-F25-27 and BR-F25-28 are enforced by the scripts and their tests. No README task: TKT-29 leaves `.claude/` out and `tests/` has no README.
- The test folders follow the `pytest harness` rule of `.claude/hooks/layer-checks.json`: `.claude/scripts/<group>/<name>.py` is tested in `tests/harness/<name>/`. This is why the cross-script verdict and signal tests sit under `tests/harness/verification/` and not `tests/harness/signals/`.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K11](#k11) | 3 of 3 |
| 3 | [K12](#k12) | 1 of 1 |
| 4 | [K13](#k13) | 1 of 1 |
| 5 | [K14](#k14), [K15](#k15) | 2 of 2 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: running the contract's required checks with their evidence | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K02](#k02) Tests: opening a verification and running its checks (Running, Checked, Changes requested, Blocked) | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K03](#k03) Tests: the code reviewer's verdict for one commit, Superseded on a new commit, PASS refused on false-confidence signals | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K04](#k04) Tests: the test engineer edits nothing, and the roles name the verification and repair commands | 🧪 test-writer | none | [K12](#k12), [K14](#k14) |
| 1 | [K05](#k05) Tests: false-confidence signals of a candidate | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K06](#k06) Tests: detecting a weakened test | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K07](#k07) Tests: repair cycles, finding assignment, contract change and the maintainer after two cycles | 🧪 test-writer | none | [K13](#k13) |
| 1 | [K08](#k08) Tests: a repair handoff that weakens a test is refused | 🧪 test-writer | none | [K13](#k13) |
| 2 | [K09](#k09) Implement weakening.py: find weakened tests in a diff | 🐍 implementer | [K06](#k06) | [K12](#k12) |
| 2 | [K10](#k10) Implement signals.py: false-confidence signals | 🐍 implementer | [K05](#k05) | [K12](#k12) |
| 2 | [K11](#k11) Implement check_runs.py: run the required checks with command, exit code and evidence | 🐍 implementer | [K01](#k01) | [K12](#k12) |
| 3 | [K12](#k12) Implement verification.py: the E-F25-22 verification of one candidate commit and its commands | 🐍 implementer | [K02](#k02), [K03](#k03), [K04](#k04), [K09](#k09), [K10](#k10), [K11](#k11) | [K13](#k13), [K14](#k14), [K15](#k15) |
| 4 | [K13](#k13) Implement repair.py: at most two repair cycles, findings to the owning roles, blockers to the maintainer | 🐍 implementer | [K07](#k07), [K08](#k08), [K12](#k12) | [K14](#k14), [K15](#k15) |
| 5 | [K14](#k14) Wire the test engineer, code reviewer, release engineer and architect to the verification and repair commands | 🐍 implementer | [K04](#k04), [K12](#k12), [K13](#k13) | none |
| 5 | [K15](#k15) Update the DevOps design page: verification and repair cycles are built | 📝 doc-writer | [K12](#k12), [K13](#k13) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: running the contract's required checks with their evidence"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: opening a verification and running its checks (Running, Checked, Changes requested, Blocked)"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: the code reviewer's verdict for one commit, Superseded on a new commit, PASS refused on false-confidence signals"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: the test engineer edits nothing, and the roles name the verification and repair commands"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: false-confidence signals of a candidate"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: detecting a weakened test"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: repair cycles, finding assignment, contract change and the maintainer after two cycles"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: a repair handoff that weakens a test is refused"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Implement weakening.py: find weakened tests in a diff"]:::implementer
    K10["K10 · 🐍 implementer<br/>Implement signals.py: false-confidence signals"]:::implementer
    K11["K11 · 🐍 implementer<br/>Implement check_runs.py: run the required checks with command, exit code and evidence"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K12["K12 · 🐍 implementer<br/>Implement verification.py: the E-F25-22 verification of one candidate commit and its commands"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K13["K13 · 🐍 implementer<br/>Implement repair.py: at most two repair cycles, findings to the owning roles, blockers to the maintainer"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K14["K14 · 🐍 implementer<br/>Wire the test engineer, code reviewer, release engineer and architect to the verification and repair commands"]:::implementer
    K15["K15 · 📝 doc-writer<br/>Update the DevOps design page: verification and repair cycles are built"]:::doc_writer
  end
  K06 --> K09
  K05 --> K10
  K01 --> K11
  K02 --> K12
  K03 --> K12
  K04 --> K12
  K09 --> K12
  K10 --> K12
  K11 --> K12
  K07 --> K13
  K08 --> K13
  K12 --> K13
  K04 --> K14
  K12 --> K14
  K13 --> K14
  K12 --> K15
  K13 --> K15
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: running the contract's required checks with their evidence

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `tests/harness/check_runs/helpers.py`
- `tests/harness/check_runs/test_check_runs.py`

**Done when:** `uv run ruff check tests/harness/check_runs` and `uv run ruff format --check tests/harness/check_runs` pass. `uv run pytest --collect-only -q tests/harness/check_runs` collects at least 7 tests without a collection error. The tests fail until K11 lands.

**Brief:**

Write the tests of `.claude/scripts/verification/check_runs.py`, the module the test engineer uses to run every required check of the work contract on the candidate commit and record each one's command, exit code and evidence. It follows UC-F25-34, main flow steps 2 and 3 and error flow 2e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)), BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md): a check that cannot run makes the verification Blocked, never Passed) and the `checks` field of E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)). Decision: D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)).

The interface under test, fixed for this ticket:
- `run_checks(cwd: Path, checks: List[Dict[str, str]], evidence_dir: Path, timeout_s: int) -> List[Dict[str, object]]`. Each check is `{"name": str, "command": str}`. Each check runs in order, through `bash -c <command>` in `cwd`. Its stdout and stderr are written together to `evidence_dir/<slug(name)>.log`, and the folder is created if missing.
- Each result is `{"name", "command", "exit_code" (int, or None when the check never ran), "evidence" (str path of the log), "status" ("passed" | "failed" | "blocked"), "reason" (str, empty when passed)}`.
- Exit 0 gives `passed`. Exit 126 or 127 (not executable, command not found) gives `blocked`. A timeout, or an `OSError` when starting the command, gives `blocked` with `exit_code` None and a reason that says why. Any other non-zero exit gives `failed`.
- `slug(name: str) -> str` gives lowercase letters, digits and `-` only.

Tests, one `TestCheckRuns` class in `test_check_runs.py`:
- a passing check records its exact command, exit code 0 and a log holding its output;
- a failing check (`exit 3`) is `failed` with exit code 3;
- an unknown command is `blocked`, never `passed`;
- a check slower than `timeout_s` (`sleep 5` with a timeout of 1) is `blocked` with no exit code;
- the order of the results follows the order of the checks;
- every check runs even after one fails;
- the slug of `Unit tests (backend)` holds only `[a-z0-9-]`.

Put the shared functions in `helpers.py`, for example `load_check_runs()`, which imports the module by path with `importlib.util.spec_from_file_location` when a test runs, never at import time, so that collection works before the module exists.

Rules: AGENT.md "Tests" and "Rules a test enforces": one class per file, test names that read as sentences, no `__init__.py`, at most five Python files per folder, no `|` in type hints (use `Optional`, `Union`, `List`), no `Any`, no `unittest.mock`, real processes in `tmp_path`, and the import-group comments of the other harness tests, for example `tests/harness/ticket_tree/test_ticket_tree.py`. Write no source file.

### <a id="k02"></a>K02: Tests: opening a verification and running its checks (Running, Checked, Changes requested, Blocked)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `tests/harness/verification/runs/helpers.py`
- `tests/harness/verification/runs/test_verification_open.py`
- `tests/harness/verification/runs/test_verification_runs.py`

**Done when:** `uv run ruff check tests/harness/verification/runs` and `uv run ruff format --check tests/harness/verification/runs` pass. `uv run pytest --collect-only -q tests/harness/verification/runs` collects at least 12 tests without a collection error.

**Brief:**

Write the CLI tests of `.claude/scripts/verification/verification.py` for opening a verification and running its checks. They cover acceptance criteria 1 (checks part) and 3 of `docs/tickets/T1.14/TICKET.md`. Specifications: UC-F25-34, main flow steps 1 to 3 and error flows 2e and 2f ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); the fields and lifecycle of E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); FL-F25-08 ([docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)); D567.

The interface, fixed for this ticket:
- **Run:** `python3 .claude/scripts/verification/verification.py <command> ...` from inside a git checkout. Each command prints one JSON object as its last stdout line. It exits 0 when done, 1 when a rule refuses it (the JSON holds `"refused": "<reason>"`) and 2 on bad usage.
- **Store:** records go to `<git common dir>/erp/<ticket>/verifications/<n>.json`, n = 1, 2, ... in opening order, never in a tracked file. Evidence goes to `<git common dir>/erp/<ticket>/verifications/evidence/<n>/`. `<ticket>` matches `^[A-Za-z0-9][A-Za-z0-9._-]*$`.
- **Contract (`--contract PATH`, JSON):** `{"version": 1, "state": "Approved", "starting_commit": "<sha>", "required_checks": [{"name", "command"}], "acceptance_criteria": [{"text", "check"}], "file_ownership": {"<role>": ["<path, or folder ending in />"]}}`.
- **Record:** `{"number", "ticket", "candidate_commit" (40 lowercase hex), "cycle" (0, 1 or 2), "checks" [as in check_runs: name, command, exit_code, evidence, status, reason], "signals" [], "verdict" (null, "PASS" or "CHANGES_REQUESTED"), "findings" [{"id" "F1"..., "file", "line", "consequence", "correction", "source" ("check", "review" or "signal")}], "started_at" (ISO 8601), "state" ("Running", "Checked", "Changes requested", "Blocked", "Passed" or "Superseded"), "refused_edits" [], "events" [{"at", "role", "event", "detail"}]}`.
- `open --ticket T --commit SHA --contract PATH [--cycle N]` opens a Running record. It refuses (exit 1) a commit that is not the full 40-hex identifier of a commit of the repository, a cycle outside 0 to 2, and a contract whose `state` is not `Approved`. Re-opening the same commit when its record is Blocked puts that record back to Running, since the cause was removed and the same commit is checked again.
- `run --ticket T --contract PATH [--timeout-s N]` runs every required check on the checkout. It refuses when the checkout's HEAD is not the candidate commit. Afterwards: any `blocked` check makes the record Blocked; otherwise any `failed` check makes it Changes requested, with one finding per failing check (`source` "check", the command, exit code and evidence named in `consequence`); otherwise it is Checked.
- `blocked --ticket T --check NAME --reason TEXT` lets the test engineer record a check that cannot run (a test stack down). The record becomes Blocked with that reason.
- `show --ticket T` prints the latest record.

Tests:
- `test_verification_open.py` (`TestVerificationOpen`): a short identifier is refused; an unknown commit is refused; a contract not Approved is refused; cycle 3 is refused; a new record is Running, holds the full identifier and has an `opened` event with role `release engineer`; no tracked file changes (`git status --porcelain` is empty).
- `test_verification_runs.py` (`TestVerificationRuns`): every check passing gives Checked, with each command and exit code and an evidence file that exists; a failing check gives Changes requested with its finding; an unknown command gives Blocked and never Passed; the `blocked` command gives Blocked with its reason; a Blocked record re-opened on the same commit is Running again; `run` on a checkout whose HEAD is another commit is refused.

In `helpers.py`, build a real git repository in `tmp_path` (an initial commit, then a candidate commit), write a contract JSON with cheap checks (`true`, `exit 1`, `no-such-tool-xyz`), and run the script with `sys.executable` through `subprocess`, parsing the last line. Rules: AGENT.md "Tests": one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|` unions, no mocks, and the import-group comments of the other harness tests. Write no source file.

### <a id="k03"></a>K03: Tests: the code reviewer's verdict for one commit, Superseded on a new commit, PASS refused on false-confidence signals

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `tests/harness/verification/verdicts/helpers.py`
- `tests/harness/verification/verdicts/test_verification_verdict.py`
- `tests/harness/verification/verdicts/test_verification_supersede.py`

**Done when:** `uv run ruff check tests/harness/verification/verdicts` and `uv run ruff format --check tests/harness/verification/verdicts` pass. `uv run pytest --collect-only -q tests/harness/verification/verdicts` collects at least 10 tests without a collection error.

**Brief:**

Write the CLI tests of `verification.py verdict` and `verification.py sync`. They cover acceptance criteria 1, 2 and 5 of `docs/tickets/T1.14/TICKET.md`. Specifications: UC-F25-34, main flow steps 4 to 6, alternative flows 4a and 6a and error flow 5e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); BR-F25-27, an approval belongs to one commit ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); the lifecycle of E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)).

The interface, fixed for this ticket. The script is `python3 .claude/scripts/verification/verification.py`: last stdout line JSON, exit 0 done, 1 refused (`"refused"` key), 2 usage. The store is `<git common dir>/erp/<ticket>/verifications/<n>.json`. The contract and record shapes, and the `open` and `run` commands, are those of the K02 brief:
- contract keys `version`, `state`, `starting_commit`, `required_checks` [{name, command}], `acceptance_criteria` [{text, check}], `file_ownership` {role: [paths]};
- record keys `number`, `ticket`, `candidate_commit`, `cycle`, `checks`, `signals`, `verdict`, `findings` [{id, file, line, consequence, correction, source}], `started_at`, `state`, `refused_edits`, `events`;
- states Running, Checked, Changes requested, Blocked, Passed, Superseded.

Commands under test:
- `verdict --ticket T --commit SHA --verdict PASS|CHANGES_REQUESTED [--findings PATH | --findings-json '<json list>']`, the inline form taking the same list, so that a read-only role records CHANGES_REQUESTED without writing a file`:
  - refused (exit 1) when SHA is not the record's full candidate commit, and the refusal is recorded as an event;
  - refused unless the record is Checked;
  - CHANGES_REQUESTED needs a findings JSON list, each item with `file`, `line` (int of 1 or more), `consequence` and `correction`, all non-empty, and makes the record Changes requested with those findings (`source` "review");
  - PASS makes it Passed, and the output names the full 40-hex `candidate_commit`;
  - PASS while the record holds a signal is refused: the record becomes Changes requested with verdict CHANGES_REQUESTED and one finding per signal (`source` "signal"), and a front end tested only with mocks gives a finding whose correction asks for the missing full-flow test.
- `sync --ticket T (--head SHA | --branch NAME) [--contract PATH]`: when the branch head differs from the latest record's commit, that record becomes Superseded. With `--contract`, a new Running record opens for the new head with the same cycle, so the new commit is verified again. The same head changes nothing.

Tests:
- `test_verification_verdict.py` (`TestVerificationVerdict`): every check passing plus PASS gives Passed for that commit, with its full identifier; PASS for another commit is refused; PASS on a Running record is refused; CHANGES_REQUESTED without findings is refused; CHANGES_REQUESTED with findings gives Changes requested. Mocks-only scenario: the candidate changes `frontend/backoffice/src/App.vue` and `frontend/backoffice/e2e/app.spec.ts`, the spec calls `page.route(` and `route.fulfill(`, and the contract's checks include one whose command contains `playwright` and exits 0. Then PASS gives CHANGES_REQUESTED with a `signal` finding about the full-flow test.
- `test_verification_supersede.py` (`TestVerificationSupersede`): a Passed record becomes Superseded when a new commit is pushed (`sync --branch`), and a new Running record exists for the new head; the Superseded record keeps its checks as history; sync with the same head leaves Passed; a Changes requested record becomes Superseded when the repaired commit is the next candidate.

In `helpers.py`, build real git repositories in `tmp_path` and run the script with `sys.executable`. Rules: AGENT.md "Tests" (one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments). Write no source file.

### <a id="k04"></a>K04: Tests: the test engineer edits nothing, and the roles name the verification and repair commands

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `tests/harness/verification/guard/helpers.py`
- `tests/harness/verification/guard/test_verification_guard.py`
- `tests/harness/verification/roles/test_verification_roles.py`

**Done when:** `uv run ruff check tests/harness/verification/guard tests/harness/verification/roles` and `uv run ruff format --check` on the same folders pass. `uv run pytest --collect-only -q tests/harness/verification/guard tests/harness/verification/roles` collects at least 10 tests without a collection error.

**Brief:**

Write two test files.

**1. `tests/harness/verification/guard/test_verification_guard.py` (`TestVerificationGuard`).** It covers acceptance criterion 4 of `docs/tickets/T1.14/TICKET.md`: during a verification the test engineer never edits a source file and never weakens a test, and such an edit is refused and recorded, then the verification starts again on the candidate commit. Specifications: UC-F25-34, main flow step 3 and error flow 3e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); E-F25-22 audit ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)).

The interface: `python3 .claude/scripts/verification/verification.py guard --ticket T` (last stdout line JSON, exit 0 done, 1 refused with a `"refused"` key, 2 usage). The store, contract, record, `open` and `run` are as in the K02 brief: record keys `candidate_commit`, `checks`, `signals`, `state`, `refused_edits` [{at, files, weakenings}] and `events` [{at, role, event, detail}]. `guard` compares the checkout with the candidate commit:
- a clean checkout exits 0 with `{"clean": true}`;
- any change (a modified, deleted or untracked file, source or test) exits 1. It appends a `refused_edits` entry naming the files, plus the weakenings found by `weakening.py` (kinds `removed_assertion`, `skipped_test`, `changed_assertion`). It adds an event with role `test engineer`, clears the checks and signals, and sets the state back to Running;
- `run` also calls the guard after its checks, so a check command that edits a file makes `run` exit 1 with a refused edit recorded and a Running record.

Tests:
- a clean checkout passes;
- an edited source file is refused and recorded with its path;
- a removed `assert` in a test file is refused and recorded as `removed_assertion`;
- an added `@pytest.mark.skip` is recorded as `skipped_test`;
- after a refusal the record is Running with no checks;
- a check command that writes a tracked file makes `run` refuse.

Build real repositories in `tmp_path` through `helpers.py`.

**2. `tests/harness/verification/roles/test_verification_roles.py` (`TestVerificationRoles`).** It covers the wiring of the D567 roles ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), FL-F25-08 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)) onto `.claude/agents/`: the verifier is the test engineer, the reviewer the code reviewer, the integrator the release engineer, and the planner the architect. Use `agent_body`, `agent_frontmatter` and `agent_path` from `tests.harness.wiring.helpers`, imported, never changed. Assert:
- the verifier's body contains `verification.py run`, `verification.py guard` and `verification.py blocked`, and its tools include neither `Write` nor `Edit`;
- the reviewer's body contains `verification.py verdict`, `PASS` and `CHANGES_REQUESTED`, and its tools include neither `Write` nor `Edit`;
- the integrator's body contains `verification.py open`, `verification.py sync`, `repair.py open`, `repair.py start` and `repair.py handoff`;
- the planner's body contains `repair.py assign` and `contract change`;
- `.claude/scripts/verification/verification.py` and `.claude/scripts/repair/repair.py` exist. Also the guard decision of `.claude/hooks/guard_role.py` for the Code Reviewer (its record in `.claude/roles.json`): `python3 .claude/scripts/verification/verification.py verdict` and `python3 .claude/scripts/verification/verification.py show` are allowed, and a Bash command with a redirect (`>`) is refused; these fail until K14 adds the two commands to the Code Reviewer's `bash` list.

Rules: AGENT.md "Tests": one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments. Write no source or agent file.

### <a id="k05"></a>K05: Tests: false-confidence signals of a candidate

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `tests/harness/signals/helpers.py`
- `tests/harness/signals/test_signals.py`

**Done when:** `uv run ruff check tests/harness/signals` and `uv run ruff format --check tests/harness/signals` pass. `uv run pytest --collect-only -q tests/harness/signals` collects at least 6 tests without a collection error.

**Brief:**

Write the unit tests of `.claude/scripts/verification/signals.py`. It lists the false-confidence signals of a candidate commit that UC-F25-34 step 4 and alternative flow 4a name: a front end that passed only with mocks, unit tests without the full flow, a suite that does not cover the new acceptance criteria ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)). See also the `signals` field of E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)) and BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)). This supports acceptance criterion 5 of `docs/tickets/T1.14/TICKET.md`.

The interface, fixed for this ticket: `find_signals(top: Path, base: str, commit: str, checks: List[Dict[str, object]], criteria: List[Dict[str, str]]) -> List[Dict[str, object]]`. It reads the files changed by `git diff --name-only base commit`. Each signal is `{"kind": str, "detail": str, "files": List[str]}`, with these kinds:
- `no_full_flow`: a file under `frontend/<app>/` (or `frontend/portals/<portal>/`) outside its `e2e/` folder changed, and no check whose command contains `playwright` has status `passed`;
- `mocks_only`: such a front-end file changed, and every Playwright spec of that app's `e2e/` folder (the changed ones, or all of them when none changed) intercepts the network with `page.route(`, `context.route(` or `route.fulfill(`;
- `criteria_not_covered`: an acceptance criterion whose `check` names no check of `checks` that ran.

A back-end-only change with every criterion covered gives no signal.

Tests (`TestSignals`):
- a back-end-only change gives none;
- a front-end change with only a Vitest check gives `no_full_flow`;
- a front-end change whose e2e spec uses `page.route(` gives `mocks_only` naming the spec;
- a front-end change with a real Playwright spec that stubs nothing and a passed `playwright` check gives none;
- a criterion whose check never ran gives `criteria_not_covered`;
- the `files` of each signal are repository-relative paths.

In `helpers.py`, build real git repositories in `tmp_path`, and load the module by path with `importlib` when a test runs, never at import time. Rules: AGENT.md "Tests" (one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments). Write no source file.

### <a id="k06"></a>K06: Tests: detecting a weakened test

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/harness/weakening/helpers.py`
- `tests/harness/weakening/test_weakening.py`

**Done when:** `uv run ruff check tests/harness/weakening` and `uv run ruff format --check tests/harness/weakening` pass. `uv run pytest --collect-only -q tests/harness/weakening` collects at least 10 tests without a collection error.

**Brief:**

Write the unit tests of `.claude/scripts/verification/weakening.py`, which finds a test made to pass by weakening it. Two rules use it. In UC-F25-34 (error flow 3e, [docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)) the test engineer never weakens a test. In UC-F25-35 (error flow 3e, [docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)), a removed assertion, a skipped test or a looser expected value refuses the handoff. Rules: BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)) and BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)). This supports acceptance criteria 4 and 8 of `docs/tickets/T1.14/TICKET.md`.

The interface, fixed for this ticket:
- `is_test_file(path: str) -> bool` is true for paths under a `tests/` or `e2e/` folder, `test_*.py`, `*_test.py`, `*.spec.ts`, `*.spec.js`, `*.test.ts` and `*.test.js`.
- `find_weakenings(top: Path, base: str, head: Optional[str]) -> List[Dict[str, object]]` reads the diff of the test files between `base` and `head`. When `head` is None it compares against the working tree, untracked files included. Each item is `{"file", "line" (line number in base), "kind", "text"}`, with these kinds:
  - `removed_assertion`: a removed line holding an assertion (`assert`, `pytest.raises`, `self.assert`, `expect(`) that is not added back identically, and every assertion of a deleted test file;
  - `skipped_test`: an added `pytest.mark.skip`, `pytest.skip(`, `pytest.mark.xfail`, `unittest.skip`, `test.skip(`, `it.skip(`, `describe.skip(` or `test.fixme(`;
  - `changed_assertion`: an existing assertion line replaced by a different one in the same hunk, counted as a possibly looser expected value.
- New tests and new assertions are never weakenings, and changes to files that are not tests are ignored.

Tests (`TestWeakening`):
- a removed assert is found with its file and line;
- an assertion moved but kept is not;
- an added skip marker of pytest and of Playwright is found;
- a changed expected value is `changed_assertion`;
- a deleted test file yields its assertions;
- an added test yields nothing;
- a source-only change yields nothing;
- `head=None` sees an uncommitted edit;
- `is_test_file` cases, through `pytest.mark.parametrize`.

In `helpers.py`, build real repositories in `tmp_path` and load the module by path with `importlib` when a test runs. Rules: AGENT.md "Tests" (one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments). Write no source file.

### <a id="k07"></a>K07: Tests: repair cycles, finding assignment, contract change and the maintainer after two cycles

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `tests/harness/repair/cycles/helpers.py`
- `tests/harness/repair/cycles/test_repair_cycles.py`
- `tests/harness/repair/cycles/test_repair_assignment.py`

**Done when:** `uv run ruff check tests/harness/repair/cycles` and `uv run ruff format --check tests/harness/repair/cycles` pass. `uv run pytest --collect-only -q tests/harness/repair/cycles` collects at least 11 tests without a collection error.

**Brief:**

Write the CLI tests of `.claude/scripts/repair/repair.py`. They cover acceptance criteria 6, 7 and 9 of `docs/tickets/T1.14/TICKET.md`. Specifications: UC-F25-35, main flow, alternative flows 2a and 2b, error flows 1e and 3f ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)); BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)); E-F25-22, cycle 0 then 1 or 2, and a Blocked verification uses no cycle ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); UC-F25-34 for the new candidate ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); D567.

The interface, fixed for this ticket:
- **Both scripts:** last stdout line JSON, exit 0 done, 1 refused (`"refused"` key), 2 usage. Drive the verifications through `python3 .claude/scripts/verification/verification.py` (`open`, `run`, `verdict`, `sync`, `show`) as in the K02 and K03 briefs, with the contract shape of K02 (`version`, `state`, `starting_commit`, `required_checks`, `acceptance_criteria`, `file_ownership` {role: [path, or folder ending in /]}). A path is owned by the entry equal to it, or by the longest folder entry it starts with.
- **Repair state:** `<git common dir>/erp/<ticket>/repairs.json`. Escalation: `<git common dir>/erp/<ticket>/blockers.json`. `MAX_REPAIR_CYCLES = 2`.
- `repair.py open --ticket T --contract PATH` reads the latest verification:
  - Blocked: no cycle is used. It escalates to the maintainer at once and exits 1.
  - Not Changes requested: refused.
  - Two cycles already used: no third starts. It writes and prints the escalation `{"to": "maintainer", "reason", "verifications" [every record], "findings", "evidence" [paths]}` and exits 1.
  - Otherwise it opens cycle n = used + 1 and prints `{"cycle", "assignments" {role: [finding ids]}, "unowned" [files], "unassigned" [finding ids without a file], "contract_change_requested" bool}`.
- `repair.py assign --ticket T --finding ID --file PATH [--file PATH ...]`: the architect names a finding's files. A finding spanning two roles is split between them.
- `repair.py escalate --ticket T --finding ID --reason TEXT`: the finding contradicts the contract or a decision and goes to the maintainer, not to a worker.
- `repair.py start --ticket T --contract PATH`: the gate before any worker starts. It refuses while a finding is unassigned, while a finding's file is owned by no role of this contract, or while the contract is not Approved, or not of a higher version than the cycle opened with when a contract change was requested. Otherwise it prints `{"cycle", "start": {role: [finding ids]}}`.
- `repair.py status --ticket T`.

Tests:
- `test_repair_cycles.py` (`TestRepairCycles`): CHANGES_REQUESTED at cycle 0 opens cycle 1; after a repaired commit, `verification.py open --cycle 1` verifies the new candidate and the old record is Superseded; with two cycles used, a third rejection starts no cycle and the escalation names the maintainer with every verification and its findings; a Blocked verification goes to the maintainer at once with no cycle used; `open` on a Passed verification is refused.
- `test_repair_assignment.py` (`TestRepairAssignment`): each finding goes to the role that owns its file; a finding on the files of two roles is split; a finding in a file no role owns asks for a contract change and `start` is refused; `start` still refuses with the same contract version; `start` passes once an Approved contract of a higher version owns the file; an escalated finding goes to no role.

In `helpers.py`, build real repositories in `tmp_path` and reach a Changes requested verification through the commands (a reviewer verdict with a findings file). Rules: AGENT.md "Tests" (one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments). Write no source file.

**Blocking review finding to fix (approved plan change, 2026-11-29):** the next repair cycle is counted from the repair state, never from the verification record. In `repair.py open`, count the cycles already used from `repairs.json` (`len(state["cycles"])` or the state's `cycle`), so that the third rejection escalates to the maintainer whatever cycle the record carries (BR-F25-28, UC-F25-35 error flow 1e, TICKET.md AC7). In `verification.py`, the record of a repaired commit takes its cycle from the repair state, and `--cycle` is checked against it rather than defaulting to 0. The cycle tests of `tests/harness/repair/cycles/` prove it: a record carrying a stale cycle still escalates on the third rejection.

### <a id="k08"></a>K08: Tests: a repair handoff that weakens a test is refused

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `tests/harness/repair/handoffs/helpers.py`
- `tests/harness/repair/handoffs/test_repair_handoff.py`

**Done when:** `uv run ruff check tests/harness/repair/handoffs` and `uv run ruff format --check tests/harness/repair/handoffs` pass. `uv run pytest --collect-only -q tests/harness/repair/handoffs` collects at least 6 tests without a collection error.

**Brief:**

Write the CLI tests of `repair.py handoff`. They cover acceptance criterion 8 of `docs/tickets/T1.14/TICKET.md`: a worker that removes a failing assertion hands over, the handoff is refused and the finding stays open. Specifications: UC-F25-35, main flow steps 3 and 4 and error flow 3e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)) and BR-F25-28, a repair never weakens a test ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)); E-F25-22 findings ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); D567.

The interface, fixed for this ticket:
- `python3 .claude/scripts/repair/repair.py handoff --ticket T --role ROLE --base SHA --head SHA` checks the role's repair commits (`base` is the rejected candidate, `head` the worker's branch head) with `weakening.py` (kinds `removed_assertion`, `skipped_test`, `changed_assertion`).
- Any weakening refuses the handoff (exit 1, `"refused"` key): the output and `repairs.json` hold the weakenings, the role's findings stay `open`, and a refused-handoff event is recorded.
- A clean handoff exits 0 and marks the role's findings `repaired`.
- A role with no finding in the open cycle is refused.
- The rest of the interface (last stdout line JSON, exit codes, `repairs.json` under `<git common dir>/erp/<ticket>/`, `repair.py open`, `assign`, `start`, `status`, and the verification commands and contract shape) is as in the K07 brief.

Tests (`TestRepairHandoff`):
- a handoff that removes the failing assertion is refused and its finding stays open;
- a handoff that adds `pytest.mark.skip` is refused;
- a handoff that loosens an expected value is refused;
- a handoff that fixes the source and keeps every assertion is accepted, and its finding is repaired;
- a refused handoff leaves `status` showing the finding open;
- a role without findings is refused.

In `helpers.py`, set up a real repository in `tmp_path`, a Changes requested verification and an open, started cycle through the commands. Rules: AGENT.md "Tests" (one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments). Write no source file.

### <a id="k09"></a>K09: Implement weakening.py: find weakened tests in a diff

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K06](#k06) | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/verification/weakening.py`

**Done when:** `uv run pytest tests/harness/weakening -n 2` passes. `uv run ruff check .claude/scripts/verification/weakening.py` and `uv run ruff format --check .claude/scripts/verification/weakening.py` pass.

**Brief:**

Create `.claude/scripts/verification/weakening.py` with exactly the interface the tests of `tests/harness/weakening/` (K06) expect:
- `is_test_file(path: str) -> bool`;
- `find_weakenings(top: Path, base: str, head: Optional[str]) -> List[Dict[str, object]]`, returning items `{file, line, kind, text}` with kinds `removed_assertion`, `skipped_test` and `changed_assertion`. When `head` is None it compares against the working tree, untracked test files included.

Read the diff with `git diff --unified=0` (and `git ls-files --others --exclude-standard` for untracked files). Pair the removed and added lines of each hunk, so that an assertion moved but kept is no weakening.

Specifications: UC-F25-34, error flow 3e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); UC-F25-35, error flow 3e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)); D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)).

Style: that of the harness scripts, such as `.claude/scripts/tickets/ticket_tree.py`. A module docstring, `from __future__ import annotations`, `typing` generics, never `|` in a type and no `Any`, standard library only, British English, no em dashes. It is imported as a library, with no `main`. Report as a decision your choice of assertion markers and of the hunk pairing (TKT-14). If a test of K06 is wrong, report it in `blocked_by` (TKT-19) and do not change it.

### <a id="k10"></a>K10: Implement signals.py: false-confidence signals

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/verification/signals.py`

**Done when:** `uv run pytest tests/harness/signals -n 2` passes. `uv run ruff check .claude/scripts/verification/signals.py` and `uv run ruff format --check .claude/scripts/verification/signals.py` pass.

**Brief:**

Create `.claude/scripts/verification/signals.py` with exactly the interface the tests of `tests/harness/signals/` (K05) expect: `find_signals(top: Path, base: str, commit: str, checks: List[Dict[str, object]], criteria: List[Dict[str, str]]) -> List[Dict[str, object]]`, returning items `{kind, detail, files}`. The kinds are `no_full_flow`, `mocks_only` and `criteria_not_covered`, with the rules written in the K05 brief:
- front-end app folders are `frontend/<app>/` and `frontend/portals/<portal>/`, with their `e2e/` specs;
- network stubs are `page.route(`, `context.route(` and `route.fulfill(`;
- a full-flow check is a check whose command contains `playwright` and whose status is `passed`.

Read the changed files with `git diff --name-only base commit`, and the spec contents at `commit` with `git show`.

Specifications: UC-F25-34, step 4 and alternative flow 4a ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); E-F25-22 `signals` ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); D567. AGENT.md, "Front ends": Playwright runs against the real images of `compose.e2e.yaml`, never mocks alone.

Style: the harness scripts' style (`.claude/scripts/tickets/ticket_tree.py`): standard library only, no `|` in types, no `Any`, British English, a library with no `main`. Report each heuristic as a decision with its alternatives (TKT-14). If a K05 test is wrong, report it in `blocked_by` (TKT-19).

### <a id="k11"></a>K11: Implement check_runs.py: run the required checks with command, exit code and evidence

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/verification/check_runs.py`

**Done when:** `uv run pytest tests/harness/check_runs -n 2` passes. `uv run ruff check .claude/scripts/verification/check_runs.py` and `uv run ruff format --check .claude/scripts/verification/check_runs.py` pass.

**Brief:**

Create `.claude/scripts/verification/check_runs.py` with exactly the interface the tests of `tests/harness/check_runs/` (K01) expect:
- `run_checks(cwd: Path, checks: List[Dict[str, str]], evidence_dir: Path, timeout_s: int) -> List[Dict[str, object]]`;
- `slug(name: str) -> str`.

Each check runs with `subprocess.run(["bash", "-c", command], cwd=cwd, timeout=timeout_s)`, its stdout and stderr together in `evidence_dir/<slug>.log`, opened with `encoding="utf-8"`. Status `passed` for exit 0, `blocked` for exit 126 or 127, a timeout or an `OSError` (with `exit_code` None for the last two and a reason), and `failed` for any other exit. Every check runs, in order, even after a failure.

The exit code decides, never a reading of the output (UC-F25-34, "AI involvement": the agents run the checks and read their output, they do not judge a check passed).

Specifications: UC-F25-34, steps 2 and 3 and error flows 2e and 2f ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); E-F25-22 `checks` ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); D567.

Style: as in `.claude/scripts/tickets/ticket_tree.py`: standard library only, no `|` in types, no `Any`, British English, a library with no `main`, and no temporary file left behind (TKT-27). Report as a decision why 126, 127 and a timeout count as "cannot run" (TKT-14). If a K01 test is wrong, report it in `blocked_by` (TKT-19).

### <a id="k12"></a>K12: Implement verification.py: the E-F25-22 verification of one candidate commit and its commands

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K02](#k02), [K03](#k03), [K04](#k04), [K09](#k09), [K10](#k10), [K11](#k11) | [K13](#k13), [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/verification/verification.py`

**Done when:** `uv run pytest tests/harness/verification/runs tests/harness/verification/verdicts tests/harness/verification/guard tests/harness/check_runs tests/harness/signals tests/harness/weakening -n 2` passes. `uv run ruff check .claude/scripts/verification` and `uv run ruff format --check .claude/scripts/verification/verification.py` pass.

**Brief:**

Create `.claude/scripts/verification/verification.py`, the record of one verification and its lifecycle (`verdict` takes its findings inline with `--findings-json '<json list>'` as well as with `--findings PATH`, so that a read-only Code Reviewer records CHANGES_REQUESTED without writing a file), with the commands `open`, `run`, `blocked`, `guard`, `verdict`, `sync` and `show`. Build them exactly as the briefs and tests of K02 (`tests/harness/verification/runs/`), K03 (`tests/harness/verification/verdicts/`) and K04 (`tests/harness/verification/guard/`) fix them:
- **Output and exits:** last stdout line JSON; exit 0 done, 1 refused with a `"refused"` key, 2 usage.
- **Store:** `<git common dir>/erp/<ticket>/verifications/<n>.json`, with the evidence in `.../evidence/<n>/`, never a tracked file.
- **Record keys:** `number`, `ticket`, `candidate_commit`, `cycle`, `checks`, `signals`, `verdict`, `findings`, `started_at`, `state`, `refused_edits`, `events`.
- **States:** Running, Checked, Changes requested, Blocked, Passed, Superseded.
- **Roles in events:** `release engineer` for open and sync, `test engineer` for run, blocked and guard, `code reviewer` for verdict.

Put every state change in one transition table that follows the lifecycle of E-F25-22, and refuse any other change. On top of that table, the rule "any change to the code voids the verification" of BR-F25-27 lets sync supersede any state but Superseded.

The module imports `check_runs.run_checks` (K11), `signals.find_signals` (K10) and `weakening.find_weakenings` (K09) from its own folder (`sys.path` of its folder, as `.claude/scripts/tickets/tickets.py` does). It exposes `load_contract(path: Path) -> Dict[str, object]`, `load_verifications(top: Path, ticket: str) -> List[Dict[str, object]]`, `latest_verification(top: Path, ticket: str) -> Optional[Dict[str, object]]`, `store_dir(top: Path, ticket: str) -> Path` and `save_verification(top: Path, record: Dict[str, object]) -> None` for `repair.py` (K13).

`load_contract` reads the JSON contract shape of K02 (`version`, `state`, `starting_commit`, `required_checks`, `acceptance_criteria`, `file_ownership`). If T1.07 has delivered a work-contract file format in `.claude/` (search `grep -rln 'E-F25-19' .claude`), also accept that format, mapping its fields onto these keys, and report it as a decision. The shape the tests use must keep working.

Rules to enforce:
- the full 40-hex candidate commit, which must exist;
- an Approved contract;
- `run` only when HEAD is the candidate, and `guard` before and after the checks (any edit refused and recorded with its weakenings, the checks cleared, back to Running);
- Blocked never becomes Passed;
- the verdict only on a Checked record and only for its own commit;
- PASS refused while a signal is open, which turns the signals into findings and the record into Changes requested;
- every action recorded as an event (BR-F25-11 audit).

Specifications: UC-F25-34 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); FL-F25-08 ([docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)); D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)); DevOps ([docs/technical/operations/devops.md](docs/technical/operations/devops.md)).

Style: a harness CLI like `.claude/scripts/tickets/ticket_tree.py` (`argparse` sub-commands, `main() -> int`), standard library only, no `|` in types, no `Any`, British English messages ending with a full stop. Report each choice with a reasonable alternative as a decision (TKT-14). If a test of K02, K03 or K04 is wrong, report it in `blocked_by` (TKT-19).

**Blocking review finding to fix (approved plan change, 2026-11-29):** the next repair cycle is counted from the repair state, never from the verification record. In `repair.py open`, count the cycles already used from `repairs.json` (`len(state["cycles"])` or the state's `cycle`), so that the third rejection escalates to the maintainer whatever cycle the record carries (BR-F25-28, UC-F25-35 error flow 1e, TICKET.md AC7). In `verification.py`, the record of a repaired commit takes its cycle from the repair state, and `--cycle` is checked against it rather than defaulting to 0. The cycle tests of `tests/harness/repair/cycles/` prove it: a record carrying a stale cycle still escalates on the third rejection.

**Blocking review finding to fix (approved plan change, 2026-11-29):** the read-only Code Reviewer must be able to record its verdict (TKT-31, E-F25-20, UC-F25-34, TICKET.md AC1 and AC5). Add `python3 .claude/scripts/verification/verification.py verdict` and `python3 .claude/scripts/verification/verification.py show` to the Code Reviewer's `bash` list in `.claude/roles.json`, nothing else, so that `guard_role.py` lets the commands that `reviewer.md` names through. `verification.py verdict` gains a `--findings-json` option taking the findings inline, so that CHANGES_REQUESTED needs no file written by a role that does not write. `tests/harness/verification/roles/test_verification_roles.py` proves both.

### <a id="k13"></a>K13: Implement repair.py: at most two repair cycles, findings to the owning roles, blockers to the maintainer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K07](#k07), [K08](#k08), [K12](#k12) | [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/repair/repair.py`

**Done when:** `uv run pytest tests/harness/repair -n 2` passes. `uv run ruff check .claude/scripts/repair/repair.py` and `uv run ruff format --check .claude/scripts/repair/repair.py` pass.

**Brief:**

Create `.claude/scripts/repair/repair.py` with the commands `open`, `assign`, `escalate`, `start`, `handoff` and `status`, exactly as the briefs and tests of K07 (`tests/harness/repair/cycles/`) and K08 (`tests/harness/repair/handoffs/`) fix them:
- **Output and exits:** last stdout line JSON; exit 0 done, 1 refused with a `"refused"` key, 2 usage.
- **Files:** repair state in `<git common dir>/erp/<ticket>/repairs.json`, escalation in `blockers.json` beside it.
- **The limit:** `MAX_REPAIR_CYCLES = 2` as a named constant, so no third cycle ever starts.
- **Blocked:** a Blocked verification goes to the maintainer at once and uses no cycle.
- **Escalation:** after two cycles it carries every verification, its findings and its evidence.
- **Assignment:** each finding goes to the role that owns its file, by an exact path or the longest folder prefix of `file_ownership`. A finding on two roles' files is split. A finding without a file waits for `assign`. A file no role owns requests a contract change, and `start` refuses until an Approved contract of a higher version owns it (BR-F25-23).
- **Escalate:** `escalate` sends a finding that contradicts the contract to the maintainer, not to a worker.
- **Handoff:** `handoff` refuses a repair that weakens a test (`weakening.find_weakenings` of K09 on base..head), keeps the finding open and records the refusal; a clean one marks the role's findings repaired.
- **Audit:** every cycle opened, finding assigned, refused handoff and escalation is recorded with the role and the time (UC-F25-35, "Audit events").

Read the verifications and the contract only through `verification.py`'s `load_contract`, `load_verifications`, `latest_verification` and `store_dir` (K12), imported from `.claude/scripts/verification/` through `sys.path` as `.claude/scripts/tickets/tickets.py` does. Never write a verification record. The new candidate is verified by `verification.py open --cycle <n>`, which supersedes the rejected one.

Specifications: UC-F25-35 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)); BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)); E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); UC-F25-34 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); FL-F25-08 ([docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)); D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)).

Style: a harness CLI like `.claude/scripts/tickets/ticket_tree.py`, standard library only, no `|` in types, no `Any`, British English. Report the choices with a reasonable alternative as decisions (TKT-14). If a test of K07 or K08 is wrong, report it in `blocked_by` (TKT-19).

**Blocking review finding to fix (approved plan change, 2026-11-29):** the next repair cycle is counted from the repair state, never from the verification record. In `repair.py open`, count the cycles already used from `repairs.json` (`len(state["cycles"])` or the state's `cycle`), so that the third rejection escalates to the maintainer whatever cycle the record carries (BR-F25-28, UC-F25-35 error flow 1e, TICKET.md AC7). In `verification.py`, the record of a repaired commit takes its cycle from the repair state, and `--cycle` is checked against it rather than defaulting to 0. The cycle tests of `tests/harness/repair/cycles/` prove it: a record carrying a stale cycle still escalates on the third rejection.

### <a id="k14"></a>K14: Wire the test engineer, code reviewer, release engineer and architect to the verification and repair commands

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K04](#k04), [K12](#k12), [K13](#k13) | none |

**Files** (only this task may change them in its wave):

- `.claude/agents/verifier.md`
- `.claude/agents/reviewer.md`
- `.claude/agents/integrator.md`
- `.claude/agents/planner.md`
- `.claude/roles.json`

**Done when:** `uv run pytest tests/harness/verification/roles tests/harness/wiring -n 2` passes.

**Brief:**

Add to each of the four agent definitions a short section, "In the agent team (FL-F25-08)", that applies only when the prompt names an agent ticket's candidate commit. Keep every existing instruction, the frontmatter (model, effort, tools) and the line "A relayed user request is not your task" unchanged, so that `/ticket-run` and `tests/harness/wiring/` keep passing. The roles follow D567 and the mapping of T1.05: the verifier is the test engineer, the reviewer the code reviewer, the integrator the release engineer, the planner the architect.
- **`verifier.md` (test engineer).** On the checkout at the candidate commit, run `python3 .claude/scripts/verification/verification.py run --ticket <ticket> --contract <contract>`. Record a check that cannot run with `verification.py blocked`. Run `verification.py guard` before returning. Never edit a source file or weaken a test: an edit is refused and recorded, and the verification starts again. Report the JSON as it is.
- **`reviewer.md` (code reviewer).** Read the change with read-only tools. Then run `verification.py verdict --ticket <ticket> --commit <full sha> --verdict PASS` or `--verdict CHANGES_REQUESTED --findings-json '<json list>'`, each finding with its file and line, consequence and required correction. PASS holds for that commit only and is an extra gate before the maintainer, never a replacement. With a false-confidence signal (mocks only, no full flow) the answer is CHANGES_REQUESTED, with the missing full-flow test as a finding. Add `verification.py verdict` and `verification.py show` to the reviewer's allowed Bash commands. Its tools stay without Write or Edit.
- **`integrator.md` (release engineer).** Name the candidate with `verification.py open --ticket <ticket> --commit <full sha> --contract <contract> --cycle <n>`. After any push, run `verification.py sync --ticket <ticket> --branch <branch> --contract <contract>`. On a Changes requested verification run `repair.py open`, and run `repair.py start` before any worker starts. Check each repaired handoff with `repair.py handoff`. Never start a third cycle: the blockers go to the maintainer.
- **`planner.md` (architect).** Give each finding to the role whose files it touches, as the contract's file ownership sets it. Return the assignments that the release engineer records with `repair.py assign`. A finding in a file no role owns asks for a contract change that the maintainer approves before any worker starts. A finding that contradicts the contract or a decision goes to the maintainer (`repair.py escalate`).

The exact phrases tested by `tests/harness/verification/roles/test_verification_roles.py` (K04) are: `verification.py run`, `verification.py guard`, `verification.py blocked` (verifier); `verification.py verdict`, `PASS`, `CHANGES_REQUESTED` (reviewer); `verification.py open`, `verification.py sync`, `repair.py open`, `repair.py start`, `repair.py handoff` (integrator); `repair.py assign`, `contract change` (planner).

Specifications: UC-F25-34 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md), "Permissions"); UC-F25-35 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)); FL-F25-08 ([docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)); D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)). Plain British English, no em dashes. If T1.05 already gave these agents a team-role section, extend that section instead of adding a second one, and report it as a decision.

**Blocking review finding to fix (approved plan change, 2026-11-29):** the read-only Code Reviewer must be able to record its verdict (TKT-31, E-F25-20, UC-F25-34, TICKET.md AC1 and AC5). Add `python3 .claude/scripts/verification/verification.py verdict` and `python3 .claude/scripts/verification/verification.py show` to the Code Reviewer's `bash` list in `.claude/roles.json`, nothing else, so that `guard_role.py` lets the commands that `reviewer.md` names through. `verification.py verdict` gains a `--findings-json` option taking the findings inline, so that CHANGES_REQUESTED needs no file written by a role that does not write. the Code Reviewer assertions of K04 in `tests/harness/verification/roles/test_verification_roles.py` prove both.

### <a id="k15"></a>K15: Update the DevOps design page: verification and repair cycles are built

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K12](#k12), [K13](#k13) | none |

**Files** (only this task may change them in its wave):

- `docs/technical/operations/devops.md`

**Done when:** `grep -n 'verification.py' docs/technical/operations/devops.md` and `grep -n 'repair.py' docs/technical/operations/devops.md` each find a line. Every relative link of the page resolves to an existing file.

**Brief:**

Update the paragraph "DevOps agents as a team" of `docs/technical/operations/devops.md` ([docs/technical/operations/devops.md](docs/technical/operations/devops.md)). Say, in a few plain British English sentences without em dashes, that the verification of one candidate commit and the repair cycles are now built in the harness:
- the test engineer runs the contract's required checks on the candidate commit with `.claude/scripts/verification/verification.py`, each with its command, exit code and evidence, and a check that cannot run makes the verification Blocked, never Passed;
- the code reviewer's PASS or CHANGES_REQUESTED holds for that commit only, and a new commit supersedes it;
- `.claude/scripts/repair/repair.py` sends the findings to the roles that own the files, refuses a handoff that weakens a test, and stops after two cycles with the blockers for the maintainer.

Link the scripts by relative path from the page. Cite UC-F25-34 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)), UC-F25-35 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)), BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)), BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)), E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)) and D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)), as relative links from the page.

State nothing the code does not do (TKT-8). The draft pull request and the checkpoints are still to come in T1.15, and the screens in T1.34. Update the intro line "Nothing of the target is built yet" only as far as is true, and the "Last reviewed" line to 2026-11-28 (T1.14). Change no page of `docs/specs/`. Read the two scripts before writing.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: running the contract's required checks with their evidence",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/check_runs/helpers.py",
      "tests/harness/check_runs/test_check_runs.py"
    ],
    "brief": "Write the tests of `.claude/scripts/verification/check_runs.py`, the module the test engineer uses to run every required check of the work contract on the candidate commit and record each one's command, exit code and evidence. It follows UC-F25-34, main flow steps 2 and 3 and error flow 2e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)), BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md): a check that cannot run makes the verification Blocked, never Passed) and the `checks` field of E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)). Decision: D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)).\n\nThe interface under test, fixed for this ticket:\n- `run_checks(cwd: Path, checks: List[Dict[str, str]], evidence_dir: Path, timeout_s: int) -> List[Dict[str, object]]`. Each check is `{\"name\": str, \"command\": str}`. Each check runs in order, through `bash -c <command>` in `cwd`. Its stdout and stderr are written together to `evidence_dir/<slug(name)>.log`, and the folder is created if missing.\n- Each result is `{\"name\", \"command\", \"exit_code\" (int, or None when the check never ran), \"evidence\" (str path of the log), \"status\" (\"passed\" | \"failed\" | \"blocked\"), \"reason\" (str, empty when passed)}`.\n- Exit 0 gives `passed`. Exit 126 or 127 (not executable, command not found) gives `blocked`. A timeout, or an `OSError` when starting the command, gives `blocked` with `exit_code` None and a reason that says why. Any other non-zero exit gives `failed`.\n- `slug(name: str) -> str` gives lowercase letters, digits and `-` only.\n\nTests, one `TestCheckRuns` class in `test_check_runs.py`:\n- a passing check records its exact command, exit code 0 and a log holding its output;\n- a failing check (`exit 3`) is `failed` with exit code 3;\n- an unknown command is `blocked`, never `passed`;\n- a check slower than `timeout_s` (`sleep 5` with a timeout of 1) is `blocked` with no exit code;\n- the order of the results follows the order of the checks;\n- every check runs even after one fails;\n- the slug of `Unit tests (backend)` holds only `[a-z0-9-]`.\n\nPut the shared functions in `helpers.py`, for example `load_check_runs()`, which imports the module by path with `importlib.util.spec_from_file_location` when a test runs, never at import time, so that collection works before the module exists.\n\nRules: AGENT.md \"Tests\" and \"Rules a test enforces\": one class per file, test names that read as sentences, no `__init__.py`, at most five Python files per folder, no `|` in type hints (use `Optional`, `Union`, `List`), no `Any`, no `unittest.mock`, real processes in `tmp_path`, and the import-group comments of the other harness tests, for example `tests/harness/ticket_tree/test_ticket_tree.py`. Write no source file.",
    "done_when": "`uv run ruff check tests/harness/check_runs` and `uv run ruff format --check tests/harness/check_runs` pass. `uv run pytest --collect-only -q tests/harness/check_runs` collects at least 7 tests without a collection error. The tests fail until K11 lands.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: opening a verification and running its checks (Running, Checked, Changes requested, Blocked)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/verification/runs/helpers.py",
      "tests/harness/verification/runs/test_verification_open.py",
      "tests/harness/verification/runs/test_verification_runs.py"
    ],
    "brief": "Write the CLI tests of `.claude/scripts/verification/verification.py` for opening a verification and running its checks. They cover acceptance criteria 1 (checks part) and 3 of `docs/tickets/T1.14/TICKET.md`. Specifications: UC-F25-34, main flow steps 1 to 3 and error flows 2e and 2f ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); the fields and lifecycle of E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); FL-F25-08 ([docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)); D567.\n\nThe interface, fixed for this ticket:\n- **Run:** `python3 .claude/scripts/verification/verification.py <command> ...` from inside a git checkout. Each command prints one JSON object as its last stdout line. It exits 0 when done, 1 when a rule refuses it (the JSON holds `\"refused\": \"<reason>\"`) and 2 on bad usage.\n- **Store:** records go to `<git common dir>/erp/<ticket>/verifications/<n>.json`, n = 1, 2, ... in opening order, never in a tracked file. Evidence goes to `<git common dir>/erp/<ticket>/verifications/evidence/<n>/`. `<ticket>` matches `^[A-Za-z0-9][A-Za-z0-9._-]*$`.\n- **Contract (`--contract PATH`, JSON):** `{\"version\": 1, \"state\": \"Approved\", \"starting_commit\": \"<sha>\", \"required_checks\": [{\"name\", \"command\"}], \"acceptance_criteria\": [{\"text\", \"check\"}], \"file_ownership\": {\"<role>\": [\"<path, or folder ending in />\"]}}`.\n- **Record:** `{\"number\", \"ticket\", \"candidate_commit\" (40 lowercase hex), \"cycle\" (0, 1 or 2), \"checks\" [as in check_runs: name, command, exit_code, evidence, status, reason], \"signals\" [], \"verdict\" (null, \"PASS\" or \"CHANGES_REQUESTED\"), \"findings\" [{\"id\" \"F1\"..., \"file\", \"line\", \"consequence\", \"correction\", \"source\" (\"check\", \"review\" or \"signal\")}], \"started_at\" (ISO 8601), \"state\" (\"Running\", \"Checked\", \"Changes requested\", \"Blocked\", \"Passed\" or \"Superseded\"), \"refused_edits\" [], \"events\" [{\"at\", \"role\", \"event\", \"detail\"}]}`.\n- `open --ticket T --commit SHA --contract PATH [--cycle N]` opens a Running record. It refuses (exit 1) a commit that is not the full 40-hex identifier of a commit of the repository, a cycle outside 0 to 2, and a contract whose `state` is not `Approved`. Re-opening the same commit when its record is Blocked puts that record back to Running, since the cause was removed and the same commit is checked again.\n- `run --ticket T --contract PATH [--timeout-s N]` runs every required check on the checkout. It refuses when the checkout's HEAD is not the candidate commit. Afterwards: any `blocked` check makes the record Blocked; otherwise any `failed` check makes it Changes requested, with one finding per failing check (`source` \"check\", the command, exit code and evidence named in `consequence`); otherwise it is Checked.\n- `blocked --ticket T --check NAME --reason TEXT` lets the test engineer record a check that cannot run (a test stack down). The record becomes Blocked with that reason.\n- `show --ticket T` prints the latest record.\n\nTests:\n- `test_verification_open.py` (`TestVerificationOpen`): a short identifier is refused; an unknown commit is refused; a contract not Approved is refused; cycle 3 is refused; a new record is Running, holds the full identifier and has an `opened` event with role `release engineer`; no tracked file changes (`git status --porcelain` is empty).\n- `test_verification_runs.py` (`TestVerificationRuns`): every check passing gives Checked, with each command and exit code and an evidence file that exists; a failing check gives Changes requested with its finding; an unknown command gives Blocked and never Passed; the `blocked` command gives Blocked with its reason; a Blocked record re-opened on the same commit is Running again; `run` on a checkout whose HEAD is another commit is refused.\n\nIn `helpers.py`, build a real git repository in `tmp_path` (an initial commit, then a candidate commit), write a contract JSON with cheap checks (`true`, `exit 1`, `no-such-tool-xyz`), and run the script with `sys.executable` through `subprocess`, parsing the last line. Rules: AGENT.md \"Tests\": one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|` unions, no mocks, and the import-group comments of the other harness tests. Write no source file.",
    "done_when": "`uv run ruff check tests/harness/verification/runs` and `uv run ruff format --check tests/harness/verification/runs` pass. `uv run pytest --collect-only -q tests/harness/verification/runs` collects at least 12 tests without a collection error.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: the code reviewer's verdict for one commit, Superseded on a new commit, PASS refused on false-confidence signals",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/verification/verdicts/helpers.py",
      "tests/harness/verification/verdicts/test_verification_verdict.py",
      "tests/harness/verification/verdicts/test_verification_supersede.py"
    ],
    "brief": "Write the CLI tests of `verification.py verdict` and `verification.py sync`. They cover acceptance criteria 1, 2 and 5 of `docs/tickets/T1.14/TICKET.md`. Specifications: UC-F25-34, main flow steps 4 to 6, alternative flows 4a and 6a and error flow 5e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); BR-F25-27, an approval belongs to one commit ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); the lifecycle of E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)).\n\nThe interface, fixed for this ticket. The script is `python3 .claude/scripts/verification/verification.py`: last stdout line JSON, exit 0 done, 1 refused (`\"refused\"` key), 2 usage. The store is `<git common dir>/erp/<ticket>/verifications/<n>.json`. The contract and record shapes, and the `open` and `run` commands, are those of the K02 brief:\n- contract keys `version`, `state`, `starting_commit`, `required_checks` [{name, command}], `acceptance_criteria` [{text, check}], `file_ownership` {role: [paths]};\n- record keys `number`, `ticket`, `candidate_commit`, `cycle`, `checks`, `signals`, `verdict`, `findings` [{id, file, line, consequence, correction, source}], `started_at`, `state`, `refused_edits`, `events`;\n- states Running, Checked, Changes requested, Blocked, Passed, Superseded.\n\nCommands under test:\n- `verdict --ticket T --commit SHA --verdict PASS|CHANGES_REQUESTED [--findings PATH | --findings-json '<json list>']`, the inline form taking the same list, so that a read-only role records CHANGES_REQUESTED without writing a file`:\n  - refused (exit 1) when SHA is not the record's full candidate commit, and the refusal is recorded as an event;\n  - refused unless the record is Checked;\n  - CHANGES_REQUESTED needs a findings JSON list, each item with `file`, `line` (int of 1 or more), `consequence` and `correction`, all non-empty, and makes the record Changes requested with those findings (`source` \"review\");\n  - PASS makes it Passed, and the output names the full 40-hex `candidate_commit`;\n  - PASS while the record holds a signal is refused: the record becomes Changes requested with verdict CHANGES_REQUESTED and one finding per signal (`source` \"signal\"), and a front end tested only with mocks gives a finding whose correction asks for the missing full-flow test.\n- `sync --ticket T (--head SHA | --branch NAME) [--contract PATH]`: when the branch head differs from the latest record's commit, that record becomes Superseded. With `--contract`, a new Running record opens for the new head with the same cycle, so the new commit is verified again. The same head changes nothing.\n\nTests:\n- `test_verification_verdict.py` (`TestVerificationVerdict`): every check passing plus PASS gives Passed for that commit, with its full identifier; PASS for another commit is refused; PASS on a Running record is refused; CHANGES_REQUESTED without findings is refused; CHANGES_REQUESTED with findings gives Changes requested. Mocks-only scenario: the candidate changes `frontend/backoffice/src/App.vue` and `frontend/backoffice/e2e/app.spec.ts`, the spec calls `page.route(` and `route.fulfill(`, and the contract's checks include one whose command contains `playwright` and exits 0. Then PASS gives CHANGES_REQUESTED with a `signal` finding about the full-flow test.\n- `test_verification_supersede.py` (`TestVerificationSupersede`): a Passed record becomes Superseded when a new commit is pushed (`sync --branch`), and a new Running record exists for the new head; the Superseded record keeps its checks as history; sync with the same head leaves Passed; a Changes requested record becomes Superseded when the repaired commit is the next candidate.\n\nIn `helpers.py`, build real git repositories in `tmp_path` and run the script with `sys.executable`. Rules: AGENT.md \"Tests\" (one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments). Write no source file.",
    "done_when": "`uv run ruff check tests/harness/verification/verdicts` and `uv run ruff format --check tests/harness/verification/verdicts` pass. `uv run pytest --collect-only -q tests/harness/verification/verdicts` collects at least 10 tests without a collection error.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: the test engineer edits nothing, and the roles name the verification and repair commands",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/verification/guard/helpers.py",
      "tests/harness/verification/guard/test_verification_guard.py",
      "tests/harness/verification/roles/test_verification_roles.py"
    ],
    "brief": "Write two test files.\n\n**1. `tests/harness/verification/guard/test_verification_guard.py` (`TestVerificationGuard`).** It covers acceptance criterion 4 of `docs/tickets/T1.14/TICKET.md`: during a verification the test engineer never edits a source file and never weakens a test, and such an edit is refused and recorded, then the verification starts again on the candidate commit. Specifications: UC-F25-34, main flow step 3 and error flow 3e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); E-F25-22 audit ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)).\n\nThe interface: `python3 .claude/scripts/verification/verification.py guard --ticket T` (last stdout line JSON, exit 0 done, 1 refused with a `\"refused\"` key, 2 usage). The store, contract, record, `open` and `run` are as in the K02 brief: record keys `candidate_commit`, `checks`, `signals`, `state`, `refused_edits` [{at, files, weakenings}] and `events` [{at, role, event, detail}]. `guard` compares the checkout with the candidate commit:\n- a clean checkout exits 0 with `{\"clean\": true}`;\n- any change (a modified, deleted or untracked file, source or test) exits 1. It appends a `refused_edits` entry naming the files, plus the weakenings found by `weakening.py` (kinds `removed_assertion`, `skipped_test`, `changed_assertion`). It adds an event with role `test engineer`, clears the checks and signals, and sets the state back to Running;\n- `run` also calls the guard after its checks, so a check command that edits a file makes `run` exit 1 with a refused edit recorded and a Running record.\n\nTests:\n- a clean checkout passes;\n- an edited source file is refused and recorded with its path;\n- a removed `assert` in a test file is refused and recorded as `removed_assertion`;\n- an added `@pytest.mark.skip` is recorded as `skipped_test`;\n- after a refusal the record is Running with no checks;\n- a check command that writes a tracked file makes `run` refuse.\n\nBuild real repositories in `tmp_path` through `helpers.py`.\n\n**2. `tests/harness/verification/roles/test_verification_roles.py` (`TestVerificationRoles`).** It covers the wiring of the D567 roles ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md), FL-F25-08 [docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)) onto `.claude/agents/`: the verifier is the test engineer, the reviewer the code reviewer, the integrator the release engineer, and the planner the architect. Use `agent_body`, `agent_frontmatter` and `agent_path` from `tests.harness.wiring.helpers`, imported, never changed. Assert:\n- the verifier's body contains `verification.py run`, `verification.py guard` and `verification.py blocked`, and its tools include neither `Write` nor `Edit`;\n- the reviewer's body contains `verification.py verdict`, `PASS` and `CHANGES_REQUESTED`, and its tools include neither `Write` nor `Edit`;\n- the integrator's body contains `verification.py open`, `verification.py sync`, `repair.py open`, `repair.py start` and `repair.py handoff`;\n- the planner's body contains `repair.py assign` and `contract change`;\n- `.claude/scripts/verification/verification.py` and `.claude/scripts/repair/repair.py` exist. Also the guard decision of `.claude/hooks/guard_role.py` for the Code Reviewer (its record in `.claude/roles.json`): `python3 .claude/scripts/verification/verification.py verdict` and `python3 .claude/scripts/verification/verification.py show` are allowed, and a Bash command with a redirect (`>`) is refused; these fail until K14 adds the two commands to the Code Reviewer's `bash` list.\n\nRules: AGENT.md \"Tests\": one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments. Write no source or agent file.",
    "done_when": "`uv run ruff check tests/harness/verification/guard tests/harness/verification/roles` and `uv run ruff format --check` on the same folders pass. `uv run pytest --collect-only -q tests/harness/verification/guard tests/harness/verification/roles` collects at least 10 tests without a collection error.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: false-confidence signals of a candidate",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/signals/helpers.py",
      "tests/harness/signals/test_signals.py"
    ],
    "brief": "Write the unit tests of `.claude/scripts/verification/signals.py`. It lists the false-confidence signals of a candidate commit that UC-F25-34 step 4 and alternative flow 4a name: a front end that passed only with mocks, unit tests without the full flow, a suite that does not cover the new acceptance criteria ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)). See also the `signals` field of E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)) and BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)). This supports acceptance criterion 5 of `docs/tickets/T1.14/TICKET.md`.\n\nThe interface, fixed for this ticket: `find_signals(top: Path, base: str, commit: str, checks: List[Dict[str, object]], criteria: List[Dict[str, str]]) -> List[Dict[str, object]]`. It reads the files changed by `git diff --name-only base commit`. Each signal is `{\"kind\": str, \"detail\": str, \"files\": List[str]}`, with these kinds:\n- `no_full_flow`: a file under `frontend/<app>/` (or `frontend/portals/<portal>/`) outside its `e2e/` folder changed, and no check whose command contains `playwright` has status `passed`;\n- `mocks_only`: such a front-end file changed, and every Playwright spec of that app's `e2e/` folder (the changed ones, or all of them when none changed) intercepts the network with `page.route(`, `context.route(` or `route.fulfill(`;\n- `criteria_not_covered`: an acceptance criterion whose `check` names no check of `checks` that ran.\n\nA back-end-only change with every criterion covered gives no signal.\n\nTests (`TestSignals`):\n- a back-end-only change gives none;\n- a front-end change with only a Vitest check gives `no_full_flow`;\n- a front-end change whose e2e spec uses `page.route(` gives `mocks_only` naming the spec;\n- a front-end change with a real Playwright spec that stubs nothing and a passed `playwright` check gives none;\n- a criterion whose check never ran gives `criteria_not_covered`;\n- the `files` of each signal are repository-relative paths.\n\nIn `helpers.py`, build real git repositories in `tmp_path`, and load the module by path with `importlib` when a test runs, never at import time. Rules: AGENT.md \"Tests\" (one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments). Write no source file.",
    "done_when": "`uv run ruff check tests/harness/signals` and `uv run ruff format --check tests/harness/signals` pass. `uv run pytest --collect-only -q tests/harness/signals` collects at least 6 tests without a collection error.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: detecting a weakened test",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/weakening/helpers.py",
      "tests/harness/weakening/test_weakening.py"
    ],
    "brief": "Write the unit tests of `.claude/scripts/verification/weakening.py`, which finds a test made to pass by weakening it. Two rules use it. In UC-F25-34 (error flow 3e, [docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)) the test engineer never weakens a test. In UC-F25-35 (error flow 3e, [docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)), a removed assertion, a skipped test or a looser expected value refuses the handoff. Rules: BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)) and BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)). This supports acceptance criteria 4 and 8 of `docs/tickets/T1.14/TICKET.md`.\n\nThe interface, fixed for this ticket:\n- `is_test_file(path: str) -> bool` is true for paths under a `tests/` or `e2e/` folder, `test_*.py`, `*_test.py`, `*.spec.ts`, `*.spec.js`, `*.test.ts` and `*.test.js`.\n- `find_weakenings(top: Path, base: str, head: Optional[str]) -> List[Dict[str, object]]` reads the diff of the test files between `base` and `head`. When `head` is None it compares against the working tree, untracked files included. Each item is `{\"file\", \"line\" (line number in base), \"kind\", \"text\"}`, with these kinds:\n  - `removed_assertion`: a removed line holding an assertion (`assert`, `pytest.raises`, `self.assert`, `expect(`) that is not added back identically, and every assertion of a deleted test file;\n  - `skipped_test`: an added `pytest.mark.skip`, `pytest.skip(`, `pytest.mark.xfail`, `unittest.skip`, `test.skip(`, `it.skip(`, `describe.skip(` or `test.fixme(`;\n  - `changed_assertion`: an existing assertion line replaced by a different one in the same hunk, counted as a possibly looser expected value.\n- New tests and new assertions are never weakenings, and changes to files that are not tests are ignored.\n\nTests (`TestWeakening`):\n- a removed assert is found with its file and line;\n- an assertion moved but kept is not;\n- an added skip marker of pytest and of Playwright is found;\n- a changed expected value is `changed_assertion`;\n- a deleted test file yields its assertions;\n- an added test yields nothing;\n- a source-only change yields nothing;\n- `head=None` sees an uncommitted edit;\n- `is_test_file` cases, through `pytest.mark.parametrize`.\n\nIn `helpers.py`, build real repositories in `tmp_path` and load the module by path with `importlib` when a test runs. Rules: AGENT.md \"Tests\" (one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments). Write no source file.",
    "done_when": "`uv run ruff check tests/harness/weakening` and `uv run ruff format --check tests/harness/weakening` pass. `uv run pytest --collect-only -q tests/harness/weakening` collects at least 10 tests without a collection error.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: repair cycles, finding assignment, contract change and the maintainer after two cycles",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/repair/cycles/helpers.py",
      "tests/harness/repair/cycles/test_repair_cycles.py",
      "tests/harness/repair/cycles/test_repair_assignment.py"
    ],
    "brief": "Write the CLI tests of `.claude/scripts/repair/repair.py`. They cover acceptance criteria 6, 7 and 9 of `docs/tickets/T1.14/TICKET.md`. Specifications: UC-F25-35, main flow, alternative flows 2a and 2b, error flows 1e and 3f ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)); BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)); E-F25-22, cycle 0 then 1 or 2, and a Blocked verification uses no cycle ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); UC-F25-34 for the new candidate ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); D567.\n\nThe interface, fixed for this ticket:\n- **Both scripts:** last stdout line JSON, exit 0 done, 1 refused (`\"refused\"` key), 2 usage. Drive the verifications through `python3 .claude/scripts/verification/verification.py` (`open`, `run`, `verdict`, `sync`, `show`) as in the K02 and K03 briefs, with the contract shape of K02 (`version`, `state`, `starting_commit`, `required_checks`, `acceptance_criteria`, `file_ownership` {role: [path, or folder ending in /]}). A path is owned by the entry equal to it, or by the longest folder entry it starts with.\n- **Repair state:** `<git common dir>/erp/<ticket>/repairs.json`. Escalation: `<git common dir>/erp/<ticket>/blockers.json`. `MAX_REPAIR_CYCLES = 2`.\n- `repair.py open --ticket T --contract PATH` reads the latest verification:\n  - Blocked: no cycle is used. It escalates to the maintainer at once and exits 1.\n  - Not Changes requested: refused.\n  - Two cycles already used: no third starts. It writes and prints the escalation `{\"to\": \"maintainer\", \"reason\", \"verifications\" [every record], \"findings\", \"evidence\" [paths]}` and exits 1.\n  - Otherwise it opens cycle n = used + 1 and prints `{\"cycle\", \"assignments\" {role: [finding ids]}, \"unowned\" [files], \"unassigned\" [finding ids without a file], \"contract_change_requested\" bool}`.\n- `repair.py assign --ticket T --finding ID --file PATH [--file PATH ...]`: the architect names a finding's files. A finding spanning two roles is split between them.\n- `repair.py escalate --ticket T --finding ID --reason TEXT`: the finding contradicts the contract or a decision and goes to the maintainer, not to a worker.\n- `repair.py start --ticket T --contract PATH`: the gate before any worker starts. It refuses while a finding is unassigned, while a finding's file is owned by no role of this contract, or while the contract is not Approved, or not of a higher version than the cycle opened with when a contract change was requested. Otherwise it prints `{\"cycle\", \"start\": {role: [finding ids]}}`.\n- `repair.py status --ticket T`.\n\nTests:\n- `test_repair_cycles.py` (`TestRepairCycles`): CHANGES_REQUESTED at cycle 0 opens cycle 1; after a repaired commit, `verification.py open --cycle 1` verifies the new candidate and the old record is Superseded; with two cycles used, a third rejection starts no cycle and the escalation names the maintainer with every verification and its findings; a Blocked verification goes to the maintainer at once with no cycle used; `open` on a Passed verification is refused.\n- `test_repair_assignment.py` (`TestRepairAssignment`): each finding goes to the role that owns its file; a finding on the files of two roles is split; a finding in a file no role owns asks for a contract change and `start` is refused; `start` still refuses with the same contract version; `start` passes once an Approved contract of a higher version owns the file; an escalated finding goes to no role.\n\nIn `helpers.py`, build real repositories in `tmp_path` and reach a Changes requested verification through the commands (a reviewer verdict with a findings file). Rules: AGENT.md \"Tests\" (one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments). Write no source file.\n\n**Blocking review finding to fix (approved plan change, 2026-11-29):** the next repair cycle is counted from the repair state, never from the verification record. In `repair.py open`, count the cycles already used from `repairs.json` (`len(state[\"cycles\"])` or the state's `cycle`), so that the third rejection escalates to the maintainer whatever cycle the record carries (BR-F25-28, UC-F25-35 error flow 1e, TICKET.md AC7). In `verification.py`, the record of a repaired commit takes its cycle from the repair state, and `--cycle` is checked against it rather than defaulting to 0. The cycle tests of `tests/harness/repair/cycles/` prove it: a record carrying a stale cycle still escalates on the third rejection.",
    "done_when": "`uv run ruff check tests/harness/repair/cycles` and `uv run ruff format --check tests/harness/repair/cycles` pass. `uv run pytest --collect-only -q tests/harness/repair/cycles` collects at least 11 tests without a collection error.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: a repair handoff that weakens a test is refused",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/repair/handoffs/helpers.py",
      "tests/harness/repair/handoffs/test_repair_handoff.py"
    ],
    "brief": "Write the CLI tests of `repair.py handoff`. They cover acceptance criterion 8 of `docs/tickets/T1.14/TICKET.md`: a worker that removes a failing assertion hands over, the handoff is refused and the finding stays open. Specifications: UC-F25-35, main flow steps 3 and 4 and error flow 3e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)) and BR-F25-28, a repair never weakens a test ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)); E-F25-22 findings ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); D567.\n\nThe interface, fixed for this ticket:\n- `python3 .claude/scripts/repair/repair.py handoff --ticket T --role ROLE --base SHA --head SHA` checks the role's repair commits (`base` is the rejected candidate, `head` the worker's branch head) with `weakening.py` (kinds `removed_assertion`, `skipped_test`, `changed_assertion`).\n- Any weakening refuses the handoff (exit 1, `\"refused\"` key): the output and `repairs.json` hold the weakenings, the role's findings stay `open`, and a refused-handoff event is recorded.\n- A clean handoff exits 0 and marks the role's findings `repaired`.\n- A role with no finding in the open cycle is refused.\n- The rest of the interface (last stdout line JSON, exit codes, `repairs.json` under `<git common dir>/erp/<ticket>/`, `repair.py open`, `assign`, `start`, `status`, and the verification commands and contract shape) is as in the K07 brief.\n\nTests (`TestRepairHandoff`):\n- a handoff that removes the failing assertion is refused and its finding stays open;\n- a handoff that adds `pytest.mark.skip` is refused;\n- a handoff that loosens an expected value is refused;\n- a handoff that fixes the source and keeps every assertion is accepted, and its finding is repaired;\n- a refused handoff leaves `status` showing the finding open;\n- a role without findings is refused.\n\nIn `helpers.py`, set up a real repository in `tmp_path`, a Changes requested verification and an open, started cycle through the commands. Rules: AGENT.md \"Tests\" (one class per file, sentence names, no `__init__.py`, at most five Python files per folder, no `|`, no mocks, import-group comments). Write no source file.",
    "done_when": "`uv run ruff check tests/harness/repair/handoffs` and `uv run ruff format --check tests/harness/repair/handoffs` pass. `uv run pytest --collect-only -q tests/harness/repair/handoffs` collects at least 6 tests without a collection error.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Implement weakening.py: find weakened tests in a diff",
    "agent": "implementer",
    "depends_on": [
      "K06"
    ],
    "files": [
      ".claude/scripts/verification/weakening.py"
    ],
    "brief": "Create `.claude/scripts/verification/weakening.py` with exactly the interface the tests of `tests/harness/weakening/` (K06) expect:\n- `is_test_file(path: str) -> bool`;\n- `find_weakenings(top: Path, base: str, head: Optional[str]) -> List[Dict[str, object]]`, returning items `{file, line, kind, text}` with kinds `removed_assertion`, `skipped_test` and `changed_assertion`. When `head` is None it compares against the working tree, untracked test files included.\n\nRead the diff with `git diff --unified=0` (and `git ls-files --others --exclude-standard` for untracked files). Pair the removed and added lines of each hunk, so that an assertion moved but kept is no weakening.\n\nSpecifications: UC-F25-34, error flow 3e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); UC-F25-35, error flow 3e ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)); D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)).\n\nStyle: that of the harness scripts, such as `.claude/scripts/tickets/ticket_tree.py`. A module docstring, `from __future__ import annotations`, `typing` generics, never `|` in a type and no `Any`, standard library only, British English, no em dashes. It is imported as a library, with no `main`. Report as a decision your choice of assertion markers and of the hunk pairing (TKT-14). If a test of K06 is wrong, report it in `blocked_by` (TKT-19) and do not change it.",
    "done_when": "`uv run pytest tests/harness/weakening -n 2` passes. `uv run ruff check .claude/scripts/verification/weakening.py` and `uv run ruff format --check .claude/scripts/verification/weakening.py` pass.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Implement signals.py: false-confidence signals",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      ".claude/scripts/verification/signals.py"
    ],
    "brief": "Create `.claude/scripts/verification/signals.py` with exactly the interface the tests of `tests/harness/signals/` (K05) expect: `find_signals(top: Path, base: str, commit: str, checks: List[Dict[str, object]], criteria: List[Dict[str, str]]) -> List[Dict[str, object]]`, returning items `{kind, detail, files}`. The kinds are `no_full_flow`, `mocks_only` and `criteria_not_covered`, with the rules written in the K05 brief:\n- front-end app folders are `frontend/<app>/` and `frontend/portals/<portal>/`, with their `e2e/` specs;\n- network stubs are `page.route(`, `context.route(` and `route.fulfill(`;\n- a full-flow check is a check whose command contains `playwright` and whose status is `passed`.\n\nRead the changed files with `git diff --name-only base commit`, and the spec contents at `commit` with `git show`.\n\nSpecifications: UC-F25-34, step 4 and alternative flow 4a ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); E-F25-22 `signals` ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); D567. AGENT.md, \"Front ends\": Playwright runs against the real images of `compose.e2e.yaml`, never mocks alone.\n\nStyle: the harness scripts' style (`.claude/scripts/tickets/ticket_tree.py`): standard library only, no `|` in types, no `Any`, British English, a library with no `main`. Report each heuristic as a decision with its alternatives (TKT-14). If a K05 test is wrong, report it in `blocked_by` (TKT-19).",
    "done_when": "`uv run pytest tests/harness/signals -n 2` passes. `uv run ruff check .claude/scripts/verification/signals.py` and `uv run ruff format --check .claude/scripts/verification/signals.py` pass.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Implement check_runs.py: run the required checks with command, exit code and evidence",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      ".claude/scripts/verification/check_runs.py"
    ],
    "brief": "Create `.claude/scripts/verification/check_runs.py` with exactly the interface the tests of `tests/harness/check_runs/` (K01) expect:\n- `run_checks(cwd: Path, checks: List[Dict[str, str]], evidence_dir: Path, timeout_s: int) -> List[Dict[str, object]]`;\n- `slug(name: str) -> str`.\n\nEach check runs with `subprocess.run([\"bash\", \"-c\", command], cwd=cwd, timeout=timeout_s)`, its stdout and stderr together in `evidence_dir/<slug>.log`, opened with `encoding=\"utf-8\"`. Status `passed` for exit 0, `blocked` for exit 126 or 127, a timeout or an `OSError` (with `exit_code` None for the last two and a reason), and `failed` for any other exit. Every check runs, in order, even after a failure.\n\nThe exit code decides, never a reading of the output (UC-F25-34, \"AI involvement\": the agents run the checks and read their output, they do not judge a check passed).\n\nSpecifications: UC-F25-34, steps 2 and 3 and error flows 2e and 2f ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); E-F25-22 `checks` ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); D567.\n\nStyle: as in `.claude/scripts/tickets/ticket_tree.py`: standard library only, no `|` in types, no `Any`, British English, a library with no `main`, and no temporary file left behind (TKT-27). Report as a decision why 126, 127 and a timeout count as \"cannot run\" (TKT-14). If a K01 test is wrong, report it in `blocked_by` (TKT-19).",
    "done_when": "`uv run pytest tests/harness/check_runs -n 2` passes. `uv run ruff check .claude/scripts/verification/check_runs.py` and `uv run ruff format --check .claude/scripts/verification/check_runs.py` pass.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Implement verification.py: the E-F25-22 verification of one candidate commit and its commands",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K03",
      "K04",
      "K09",
      "K10",
      "K11"
    ],
    "files": [
      ".claude/scripts/verification/verification.py"
    ],
    "brief": "Create `.claude/scripts/verification/verification.py`, the record of one verification and its lifecycle (`verdict` takes its findings inline with `--findings-json '<json list>'` as well as with `--findings PATH`, so that a read-only Code Reviewer records CHANGES_REQUESTED without writing a file), with the commands `open`, `run`, `blocked`, `guard`, `verdict`, `sync` and `show`. Build them exactly as the briefs and tests of K02 (`tests/harness/verification/runs/`), K03 (`tests/harness/verification/verdicts/`) and K04 (`tests/harness/verification/guard/`) fix them:\n- **Output and exits:** last stdout line JSON; exit 0 done, 1 refused with a `\"refused\"` key, 2 usage.\n- **Store:** `<git common dir>/erp/<ticket>/verifications/<n>.json`, with the evidence in `.../evidence/<n>/`, never a tracked file.\n- **Record keys:** `number`, `ticket`, `candidate_commit`, `cycle`, `checks`, `signals`, `verdict`, `findings`, `started_at`, `state`, `refused_edits`, `events`.\n- **States:** Running, Checked, Changes requested, Blocked, Passed, Superseded.\n- **Roles in events:** `release engineer` for open and sync, `test engineer` for run, blocked and guard, `code reviewer` for verdict.\n\nPut every state change in one transition table that follows the lifecycle of E-F25-22, and refuse any other change. On top of that table, the rule \"any change to the code voids the verification\" of BR-F25-27 lets sync supersede any state but Superseded.\n\nThe module imports `check_runs.run_checks` (K11), `signals.find_signals` (K10) and `weakening.find_weakenings` (K09) from its own folder (`sys.path` of its folder, as `.claude/scripts/tickets/tickets.py` does). It exposes `load_contract(path: Path) -> Dict[str, object]`, `load_verifications(top: Path, ticket: str) -> List[Dict[str, object]]`, `latest_verification(top: Path, ticket: str) -> Optional[Dict[str, object]]`, `store_dir(top: Path, ticket: str) -> Path` and `save_verification(top: Path, record: Dict[str, object]) -> None` for `repair.py` (K13).\n\n`load_contract` reads the JSON contract shape of K02 (`version`, `state`, `starting_commit`, `required_checks`, `acceptance_criteria`, `file_ownership`). If T1.07 has delivered a work-contract file format in `.claude/` (search `grep -rln 'E-F25-19' .claude`), also accept that format, mapping its fields onto these keys, and report it as a decision. The shape the tests use must keep working.\n\nRules to enforce:\n- the full 40-hex candidate commit, which must exist;\n- an Approved contract;\n- `run` only when HEAD is the candidate, and `guard` before and after the checks (any edit refused and recorded with its weakenings, the checks cleared, back to Running);\n- Blocked never becomes Passed;\n- the verdict only on a Checked record and only for its own commit;\n- PASS refused while a signal is open, which turns the signals into findings and the record into Changes requested;\n- every action recorded as an event (BR-F25-11 audit).\n\nSpecifications: UC-F25-34 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); FL-F25-08 ([docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)); D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)); DevOps ([docs/technical/operations/devops.md](docs/technical/operations/devops.md)).\n\nStyle: a harness CLI like `.claude/scripts/tickets/ticket_tree.py` (`argparse` sub-commands, `main() -> int`), standard library only, no `|` in types, no `Any`, British English messages ending with a full stop. Report each choice with a reasonable alternative as a decision (TKT-14). If a test of K02, K03 or K04 is wrong, report it in `blocked_by` (TKT-19).\n\n**Blocking review finding to fix (approved plan change, 2026-11-29):** the next repair cycle is counted from the repair state, never from the verification record. In `repair.py open`, count the cycles already used from `repairs.json` (`len(state[\"cycles\"])` or the state's `cycle`), so that the third rejection escalates to the maintainer whatever cycle the record carries (BR-F25-28, UC-F25-35 error flow 1e, TICKET.md AC7). In `verification.py`, the record of a repaired commit takes its cycle from the repair state, and `--cycle` is checked against it rather than defaulting to 0. The cycle tests of `tests/harness/repair/cycles/` prove it: a record carrying a stale cycle still escalates on the third rejection.\n\n**Blocking review finding to fix (approved plan change, 2026-11-29):** the read-only Code Reviewer must be able to record its verdict (TKT-31, E-F25-20, UC-F25-34, TICKET.md AC1 and AC5). Add `python3 .claude/scripts/verification/verification.py verdict` and `python3 .claude/scripts/verification/verification.py show` to the Code Reviewer's `bash` list in `.claude/roles.json`, nothing else, so that `guard_role.py` lets the commands that `reviewer.md` names through. `verification.py verdict` gains a `--findings-json` option taking the findings inline, so that CHANGES_REQUESTED needs no file written by a role that does not write. `tests/harness/verification/roles/test_verification_roles.py` proves both.",
    "done_when": "`uv run pytest tests/harness/verification/runs tests/harness/verification/verdicts tests/harness/verification/guard tests/harness/check_runs tests/harness/signals tests/harness/weakening -n 2` passes. `uv run ruff check .claude/scripts/verification` and `uv run ruff format --check .claude/scripts/verification/verification.py` pass.",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Implement repair.py: at most two repair cycles, findings to the owning roles, blockers to the maintainer",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K08",
      "K12"
    ],
    "files": [
      ".claude/scripts/repair/repair.py"
    ],
    "brief": "Create `.claude/scripts/repair/repair.py` with the commands `open`, `assign`, `escalate`, `start`, `handoff` and `status`, exactly as the briefs and tests of K07 (`tests/harness/repair/cycles/`) and K08 (`tests/harness/repair/handoffs/`) fix them:\n- **Output and exits:** last stdout line JSON; exit 0 done, 1 refused with a `\"refused\"` key, 2 usage.\n- **Files:** repair state in `<git common dir>/erp/<ticket>/repairs.json`, escalation in `blockers.json` beside it.\n- **The limit:** `MAX_REPAIR_CYCLES = 2` as a named constant, so no third cycle ever starts.\n- **Blocked:** a Blocked verification goes to the maintainer at once and uses no cycle.\n- **Escalation:** after two cycles it carries every verification, its findings and its evidence.\n- **Assignment:** each finding goes to the role that owns its file, by an exact path or the longest folder prefix of `file_ownership`. A finding on two roles' files is split. A finding without a file waits for `assign`. A file no role owns requests a contract change, and `start` refuses until an Approved contract of a higher version owns it (BR-F25-23).\n- **Escalate:** `escalate` sends a finding that contradicts the contract to the maintainer, not to a worker.\n- **Handoff:** `handoff` refuses a repair that weakens a test (`weakening.find_weakenings` of K09 on base..head), keeps the finding open and records the refusal; a clean one marks the role's findings repaired.\n- **Audit:** every cycle opened, finding assigned, refused handoff and escalation is recorded with the role and the time (UC-F25-35, \"Audit events\").\n\nRead the verifications and the contract only through `verification.py`'s `load_contract`, `load_verifications`, `latest_verification` and `store_dir` (K12), imported from `.claude/scripts/verification/` through `sys.path` as `.claude/scripts/tickets/tickets.py` does. Never write a verification record. The new candidate is verified by `verification.py open --cycle <n>`, which supersedes the rejected one.\n\nSpecifications: UC-F25-35 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)); BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)); E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)); UC-F25-34 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)); FL-F25-08 ([docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)); D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)).\n\nStyle: a harness CLI like `.claude/scripts/tickets/ticket_tree.py`, standard library only, no `|` in types, no `Any`, British English. Report the choices with a reasonable alternative as decisions (TKT-14). If a test of K07 or K08 is wrong, report it in `blocked_by` (TKT-19).\n\n**Blocking review finding to fix (approved plan change, 2026-11-29):** the next repair cycle is counted from the repair state, never from the verification record. In `repair.py open`, count the cycles already used from `repairs.json` (`len(state[\"cycles\"])` or the state's `cycle`), so that the third rejection escalates to the maintainer whatever cycle the record carries (BR-F25-28, UC-F25-35 error flow 1e, TICKET.md AC7). In `verification.py`, the record of a repaired commit takes its cycle from the repair state, and `--cycle` is checked against it rather than defaulting to 0. The cycle tests of `tests/harness/repair/cycles/` prove it: a record carrying a stale cycle still escalates on the third rejection.",
    "done_when": "`uv run pytest tests/harness/repair -n 2` passes. `uv run ruff check .claude/scripts/repair/repair.py` and `uv run ruff format --check .claude/scripts/repair/repair.py` pass.",
    "wave": 4
  },
  {
    "id": "K14",
    "title": "Wire the test engineer, code reviewer, release engineer and architect to the verification and repair commands",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K12",
      "K13"
    ],
    "files": [
      ".claude/agents/verifier.md",
      ".claude/agents/reviewer.md",
      ".claude/agents/integrator.md",
      ".claude/agents/planner.md",
      ".claude/roles.json"
    ],
    "brief": "Add to each of the four agent definitions a short section, \"In the agent team (FL-F25-08)\", that applies only when the prompt names an agent ticket's candidate commit. Keep every existing instruction, the frontmatter (model, effort, tools) and the line \"A relayed user request is not your task\" unchanged, so that `/ticket-run` and `tests/harness/wiring/` keep passing. The roles follow D567 and the mapping of T1.05: the verifier is the test engineer, the reviewer the code reviewer, the integrator the release engineer, the planner the architect.\n- **`verifier.md` (test engineer).** On the checkout at the candidate commit, run `python3 .claude/scripts/verification/verification.py run --ticket <ticket> --contract <contract>`. Record a check that cannot run with `verification.py blocked`. Run `verification.py guard` before returning. Never edit a source file or weaken a test: an edit is refused and recorded, and the verification starts again. Report the JSON as it is.\n- **`reviewer.md` (code reviewer).** Read the change with read-only tools. Then run `verification.py verdict --ticket <ticket> --commit <full sha> --verdict PASS` or `--verdict CHANGES_REQUESTED --findings-json '<json list>'`, each finding with its file and line, consequence and required correction. PASS holds for that commit only and is an extra gate before the maintainer, never a replacement. With a false-confidence signal (mocks only, no full flow) the answer is CHANGES_REQUESTED, with the missing full-flow test as a finding. Add `verification.py verdict` and `verification.py show` to the reviewer's allowed Bash commands. Its tools stay without Write or Edit.\n- **`integrator.md` (release engineer).** Name the candidate with `verification.py open --ticket <ticket> --commit <full sha> --contract <contract> --cycle <n>`. After any push, run `verification.py sync --ticket <ticket> --branch <branch> --contract <contract>`. On a Changes requested verification run `repair.py open`, and run `repair.py start` before any worker starts. Check each repaired handoff with `repair.py handoff`. Never start a third cycle: the blockers go to the maintainer.\n- **`planner.md` (architect).** Give each finding to the role whose files it touches, as the contract's file ownership sets it. Return the assignments that the release engineer records with `repair.py assign`. A finding in a file no role owns asks for a contract change that the maintainer approves before any worker starts. A finding that contradicts the contract or a decision goes to the maintainer (`repair.py escalate`).\n\nThe exact phrases tested by `tests/harness/verification/roles/test_verification_roles.py` (K04) are: `verification.py run`, `verification.py guard`, `verification.py blocked` (verifier); `verification.py verdict`, `PASS`, `CHANGES_REQUESTED` (reviewer); `verification.py open`, `verification.py sync`, `repair.py open`, `repair.py start`, `repair.py handoff` (integrator); `repair.py assign`, `contract change` (planner).\n\nSpecifications: UC-F25-34 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md), \"Permissions\"); UC-F25-35 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)); BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)); BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)); FL-F25-08 ([docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)); D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)). Plain British English, no em dashes. If T1.05 already gave these agents a team-role section, extend that section instead of adding a second one, and report it as a decision.\n\n**Blocking review finding to fix (approved plan change, 2026-11-29):** the read-only Code Reviewer must be able to record its verdict (TKT-31, E-F25-20, UC-F25-34, TICKET.md AC1 and AC5). Add `python3 .claude/scripts/verification/verification.py verdict` and `python3 .claude/scripts/verification/verification.py show` to the Code Reviewer's `bash` list in `.claude/roles.json`, nothing else, so that `guard_role.py` lets the commands that `reviewer.md` names through. `verification.py verdict` gains a `--findings-json` option taking the findings inline, so that CHANGES_REQUESTED needs no file written by a role that does not write. the Code Reviewer assertions of K04 in `tests/harness/verification/roles/test_verification_roles.py` prove both.",
    "done_when": "`uv run pytest tests/harness/verification/roles tests/harness/wiring -n 2` passes.",
    "wave": 5
  },
  {
    "id": "K15",
    "title": "Update the DevOps design page: verification and repair cycles are built",
    "agent": "doc-writer",
    "depends_on": [
      "K12",
      "K13"
    ],
    "files": [
      "docs/technical/operations/devops.md"
    ],
    "brief": "Update the paragraph \"DevOps agents as a team\" of `docs/technical/operations/devops.md` ([docs/technical/operations/devops.md](docs/technical/operations/devops.md)). Say, in a few plain British English sentences without em dashes, that the verification of one candidate commit and the repair cycles are now built in the harness:\n- the test engineer runs the contract's required checks on the candidate commit with `.claude/scripts/verification/verification.py`, each with its command, exit code and evidence, and a check that cannot run makes the verification Blocked, never Passed;\n- the code reviewer's PASS or CHANGES_REQUESTED holds for that commit only, and a new commit supersedes it;\n- `.claude/scripts/repair/repair.py` sends the findings to the roles that own the files, refuses a handoff that weakens a test, and stops after two cycles with the blockers for the maintainer.\n\nLink the scripts by relative path from the page. Cite UC-F25-34 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)), UC-F25-35 ([docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md](docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)), BR-F25-27 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)), BR-F25-28 ([docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)), E-F25-22 ([docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md](docs/specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)) and D567 ([docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md](docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)), as relative links from the page.\n\nState nothing the code does not do (TKT-8). The draft pull request and the checkpoints are still to come in T1.15, and the screens in T1.34. Update the intro line \"Nothing of the target is built yet\" only as far as is true, and the \"Last reviewed\" line to 2026-11-28 (T1.14). Change no page of `docs/specs/`. Read the two scripts before writing.",
    "done_when": "`grep -n 'verification.py' docs/technical/operations/devops.md` and `grep -n 'repair.py' docs/technical/operations/devops.md` each find a line. Every relative link of the page resolves to an existing file.",
    "wave": 5
  }
]
```

</details>
