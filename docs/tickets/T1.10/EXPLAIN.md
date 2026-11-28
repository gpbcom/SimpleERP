# T1.10: Worker worktrees and committed handoffs

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- Gives each role of an approved work contract its own git worktree and local branch, all from the contract's one starting commit.
- Refuses a worker's write to a file its role does not own, and records the refusal as a blocker.
- Records each check a worker runs with its command, exit code and commit.
- Checks a worker's committed handoff against its branch, the recorded runs and the contract, and marks it Accepted, Refused or Blocked.
- Keeps the `team/<ID>/<role>` branches local: they accept commits and are never pushed.

## ⚙️ How it works

1. **Read the contract:** `start` loads the work contract, refuses one that is not Approved or was edited after approval (T1.07's gate), and resolves its starting commit to a full sha, in [`.claude/scripts/team/worker_contract.py:40-60`](../../../.claude/scripts/team/worker_contract.py#L40-L60).
2. **Create the worktrees:** [`.claude/scripts/team/worker_worktrees.py:144`](../../../.claude/scripts/team/worker_worktrees.py#L144) reads the team record first (same commit keeps it, another commit is refused), plans one worktree per role that has tasks, then [`create_worktrees`](../../../.claude/scripts/team/worker_worktrees.py#L69) adds each with `git worktree add -b team/<ID>/<slug>`, writes its marker and turns the LFS filter off. A failure removes only what this run made.
3. **Record the team:** the names of branches and paths, the marker, the team record and the lists of checks, blockers and handoffs are in [`.claude/scripts/team/worker_record.py`](../../../.claude/scripts/team/worker_record.py). The marker is written in the worktree's own git directory ([`worker_record.py:106`](../../../.claude/scripts/team/worker_record.py#L106)) and the owner of a path comes from [`worker_record.py:94`](../../../.claude/scripts/team/worker_record.py#L94).
4. **Refuse a foreign write:** the hook registered at [`.claude/settings.json:26`](../../../.claude/settings.json#L26) runs [`guard_ownership.py:113`](../../../.claude/hooks/guard_ownership.py#L113). It looks for a marker, and [`judge`](../../../.claude/hooks/guard_ownership.py#L74) denies a path outside the worktree or owned by another role, and appends a blocker entry. With no marker the write passes.
5. **Record a check:** [`.claude/scripts/team/worker_checks.py:56`](../../../.claude/scripts/team/worker_checks.py#L56) runs the command at the worktree root and appends its exit code, `HEAD` sha and time to the role's `checks.json` under a lock ([`worker_record.py:139`](../../../.claude/scripts/team/worker_record.py#L139)).
6. **Submit a handoff:** [`worker_handoff.py:107`](../../../.claude/scripts/team/worker_handoff.py#L107) validates the nine fields of E-F25-21 and writes it as the next numbered file.
7. **Check it:** [`find_problems`](../../../.claude/scripts/team/worker_handoff.py#L238) compares worktree, branch, contract and starting commit with the record, then runs [`commit_problems`](../../../.claude/scripts/team/worker_handoff.py#L135) (missing, extra or misordered commits), [`file_problems`](../../../.claude/scripts/team/worker_handoff.py#L157) (the diff of the branch with `--no-renames`, each path against its owner), the check runs and the recorded refused writes.
8. **Decide:** [`check`](../../../.claude/scripts/team/worker_handoff.py#L267) writes Refused when there is a problem, Blocked when a required check failed or a blocker is listed, otherwise Accepted. [`accepted`](../../../.claude/scripts/team/worker_handoff.py#L299) lists only the latest Accepted handoff of each role, for T1.13.
9. **Keep branches local:** [`gitflow.py:38`](../../../.claude/scripts/github/gitflow.py#L38) allows the `team/` name and [`gitflow.py:139`](../../../.claude/scripts/github/gitflow.py#L139) refuses its push.

```mermaid
flowchart LR
    C[Approved contract] --> S[worker_worktrees start]
    S --> W[One worktree and branch per role]
    W --> H[guard_ownership hook]
    W --> K[worker_checks]
    W --> D[Handoff submit]
    K --> V[worker_handoff check]
    D --> V
    V --> A[Accepted / Refused / Blocked]
```

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.claude/hooks/guard_ownership.py`](../../../.claude/hooks/guard_ownership.py) | Added | [1-142](../../../.claude/hooks/guard_ownership.py#L1) | +142 | −0 |
| [`.claude/rules/enforcement.json`](../../../.claude/rules/enforcement.json) | Modified | [860-951](../../../.claude/rules/enforcement.json#L860) | +92 | −0 |
| [`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md) | Modified | [60](../../../.claude/rules/tickets.md#L60), [178](../../../.claude/rules/tickets.md#L178), [442](../../../.claude/rules/tickets.md#L442), [946-971](../../../.claude/rules/tickets.md#L946) | +29 | −0 |
| [`.claude/scripts/github/gitflow.py`](../../../.claude/scripts/github/gitflow.py) | Modified | [22-24](../../../.claude/scripts/github/gitflow.py#L22), [38](../../../.claude/scripts/github/gitflow.py#L38), [66-73](../../../.claude/scripts/github/gitflow.py#L66), [139-143](../../../.claude/scripts/github/gitflow.py#L139) | +17 | −1 |
| [`.claude/scripts/team/worker_checks.py`](../../../.claude/scripts/team/worker_checks.py) | Added | [1-93](../../../.claude/scripts/team/worker_checks.py#L1) | +93 | −0 |
| [`.claude/scripts/team/worker_contract.py`](../../../.claude/scripts/team/worker_contract.py) | Added | [1-91](../../../.claude/scripts/team/worker_contract.py#L1) | +91 | −0 |
| [`.claude/scripts/team/worker_handoff.py`](../../../.claude/scripts/team/worker_handoff.py) | Added | [1-347](../../../.claude/scripts/team/worker_handoff.py#L1) | +347 | −0 |
| [`.claude/scripts/team/worker_record.py`](../../../.claude/scripts/team/worker_record.py) | Added | [1-149](../../../.claude/scripts/team/worker_record.py#L1) | +149 | −0 |
| [`.claude/scripts/team/worker_worktrees.py`](../../../.claude/scripts/team/worker_worktrees.py) | Added | [1-207](../../../.claude/scripts/team/worker_worktrees.py#L1) | +207 | −0 |
| [`.claude/settings.json`](../../../.claude/settings.json) | Modified | [18-27](../../../.claude/settings.json#L18) | +10 | −0 |
| [`.claude/skills/ticket/SKILL.md`](../../../.claude/skills/ticket/SKILL.md) | Modified | [107-109](../../../.claude/skills/ticket/SKILL.md#L107), [121](../../../.claude/skills/ticket/SKILL.md#L121) | +4 | −0 |
| [`docs/technical/delivery/development-process.md`](../../../docs/technical/delivery/development-process.md) | Modified | [4](../../../docs/technical/delivery/development-process.md#L4), [67-82](../../../docs/technical/delivery/development-process.md#L67), [99](../../../docs/technical/delivery/development-process.md#L99), [102](../../../docs/technical/delivery/development-process.md#L102), [104](../../../docs/technical/delivery/development-process.md#L104) | +20 | −3 |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | Modified | [83-87](../../../docs/technical/operations/devops.md#L83) | +5 | −1 |
| [`tests/harness/gitflow/test_gitflow.py`](../../../tests/harness/gitflow/test_gitflow.py) | Modified | [94-119](../../../tests/harness/gitflow/test_gitflow.py#L94) | +26 | −0 |
| [`tests/harness/gitflow/test_guard_hook.py`](../../../tests/harness/gitflow/test_guard_hook.py) | Modified | [125-129](../../../tests/harness/gitflow/test_guard_hook.py#L125) | +5 | −0 |
| [`tests/harness/guard_ownership/helpers.py`](../../../tests/harness/guard_ownership/helpers.py) | Added | [1-137](../../../tests/harness/guard_ownership/helpers.py#L1) | +137 | −0 |
| [`tests/harness/guard_ownership/test_guard_ownership.py`](../../../tests/harness/guard_ownership/test_guard_ownership.py) | Added | [1-134](../../../tests/harness/guard_ownership/test_guard_ownership.py#L1) | +134 | −0 |
| [`tests/harness/wiring/test_harness_settings.py`](../../../tests/harness/wiring/test_harness_settings.py) | Modified | [70-81](../../../tests/harness/wiring/test_harness_settings.py#L70) | +12 | −0 |
| [`tests/harness/worker_checks/helpers.py`](../../../tests/harness/worker_checks/helpers.py) | Added | [1-96](../../../tests/harness/worker_checks/helpers.py#L1) | +96 | −0 |
| [`tests/harness/worker_checks/test_worker_checks.py`](../../../tests/harness/worker_checks/test_worker_checks.py) | Added | [1-109](../../../tests/harness/worker_checks/test_worker_checks.py#L1) | +109 | −0 |
| [`tests/harness/worker_contract/helpers.py`](../../../tests/harness/worker_contract/helpers.py) | Added | [1-154](../../../tests/harness/worker_contract/helpers.py#L1) | +154 | −0 |
| [`tests/harness/worker_contract/test_worker_contract.py`](../../../tests/harness/worker_contract/test_worker_contract.py) | Added | [1-105](../../../tests/harness/worker_contract/test_worker_contract.py#L1) | +105 | −0 |
| [`tests/harness/worker_handoff/helpers.py`](../../../tests/harness/worker_handoff/helpers.py) | Added | [1-187](../../../tests/harness/worker_handoff/helpers.py#L1) | +187 | −0 |
| [`tests/harness/worker_handoff/test_worker_handoff_accepted.py`](../../../tests/harness/worker_handoff/test_worker_handoff_accepted.py) | Added | [1-39](../../../tests/harness/worker_handoff/test_worker_handoff_accepted.py#L1) | +39 | −0 |
| [`tests/harness/worker_handoff/test_worker_handoff_commits.py`](../../../tests/harness/worker_handoff/test_worker_handoff_commits.py) | Added | [1-125](../../../tests/harness/worker_handoff/test_worker_handoff_commits.py#L1) | +125 | −0 |
| [`tests/harness/worker_handoff_evidence/helpers.py`](../../../tests/harness/worker_handoff_evidence/helpers.py) | Added | [1-146](../../../tests/harness/worker_handoff_evidence/helpers.py#L1) | +146 | −0 |
| [`tests/harness/worker_handoff_evidence/test_worker_handoff_checks.py`](../../../tests/harness/worker_handoff_evidence/test_worker_handoff_checks.py) | Added | [1-100](../../../tests/harness/worker_handoff_evidence/test_worker_handoff_checks.py#L1) | +100 | −0 |
| [`tests/harness/worker_handoff_evidence/test_worker_handoff_files.py`](../../../tests/harness/worker_handoff_evidence/test_worker_handoff_files.py) | Added | [1-78](../../../tests/harness/worker_handoff_evidence/test_worker_handoff_files.py#L1) | +78 | −0 |
| [`tests/harness/worker_record/helpers.py`](../../../tests/harness/worker_record/helpers.py) | Added | [1-61](../../../tests/harness/worker_record/helpers.py#L1) | +61 | −0 |
| [`tests/harness/worker_record/test_worker_record.py`](../../../tests/harness/worker_record/test_worker_record.py) | Added | [1-134](../../../tests/harness/worker_record/test_worker_record.py#L1) | +134 | −0 |
| [`tests/harness/worker_worktrees/helpers.py`](../../../tests/harness/worker_worktrees/helpers.py) | Added | [1-162](../../../tests/harness/worker_worktrees/helpers.py#L1) | +162 | −0 |
| [`tests/harness/worker_worktrees/test_worker_worktrees.py`](../../../tests/harness/worker_worktrees/test_worker_worktrees.py) | Added | [1-184](../../../tests/harness/worker_worktrees/test_worker_worktrees.py#L1) | +184 | −0 |
| **32 files** | | | **+3200** | **−5** |
<!-- /changes -->

- [`.claude/scripts/team/worker_record.py`](../../../.claude/scripts/team/worker_record.py), [`worker_contract.py`](../../../.claude/scripts/team/worker_contract.py), [`worker_worktrees.py`](../../../.claude/scripts/team/worker_worktrees.py), [`worker_checks.py`](../../../.claude/scripts/team/worker_checks.py), [`worker_handoff.py`](../../../.claude/scripts/team/worker_handoff.py): the new scripts of the team, one concern each (record, contract facts, worktrees, check runs, handoff).
- [`.claude/hooks/guard_ownership.py`](../../../.claude/hooks/guard_ownership.py) and [`.claude/settings.json`](../../../.claude/settings.json), lines [`18-30`](../../../.claude/settings.json#L18-L30): the write guard and its registration for Edit, Write, MultiEdit and NotebookEdit.
- [`.claude/scripts/github/gitflow.py`](../../../.claude/scripts/github/gitflow.py), lines [`38`](../../../.claude/scripts/github/gitflow.py#L38), [`66-76`](../../../.claude/scripts/github/gitflow.py#L66-L76), [`139-144`](../../../.claude/scripts/github/gitflow.py#L139-L144): `team/` branches are allowed and never pushed.
- [`.claude/rules/tickets.md`](../../../.claude/rules/tickets.md) (TKT-32 at [`947`](../../../.claude/rules/tickets.md#L947), exceptions at [`178`](../../../.claude/rules/tickets.md#L178) and [`442`](../../../.claude/rules/tickets.md#L442)) and [`.claude/rules/enforcement.json`](../../../.claude/rules/enforcement.json): the new rule and its enforcers.
- [`.claude/skills/ticket/SKILL.md`](../../../.claude/skills/ticket/SKILL.md), [`docs/technical/delivery/development-process.md`](../../../docs/technical/delivery/development-process.md), [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md): the team section and its link.
- Tests under [`tests/harness/`](../../../tests/harness/): one folder per script (`worker_record`, `worker_contract`, `worker_worktrees`, `worker_checks`, `worker_handoff`, `worker_handoff_evidence`, `guard_ownership`), real git repositories and subprocess runs, plus additions to [`tests/harness/gitflow/test_gitflow.py`](../../../tests/harness/gitflow/test_gitflow.py), [`test_guard_hook.py`](../../../tests/harness/gitflow/test_guard_hook.py) and [`tests/harness/wiring/test_harness_settings.py`](../../../tests/harness/wiring/test_harness_settings.py).

## 🧪 How to test it

```bash
uv run pytest tests/harness/worker_record tests/harness/worker_contract tests/harness/worker_worktrees -n 2
uv run pytest tests/harness/worker_checks tests/harness/worker_handoff tests/harness/worker_handoff_evidence -n 2
uv run pytest tests/harness/guard_ownership tests/harness/gitflow tests/harness/wiring -n 2
```

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 2937 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt), [ruff format](tests-evidences/ruff-format.txt) and [mypy](tests-evidences/mypy.txt): clean.
- [Structure with open tickets](tests-evidences/structure-with-open-tickets.txt), [ticket refs](tests-evidences/ticket-refs.txt) and [plan view](tests-evidences/plan-view.txt): clean.

## 📝 Assumptions accepted

- No new assumption in the fix round. The assumptions of round 1 stand, among them K10's gate call with no labels and status Ready, and the choice of TKT-32 as the new rule's number.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.claude/hooks/guard_ownership.py`](../../../.claude/hooks/guard_ownership.py) | The broad `except Exception` in `main` also wraps `judge`, so an unexpected error after a marker is found lets the write through (a malformed `ownership` value making `owner_of` raise). Deny on any error once a marker is found, or correct the decision text. |
| [`.claude/scripts/team/worker_handoff.py`](../../../.claude/scripts/team/worker_handoff.py) | `accepted` and `check` trust the stored state and `checks.json`, which a worker with Bash could write. Re-run `find_problems` in `accepted`; T1.13 must not integrate on stored state alone; T1.14 re-runs the checks. |
| [`.claude/scripts/team/worker_checks.py`](../../../.claude/scripts/team/worker_checks.py) | A run is recorded against `HEAD` even on a dirty tree. Record `git status --porcelain` and have the handoff check refuse a run on a dirty tree. |
| [`.claude/scripts/team/worker_contract.py`](../../../.claude/scripts/team/worker_contract.py) | `refuse_unapproved` calls the gate with no labels and status Ready. The CI wiring (T1.04, T1.05, T1.13) should pass the ticket's real labels and status. |
| [`docs/technical/delivery/development-process.md`](../../../docs/technical/delivery/development-process.md) | Intro says TKT-1 to TKT-31 though TKT-32 exists; the team section cites TKT-30 instead of TKT-32; the git-hooks row should say pre-push refuses team branches; reword "one role at a time in parallel" as "one worktree per role, in parallel". |
| [`.claude/hooks/guard_ownership.py`](../../../.claude/hooks/guard_ownership.py) | The hook imports `worker_record` and runs up to two git calls on every edit. Check for a marker file first, before loading the module. |
| [`.claude/scripts/team/worker_handoff.py`](../../../.claude/scripts/team/worker_handoff.py), [`tests/harness/worker_handoff_evidence/test_worker_handoff_files.py`](../../../tests/harness/worker_handoff_evidence/test_worker_handoff_files.py) | Optional: a test where a commit copies another role's file, run with `diff.renames=copies`, to pin that a copy is checked as an added file. |
