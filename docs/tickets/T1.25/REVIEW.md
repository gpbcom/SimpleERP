# T1.25: Review note

**Verdict:** ✅ Approved (confirm fixes, round 1 continued) · **Branch:** `feature/tickets`

## What changed in this fix

- A budget notice is now kept once per request, **budget amount**, kind and threshold. When the maintainers raise a request's budget, they are warned at 80 % of the new amount and told again when it is reached (D398, BR-F22-05).
- Two tests cover this: one at the service level (100 → 200, then 160 and 200 spent) and one at the repository level. The README sentence and the code graph were updated to match.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. A request costing 214.00 EUR shows its costs per kind | `test_the_costs_of_a_request_of_214_eur_are_shown_per_kind` | ✅ Pass |
| 2. Reaching the warning threshold raises a warning and tells the maintainers | `test_reaching_the_default_threshold_warns_the_maintainers_once`, `test_a_raised_budget_notifies_the_maintainers_again` | ✅ Pass (raised budgets included) |
| 3. A request over its budget is stopped when its next run would start | `test_a_request_over_its_budget_is_stopped`, `test_a_request_exactly_at_its_budget_is_stopped` | ✅ Pass |
| 4. 71 % approved first time is shown | `test_71_tickets_of_100_approved_first_time_give_71_percent` | ✅ Pass |
| 5. Counted spec checks give their pass rate | `test_the_spec_checks_counted_give_their_pass_rate` | ✅ Pass |
| 6. Few runs: the figures say so | `test_a_period_with_few_runs_says_not_enough_runs` | ✅ Pass |
| 7. Every KPI is computed from T1.12's run records | `test_every_kpi_is_computed_from_the_run_records` | ✅ Pass |

Checks: `tests-evidences/pytest-backend-devops.txt` (4006 passed, the 2 new tests included), `pytest.txt` (5654 passed), `mypy.txt` (no issues), `ruff-format.txt`, `readmes.txt` (clean).

## Look at first

- `backend/devops/src/erp_devops/storage/budgets/budget_notice_repository.py`, `_key` and `add`: the key now includes `amount_eur`. Comparing `Decimal` values ignores trailing zeros, so 200.00 and 200 match.
- `backend/devops/src/erp_devops/service/budgets/budget_service.py`, `evaluate` and `_notify` (unchanged): they pass the budget in force as `amount_eur`, so each budget version gets its own notices.
- The points from round 1 still stand: the role header is trusted as given (`api/role_guard.py`), and the run-record route checks the budget after storing the run. This service holds no company data.

## Assumptions accepted

- No new assumptions. The round 1 assumptions still hold (80 % default from BR-F22-05, 10-run minimum approved in PLAN, EUR_PER_USD = 1, owner read access per S-F25-18).

## Follow-ups

- A budget set back to an amount it had before (100 → 200 → 100) reuses the old notices. Keying on the budget version instead of the amount would cover this.
- The key order in the docstrings is inconsistent, and one README line now ends short.
- The six follow-ups from round 1, already listed in `PROGRESS.md`.
