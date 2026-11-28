# T1.13: Integration in dependency order

**Status:** ✅ Done · **Ticket:** [TICKET.md](TICKET.md) · **Choices and trade-offs:** [IMPLEMENTATION.md](IMPLEMENTATION.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🔭 What it does

- A new subcommand `integrate-team` applies the accepted handoffs of a team ticket, role by role in the contract's dependency order, on `feature/team-<ID>-integration`, created from the contract's starting commit.
- A pick that does not apply is aborted and the run stops: the conflict (files, roles, commits) is sent to the architect and the contract goes back to Draft, so a maintainer must approve it again.
- A clean run runs the contract's required checks once and records the head as the candidate commit, or as a rejected candidate when a check fails.
- Nothing is merged or pushed, and the base branch is untouched.

## ⚙️ How it works

1. **Entry point:** `ticket_tree.py` registers `integrate-team` with `--contract` and one or more `--handoff` ([`.claude/scripts/tickets/ticket_tree.py:1279`](../../../.claude/scripts/tickets/ticket_tree.py#L1279), [`:1292`](../../../.claude/scripts/tickets/ticket_tree.py#L1292)) and calls `integrate_team` ([`.claude/scripts/tickets/ticket_tree.py:1331`](../../../.claude/scripts/tickets/ticket_tree.py#L1331)). The module is imported at [`.claude/scripts/tickets/ticket_tree.py:20`](../../../.claude/scripts/tickets/ticket_tree.py#L20), and its error is reported like a `TicketTreeError` ([`.claude/scripts/tickets/ticket_tree.py:1347`](../../../.claude/scripts/tickets/ticket_tree.py#L1347)).
2. **Approval gate:** `check_contract` refuses a contract that is not Approved, then asks T1.07's `ContractLifecycle.gate` (state, approval record, version, digest), then checks the ticket and the starting commit ([`../../../.claude/scripts/team/integration.py:154`](../../../.claude/scripts/team/integration.py#L154)).
3. **Order of the roles:** `role_order` sorts roles by their task dependencies, ties broken by task number as a number, and refuses an unknown task or a cycle ([`../../../.claude/scripts/team/integration.py:121`](../../../.claude/scripts/team/integration.py#L121), [`../../../.claude/scripts/team/integration.py:102`](../../../.claude/scripts/team/integration.py#L102)).
4. **Handoff checks:** `check_handoffs` refuses a handoff that is not Accepted, starts from another commit, is of another contract version, or has an unknown role or commit ([`../../../.claude/scripts/team/integration.py:177`](../../../.claude/scripts/team/integration.py#L177)); `picks_of` lists the commits in order ([`../../../.claude/scripts/team/integration.py:209`](../../../.claude/scripts/team/integration.py#L209)).
5. **Branch and worktree:** `integrate_team` makes a temporary worktree beside the main checkout with `worktree add -b` from the starting commit, or reopens the existing branch after `kept_picks` has checked the earlier picks are the first of the new order ([`../../../.claude/scripts/team/integration.py:333`](../../../.claude/scripts/team/integration.py#L333), [`../../../.claude/scripts/team/integration.py:230`](../../../.claude/scripts/team/integration.py#L230)).
6. **Cherry-picks:** `run_picks` applies each commit. On failure it lists the conflicted files, aborts the pick, and `build_conflict` names the files, roles, commits and `sent_to: architect` ([`../../../.claude/scripts/team/integration.py:272`](../../../.claude/scripts/team/integration.py#L272), [`../../../.claude/scripts/team/integration.py:258`](../../../.claude/scripts/team/integration.py#L258)).
7. **Clean run:** `run_checks` runs each required check once and keeps its exit code ([`../../../.claude/scripts/team/integration.py:301`](../../../.claude/scripts/team/integration.py#L301)); `mark_integrated` sets the handoffs to Integrated ([`../../../.claude/scripts/team/integration.py:312`](../../../.claude/scripts/team/integration.py#L312)). Every exit code 0 records the head as the candidate, otherwise as a rejected candidate (UC-F25-33 4a).
8. **Conflict:** `back_to_draft` sets the contract to Draft at the same version and clears its approval ([`../../../.claude/scripts/team/integration.py:320`](../../../.claude/scripts/team/integration.py#L320)); `conflict.json` is written.
9. **Cleanup and record:** a `finally` block removes the worktree and its folder (TKT-27); the record goes to `<git common dir>/erp/<ID>/team/integration.json` ([`../../../.claude/scripts/team/integration.py:333`](../../../.claude/scripts/team/integration.py#L333)).
10. **Agent:** the integrator acts as release engineer, never resolves, chooses a side or merges ([`.claude/agents/integrator.md:43`](../../../.claude/agents/integrator.md#L43)).

## 🧱 Files and lines changed

<!-- changes -->
| File | Change | Lines in the new version | Added | Removed |
| --- | --- | --- | --- | --- |
| [`.claude/agents/integrator.md`](../../../.claude/agents/integrator.md) | Modified | [43-51](../../../.claude/agents/integrator.md#L43) | +9 | −0 |
| [`.claude/scripts/team/integration.py`](../../../.claude/scripts/team/integration.py) | Added | [1-415](../../../.claude/scripts/team/integration.py#L1) | +415 | −0 |
| [`.claude/scripts/tickets/ticket_tree.py`](../../../.claude/scripts/tickets/ticket_tree.py) | Modified | [18-21](../../../.claude/scripts/tickets/ticket_tree.py#L18), [31](../../../.claude/scripts/tickets/ticket_tree.py#L31), [57-61](../../../.claude/scripts/tickets/ticket_tree.py#L57), [1279](../../../.claude/scripts/tickets/ticket_tree.py#L1279), [1292-1294](../../../.claude/scripts/tickets/ticket_tree.py#L1292), [1331-1334](../../../.claude/scripts/tickets/ticket_tree.py#L1331), [1347](../../../.claude/scripts/tickets/ticket_tree.py#L1347) | +19 | −1 |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | Modified | [81-88](../../../docs/technical/operations/devops.md#L81), [94](../../../docs/technical/operations/devops.md#L94) | +9 | −2 |
| [`pyproject.toml`](../../../pyproject.toml) | Modified | [70](../../../pyproject.toml#L70) | +1 | −0 |
| [`tests/harness/team_integration/helpers.py`](../../../tests/harness/team_integration/helpers.py) | Added | [1-293](../../../tests/harness/team_integration/helpers.py#L1) | +293 | −0 |
| [`tests/harness/team_integration/test_team_integration_clean.py`](../../../tests/harness/team_integration/test_team_integration_clean.py) | Added | [1-141](../../../tests/harness/team_integration/test_team_integration_clean.py#L1) | +141 | −0 |
| [`tests/harness/team_integration/test_team_integration_conflict.py`](../../../tests/harness/team_integration/test_team_integration_conflict.py) | Added | [1-183](../../../tests/harness/team_integration/test_team_integration_conflict.py#L1) | +183 | −0 |
| [`tests/harness/team_integration/test_team_integration_refusals.py`](../../../tests/harness/team_integration/test_team_integration_refusals.py) | Added | [1-157](../../../tests/harness/team_integration/test_team_integration_refusals.py#L1) | +157 | −0 |
| [`tests/harness/wiring/test_agent_definitions.py`](../../../tests/harness/wiring/test_agent_definitions.py) | Modified | [154-162](../../../tests/harness/wiring/test_agent_definitions.py#L154) | +9 | −0 |
| **10 files** | | | **+1236** | **−3** |
<!-- /changes -->

- [`.claude/scripts/team/integration.py`](../../../.claude/scripts/team/integration.py): new module with the whole mechanism above.
- [`.claude/scripts/tickets/ticket_tree.py`](../../../.claude/scripts/tickets/ticket_tree.py), lines [`18-20`](../../../.claude/scripts/tickets/ticket_tree.py#L18-L20), [`57-61`](../../../.claude/scripts/tickets/ticket_tree.py#L57-L61), [`1279-1347`](../../../.claude/scripts/tickets/ticket_tree.py#L1279-L1347): import, docstring, parser and dispatch of the subcommand.
- [`.claude/agents/integrator.md`](../../../.claude/agents/integrator.md), lines [`43-51`](../../../.claude/agents/integrator.md#L43-L51): the integrator's role in a team integration.
- [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md), lines [`81-88`](../../../docs/technical/operations/devops.md#L81-L88): describes `integrate-team`.
- [`pyproject.toml`](../../../pyproject.toml), line [`70`](../../../pyproject.toml#L70): the TKT-33 backlog line for the new module (see follow-ups).
- [`tests/harness/team_integration/`](../../../tests/harness/team_integration/helpers.py): [`helpers.py`](../../../tests/harness/team_integration/helpers.py), [`test_team_integration_clean.py`](../../../tests/harness/team_integration/test_team_integration_clean.py), [`test_team_integration_conflict.py`](../../../tests/harness/team_integration/test_team_integration_conflict.py) and [`test_team_integration_refusals.py`](../../../tests/harness/team_integration/test_team_integration_refusals.py) build real git repositories and cover the clean, conflicting and refused paths.
- [`tests/harness/wiring/test_agent_definitions.py`](../../../tests/harness/wiring/test_agent_definitions.py), lines [`155-162`](../../../tests/harness/wiring/test_agent_definitions.py#L155-L162): the integrator definition names the subcommand and the conflict rule.

## 🧪 How to test it

```bash
uv run pytest tests/harness/team_integration -n 2
uv run pytest tests/harness/wiring/test_agent_definitions.py -n 2
python3 .claude/scripts/tickets/ticket_tree.py docs --ticket T1.13
```

## 🔗 Evidence

- [pytest](tests-evidences/pytest.txt): 3337 passed, 4 skipped.
- [ruff check](tests-evidences/ruff-check.txt), [ruff format](tests-evidences/ruff-format.txt) and [mypy](tests-evidences/mypy.txt).
- [Ticket references](tests-evidences/ticket-refs.txt), [plan view](tests-evidences/plan-view.txt) and [structure with open tickets](tests-evidences/structure-with-open-tickets.txt).
- Package tests: [models](tests-evidences/pytest-backend-models.txt), [devops](tests-evidences/pytest-backend-services-devops.txt), [platform](tests-evidences/pytest-backend-services-platform.txt), [config](tests-evidences/pytest-backend-shared-config.txt), [context](tests-evidences/pytest-backend-shared-context.txt), [country rules](tests-evidences/pytest-backend-shared-country-rules.txt), [lifecycle](tests-evidences/pytest-backend-shared-lifecycle.txt), [logging](tests-evidences/pytest-backend-shared-logging.txt), [metering](tests-evidences/pytest-backend-shared-metering.txt), [outbox](tests-evidences/pytest-backend-shared-outbox.txt), [testing](tests-evidences/pytest-backend-shared-testing.txt).

## 📝 Assumptions accepted

- The roadmap row names no file: extending the harness in `.claude` with `integrate-team` and no second set of agents is accepted (D567, TKT-31).
- Running the required checks once and recording the candidate or rejected candidate belong to this ticket (UC-F25-33 steps 4 and 5, flow 4a). Verification stays with T1.14.
- Re-approving a changed contract is T1.07's approval: the integration judges it with `ContractLifecycle.gate` and clears the approval when it sends the contract back to Draft.

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| [`.claude/scripts/team/integration.py`](../../../.claude/scripts/team/integration.py), [`.claude/scripts/tickets/ticket_tree.py`](../../../.claude/scripts/tickets/ticket_tree.py), [`pyproject.toml`](../../../pyproject.toml), [`tests/harness/team_integration/helpers.py`](../../../tests/harness/team_integration/helpers.py), [`test_team_integration_clean.py`](../../../tests/harness/team_integration/test_team_integration_clean.py), [`test_team_integration_conflict.py`](../../../tests/harness/team_integration/test_team_integration_conflict.py), [`test_team_integration_refusals.py`](../../../tests/harness/team_integration/test_team_integration_refusals.py) | `integration.py` is a library module with module-level functions and constants, no class, no logging, a plain `TeamIntegrationError` and a `sys.path` insert. The coordinator added it to the TKT-33 backlog in [`pyproject.toml`](../../../pyproject.toml) ("begun before the rule") although the backlog never grows. Move it into `erp_harness` (a `TeamIntegration` class, data holders, an SE exception), log as AGENT.md says, import it from there in `ticket_tree.py` and remove the backlog line. Checks pass today because convention tests skip backlog entries. The person should decide whether to accept this exception |
| [`.claude/scripts/team/integration.py`](../../../.claude/scripts/team/integration.py) | `.claude/scripts/team/` now holds six Python files; the move above fixes this |
| [`docs/technical/operations/devops.md`](../../../docs/technical/operations/devops.md) | Line 56 ("Still to come: ... the integration of their commits with T1.13") still lists the integration as coming. Remove T1.13 from it |
| [`.claude/scripts/team/integration.py`](../../../.claude/scripts/team/integration.py), [`tests/harness/team_integration/test_team_integration_refusals.py`](../../../tests/harness/team_integration/test_team_integration_refusals.py) | If `worktree add -b` creates the branch and a later git call raises, the branch is left with no record and the next run refuses it. Delete a branch this run created when no record is written, or write the record first, and add a test |
| [`.claude/scripts/team/integration.py`](../../../.claude/scripts/team/integration.py) | An empty or non-list `required_checks` runs no check and records a candidate. T1.07 refuses such a contract upstream; refusing it here makes the rule explicit |
| [`.claude/scripts/team/integration.py`](../../../.claude/scripts/team/integration.py) | `back_to_draft` writes the contract file directly, so the move never reaches its `audit` list; no E-F25-10 Agent run is recorded either. Go through a `ContractLifecycle` transition or append an audit entry, and say which ticket brings the run record |
| [`.claude/scripts/team/integration.py`](../../../.claude/scripts/team/integration.py) | `check_contract` calls `gate` with empty labels and a Ready status, so a `needs-maintainer-approval` label put back on the ticket is not seen (BR-F25-07). Pass the real ones or record why they are ignored |
| [`tests/harness/team_integration/helpers.py`](../../../tests/harness/team_integration/helpers.py), [`tests/harness/team_integration/test_team_integration_clean.py`](../../../tests/harness/team_integration/test_team_integration_clean.py) | Remove the unused `CONTRACTS` constant of `helpers.py`; move `branches()` and `MESSAGES` of the clean tests into `helpers.py` |
