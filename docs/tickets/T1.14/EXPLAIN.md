# T1.14: Verification and repair cycles

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- The test engineer runs every required check of the work contract on one candidate commit, and the code reviewer answers PASS or CHANGES_REQUESTED for that same commit. Both are kept as one verification record (E-F25-22).
- A Passed verification belongs to one commit: a new commit supersedes it, a check that cannot run makes it Blocked, and an edit made during the verification is refused and recorded.
- A rejected candidate is repaired by the roles that own the files, at most twice. A weakened test refuses the handoff, a file no role owns asks for a contract change, and a third rejection goes to the maintainer.
- The agent definitions of the verifier, reviewer, integrator and planner name these commands, and the Code Reviewer's Bash list allows its two verification commands.

## ⚙️ How it works

1. **Open the verification:** `verification.py open` loads an Approved contract, takes the full candidate commit and creates a Running record. The cycle is the higher of the given `--cycle` and the open repair cycle, so a missing `--cycle` cannot reset the count. See [`verification.py:403`](../../../.claude/scripts/verification/verification.py#L403) and [`verification.py:262`](../../../.claude/scripts/verification/verification.py#L262). It reopens a Blocked record of the same commit instead of making a new one.
2. **Keep the lifecycle:** every change of state goes through `move`, which allows only the arrows of `TRANSITIONS`, except the BR-F25-27 override that supersedes a record in any state but Superseded: [`verification.py:161`](../../../.claude/scripts/verification/verification.py#L161).
3. **Run the checks between two guards:** `run` checks that the checkout is on the candidate commit, calls `guard_record`, runs the required checks, then guards again: [`verification.py:421`](../../../.claude/scripts/verification/verification.py#L421). `guard_record` records any edited or untracked file, with the weakenings it finds, and voids the checks: [`verification.py:292`](../../../.claude/scripts/verification/verification.py#L292).
4. **Run one check:** each command runs with bash, its output goes to an evidence file. Exit 0 is passed, 126 or 127, a timeout or an OSError is blocked, any other code is failed: [`check_runs.py:38`](../../../.claude/scripts/verification/check_runs.py#L38).
5. **Decide the state:** a blocked check moves the record to Blocked, never Passed. Failed checks become findings and move it to Changes requested. Otherwise it is Checked and the false-confidence signals are found: [`verification.py:441`](../../../.claude/scripts/verification/verification.py#L441).
6. **Find signals and weakenings:** [`signals.py:55`](../../../.claude/scripts/verification/signals.py#L55) lists a front end with no full flow, specs that stub the network and criteria whose check never ran. [`weakening.py:128`](../../../.claude/scripts/verification/weakening.py#L128) lists removed or changed assertions and added skips in the test files of a diff.
7. **Record the verdict:** `verdict` accepts only the Checked record of the named commit. PASS with an open signal is refused and turns into CHANGES_REQUESTED. CHANGES_REQUESTED takes its findings from a file or inline with `--findings-json`: [`verification.py:473`](../../../.claude/scripts/verification/verification.py#L473).
8. **Supersede on a new commit:** `sync` supersedes every record of another commit and, with a contract, opens the next one at the open repair cycle: [`verification.py:516`](../../../.claude/scripts/verification/verification.py#L516).
9. **Open a repair cycle:** `repair.py open` escalates at once when the verification is Blocked. Otherwise it numbers the cycle from the repairs already used and escalates when the number passes `MAX_REPAIR_CYCLES`: [`repair.py:281`](../../../.claude/scripts/repair/repair.py#L281) and [`repair.py:42`](../../../.claude/scripts/repair/repair.py#L42).
10. **Assign findings to roles:** an exact path owner wins, then the longest folder prefix of `file_ownership`: [`repair.py:132`](../../../.claude/scripts/repair/repair.py#L132) and [`repair.py:160`](../../../.claude/scripts/repair/repair.py#L160). A finding with no file waits for `assign`.
11. **Start the cycle:** `start` refuses while a finding has no file, and while a file has no owner until an Approved contract of a higher version owns it (BR-F25-23): [`repair.py:355`](../../../.claude/scripts/repair/repair.py#L355).
12. **Check each handoff:** `handoff` runs `find_weakenings` between base and head. A weakening refuses it, records the refusal and leaves the findings open. Otherwise the role is marked done and the finding becomes repaired once all its roles are: [`repair.py:387`](../../../.claude/scripts/repair/repair.py#L387).
13. **Let the Code Reviewer record its verdict:** its Bash list holds the two verification commands, and a redirect is still refused by `guard_role.py`: [`.claude/roles.json:118-120`](../../../.claude/roles.json#L118-L120).
14. **Wire the agents:** the integrator opens, syncs and repairs, the verifier runs, blocks and guards, the reviewer gives the verdict and the planner assigns: [`integrator.md:52`](../../../.claude/agents/integrator.md#L52), [`verifier.md:37`](../../../.claude/agents/verifier.md#L37), [`reviewer.md:66`](../../../.claude/agents/reviewer.md#L66), [`planner.md:63`](../../../.claude/agents/planner.md#L63).

```mermaid
flowchart LR
    I[integrator: verification open] --> V[verifier: run and guard]
    V -->|Blocked| M[maintainer]
    V -->|Checked| R[reviewer: verdict]
    R -->|PASS| P[Passed for the commit]
    R -->|CHANGES_REQUESTED| O[repair open]
    O -->|third rejection| M
    O --> A[assign to owning roles]
    A --> H[handoff, weakening check]
    H --> I
    P -->|new commit| S[sync: Superseded]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.claude/agents/integrator.md`](../../../.claude/agents/integrator.md) | Modified | [52-62](../../../.claude/agents/integrator.md#L52) | +11 | −0 |
| [`.claude/agents/planner.md`](../../../.claude/agents/planner.md) | Modified | [63-71](../../../.claude/agents/planner.md#L63) | +9 | −0 |
| [`.claude/agents/reviewer.md`](../../../.claude/agents/reviewer.md) | Modified | [12-14](../../../.claude/agents/reviewer.md#L12), [66-78](../../../.claude/agents/reviewer.md#L66) | +16 | −2 |
| [`.claude/agents/verifier.md`](../../../.claude/agents/verifier.md) | Modified | [37-47](../../../.claude/agents/verifier.md#L37) | +11 | −0 |
| [`.claude/roles.json`](../../../.claude/roles.json) | Modified | [118-120](../../../.claude/roles.json#L118) | +3 | −1 |
| [`.claude/scripts/repair/repair.py`](../../../.claude/scripts/repair/repair.py) | Added | [1-484](../../../.claude/scripts/repair/repair.py#L1) | +484 | −0 |
| [`.claude/scripts/verification/check_runs.py`](../../../.claude/scripts/verification/check_runs.py) | Added | [1-72](../../../.claude/scripts/verification/check_runs.py#L1) | +72 | −0 |
| [`.claude/scripts/verification/signals.py`](../../../.claude/scripts/verification/signals.py) | Added | [1-112](../../../.claude/scripts/verification/signals.py#L1) | +112 | −0 |
| [`.claude/scripts/verification/verification.py`](../../../.claude/scripts/verification/verification.py) | Added | [1-607](../../../.claude/scripts/verification/verification.py#L1) | +607 | −0 |
| [`.claude/scripts/verification/weakening.py`](../../../.claude/scripts/verification/weakening.py) | Added | [1-152](../../../.claude/scripts/verification/weakening.py#L1) | +152 | −0 |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | Modified | [4](../../../docs/technical/operations/devops.md#L4), [90-102](../../../docs/technical/operations/devops.md#L90), [107](../../../docs/technical/operations/devops.md#L107) | +15 | −2 |
| [`pyproject.toml`](../../../pyproject.toml) | Modified | [65](../../../pyproject.toml#L65), [79-82](../../../pyproject.toml#L79) | +5 | −0 |
| [`tests/harness/check_runs/helpers.py`](../../../tests/harness/check_runs/helpers.py) | Added | [1-31](../../../tests/harness/check_runs/helpers.py#L1) | +31 | −0 |
| [`tests/harness/check_runs/test_check_runs.py`](../../../tests/harness/check_runs/test_check_runs.py) | Added | [1-68](../../../tests/harness/check_runs/test_check_runs.py#L1) | +68 | −0 |
| [`tests/harness/repair/cycles/helpers.py`](../../../tests/harness/repair/cycles/helpers.py) | Added | [1-138](../../../tests/harness/repair/cycles/helpers.py#L1) | +138 | −0 |
| [`tests/harness/repair/cycles/test_repair_assignment.py`](../../../tests/harness/repair/cycles/test_repair_assignment.py) | Added | [1-89](../../../tests/harness/repair/cycles/test_repair_assignment.py#L1) | +89 | −0 |
| [`tests/harness/repair/cycles/test_repair_cycles.py`](../../../tests/harness/repair/cycles/test_repair_cycles.py) | Added | [1-116](../../../tests/harness/repair/cycles/test_repair_cycles.py#L1) | +116 | −0 |
| [`tests/harness/repair/handoffs/helpers.py`](../../../tests/harness/repair/handoffs/helpers.py) | Added | [1-141](../../../tests/harness/repair/handoffs/helpers.py#L1) | +141 | −0 |
| [`tests/harness/repair/handoffs/test_repair_handoff.py`](../../../tests/harness/repair/handoffs/test_repair_handoff.py) | Added | [1-81](../../../tests/harness/repair/handoffs/test_repair_handoff.py#L1) | +81 | −0 |
| [`tests/harness/roles/test_roles_file.py`](../../../tests/harness/roles/test_roles_file.py) | Modified | [32-33](../../../tests/harness/roles/test_roles_file.py#L32), [96](../../../tests/harness/roles/test_roles_file.py#L96) | +3 | −1 |
| [`tests/harness/signals/helpers.py`](../../../tests/harness/signals/helpers.py) | Added | [1-76](../../../tests/harness/signals/helpers.py#L1) | +76 | −0 |
| [`tests/harness/signals/test_signals.py`](../../../tests/harness/signals/test_signals.py) | Added | [1-82](../../../tests/harness/signals/test_signals.py#L1) | +82 | −0 |
| [`tests/harness/verification/guard/helpers.py`](../../../tests/harness/verification/guard/helpers.py) | Added | [1-80](../../../tests/harness/verification/guard/helpers.py#L1) | +80 | −0 |
| [`tests/harness/verification/guard/test_verification_guard.py`](../../../tests/harness/verification/guard/test_verification_guard.py) | Added | [1-114](../../../tests/harness/verification/guard/test_verification_guard.py#L1) | +114 | −0 |
| [`tests/harness/verification/roles/test_verification_roles.py`](../../../tests/harness/verification/roles/test_verification_roles.py) | Added | [1-60](../../../tests/harness/verification/roles/test_verification_roles.py#L1) | +60 | −0 |
| [`tests/harness/verification/runs/helpers.py`](../../../tests/harness/verification/runs/helpers.py) | Added | [1-120](../../../tests/harness/verification/runs/helpers.py#L1) | +120 | −0 |
| [`tests/harness/verification/runs/test_verification_open.py`](../../../tests/harness/verification/runs/test_verification_open.py) | Added | [1-80](../../../tests/harness/verification/runs/test_verification_open.py#L1) | +80 | −0 |
| [`tests/harness/verification/runs/test_verification_runs.py`](../../../tests/harness/verification/runs/test_verification_runs.py) | Added | [1-134](../../../tests/harness/verification/runs/test_verification_runs.py#L1) | +134 | −0 |
| [`tests/harness/verification/verdicts/helpers.py`](../../../tests/harness/verification/verdicts/helpers.py) | Added | [1-134](../../../tests/harness/verification/verdicts/helpers.py#L1) | +134 | −0 |
| [`tests/harness/verification/verdicts/test_verification_supersede.py`](../../../tests/harness/verification/verdicts/test_verification_supersede.py) | Added | [1-93](../../../tests/harness/verification/verdicts/test_verification_supersede.py#L1) | +93 | −0 |
| [`tests/harness/verification/verdicts/test_verification_verdict.py`](../../../tests/harness/verification/verdicts/test_verification_verdict.py) | Added | [1-172](../../../tests/harness/verification/verdicts/test_verification_verdict.py#L1) | +172 | −0 |
| [`tests/harness/weakening/helpers.py`](../../../tests/harness/weakening/helpers.py) | Added | [1-59](../../../tests/harness/weakening/helpers.py#L1) | +59 | −0 |
| [`tests/harness/weakening/test_weakening.py`](../../../tests/harness/weakening/test_weakening.py) | Added | [1-137](../../../tests/harness/weakening/test_weakening.py#L1) | +137 | −0 |
| **33 files** | | | **+3505** | **−6** |
<!-- /changes -->

- [`.claude/scripts/verification/verification.py`](../../../.claude/scripts/verification/verification.py), lines [`403-560`](../../../.claude/scripts/verification/verification.py#L403-L560): the E-F25-22 record, its lifecycle and the commands open, run, blocked, guard, verdict, sync and show.
- [`.claude/scripts/verification/check_runs.py`](../../../.claude/scripts/verification/check_runs.py), [`signals.py`](../../../.claude/scripts/verification/signals.py) and [`weakening.py`](../../../.claude/scripts/verification/weakening.py): the helpers for running checks and for the false-confidence and weakened-test findings.
- [`.claude/scripts/repair/repair.py`](../../../.claude/scripts/repair/repair.py), lines [`281-418`](../../../.claude/scripts/repair/repair.py#L281-L418): the repair state in `repairs.json`, the blockers in `blockers.json`, and the commands open, assign, escalate, start, handoff and status.
- [`.claude/roles.json`](../../../.claude/roles.json), lines [`118-120`](../../../.claude/roles.json#L118-L120): the Code Reviewer may run `verification.py verdict` and `show`, after the review found it could not record a verdict.
- [`.claude/agents/integrator.md`](../../../.claude/agents/integrator.md), [`planner.md`](../../../.claude/agents/planner.md), [`reviewer.md`](../../../.claude/agents/reviewer.md) and [`verifier.md`](../../../.claude/agents/verifier.md): one section each for the role in the agent team.
- [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md), lines [`90-102`](../../../docs/technical/operations/devops.md#L90-L102): says the verification and repair are built.
- [`pyproject.toml`](../../../pyproject.toml), lines [`65`](../../../pyproject.toml#L65) and [`79-82`](../../../pyproject.toml#L79-L82): the same per-file ruff relaxations as the other harness scripts, for the five new scripts.
- Tests under [`tests/harness/`](../../../tests/harness/): one folder per script (`check_runs`, `signals`, `weakening`, `verification/*`, `repair/*`), and [`tests/harness/roles/test_roles_file.py`](../../../tests/harness/roles/test_roles_file.py) lines [`32-33`](../../../tests/harness/roles/test_roles_file.py#L32-L33) and [`96`](../../../tests/harness/roles/test_roles_file.py#L96) for the reviewer's two commands.

## 🧪 How to test it

```bash
uv run pytest tests/harness/verification tests/harness/repair tests/harness/check_runs tests/harness/signals tests/harness/weakening tests/harness/roles -n 2
uv run ruff check .claude/scripts/verification .claude/scripts/repair tests/harness
python3 .claude/scripts/verification/verification.py show --ticket T1.14
```

The tests build real git repositories and run the scripts as child processes. The last command prints the latest record of a ticket, or refuses when it has none.

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 3510 passed, after the fixes.
- [ruff check](tests-evidences/ruff-check.txt) and [ruff format](tests-evidences/ruff-format.txt): clean.
- [mypy](tests-evidences/mypy.txt): clean.
- [Structure with open tickets](tests-evidences/structure-with-open-tickets.txt) and [ticket references](tests-evidences/ticket-refs.txt): no problem.
- [Reused verdict](tests-evidences/reused-verdict.txt): the code checks were not run again, the verdict of the same tree was reused.
- [Review findings](tests-evidences/review-findings.json) and [plan view](tests-evidences/plan-view.txt).
- Package suites: [models](tests-evidences/pytest-backend-models.txt), [devops](tests-evidences/pytest-backend-services-devops.txt), [platform](tests-evidences/pytest-backend-services-platform.txt), [config](tests-evidences/pytest-backend-shared-config.txt), [context](tests-evidences/pytest-backend-shared-context.txt), [country rules](tests-evidences/pytest-backend-shared-country-rules.txt), [lifecycle](tests-evidences/pytest-backend-shared-lifecycle.txt), [logging](tests-evidences/pytest-backend-shared-logging.txt), [metering](tests-evidences/pytest-backend-shared-metering.txt), [outbox](tests-evidences/pytest-backend-shared-outbox.txt), [testing](tests-evidences/pytest-backend-shared-testing.txt).

## 📝 Assumptions accepted

- The repair cycle in `repairs.json` counts for the whole ticket, so a candidate opened after a repair never gets a lower cycle. This is the conservative reading of BR-F25-28: at most two repair cycles before the maintainer decides.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.claude/scripts/verification/verification.py`](../../../.claude/scripts/verification/verification.py) | Line [268](../../../.claude/scripts/verification/verification.py#L268), `repair_cycle` assumes `repairs.json` holds a JSON object. A list or a scalar raises an uncaught AttributeError instead of a VerificationError. Check `isinstance(data, dict)` before calling `.get`. This does not hold the merge. |
| [`.claude/agents/reviewer.md`](../../../.claude/agents/reviewer.md) and [`tests/harness/verification/roles/test_verification_roles.py`](../../../tests/harness/verification/roles/test_verification_roles.py) | `--findings-json` carries free text inline. A `consequence` or `correction` that contains `>`, `\|` or `;` may be read by guard_role.py as a redirect or a second command and refused. Add a test with such a character inside the quoted JSON, or tell the reviewer in reviewer.md to avoid those characters. |
| [`.claude/scripts/verification/verification.py`](../../../.claude/scripts/verification/verification.py) and [`tests/harness/verification/roles/test_verification_roles.py`](../../../tests/harness/verification/roles/test_verification_roles.py) | Add a test that records a CHANGES_REQUESTED verdict through `verdict --findings-json` end to end, and one that refuses `--findings` and `--findings-json` given together. Today the new path is covered only by the guard decision. |
