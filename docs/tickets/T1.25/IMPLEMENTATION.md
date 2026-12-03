# T1.25: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- A budget warns at a set threshold, then stops the next run (D398, [`TICKET.md`](TICKET.md) criteria 2 and 3).
- Every KPI is computed from the run records of T1.12 (criterion 7); "few runs" must be said in the figures (criterion 6).
- No value the specifications do not give may be invented: thresholds and limits are configurable (TKT-8, [`PLAN.md`](PLAN.md) assumptions).
- AGENT.md: one service and one repository per entity, no `Any`, the layers `api`, `service`, `storage` and `models` only call downwards.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | What identifies a budget notice | Request, kind, threshold and budget amount | Request, kind and threshold only | A budget set back to an earlier amount raises nothing new |
| [D2](#d2) | When the budget is evaluated | After the run record is stored | Before storing it | A run that overspends is stored, then flagged |
| [D3](#d3) | How the maintainers are told | In-app notice, stored and logged | Email or GitHub delivery | No outside channel yet |
| [D4](#d4) | The minimum sample for "few runs" | 10 runs, configurable | No default | An unstated figure, put to the person |
| [D5](#d5) | Where the KPI facts come from | Optional fields on the run record | A separate store | The run record grows |
| [D6](#d6) | Who may call the routes | A role header checked by a guard | No check | The header is trusted as given |

## <a id="d1"></a>D1: What identifies a budget notice

**Chosen:** the key (request, kind, threshold, amount) · **Where:** [`backend/devops/src/erp_devops/storage/budget_notice/budget_notice.py:63-72`](../../../backend/devops/src/erp_devops/storage/budget_notice/budget_notice.py#L63-L72) · **Source:** reviewer, fix of round 1

| Option | For | Against |
| --- | --- | --- |
| ✅ Include the budget amount | A raised budget is warned at 80 % of the new amount and told again when reached (D398, BR-F22-05); covered by [`backend/devops/tests/service/budget/budget/test_budget_warnings.py:131`](../../../backend/devops/tests/service/budget/budget/test_budget_warnings.py#L131) | A budget set back to an old amount (100, 200, 100) reuses the old notices |
| Request, kind and threshold only | The first version of the plan, simple | After a raise the new budget would never warn |

**Trade-off:** a raise is the common case and is covered; the return to an old amount is left as a follow-up.

**Revisit when:** budgets are lowered in practice. Then key on the budget version (`set_at`) instead of the amount.

## <a id="d2"></a>D2: When the budget is evaluated

**Chosen:** after the record is stored · **Where:** [`backend/devops/src/erp_devops/api/v1/devops_agent_runs/devops_agent_run_router.py:74-77`](../../../backend/devops/src/erp_devops/api/v1/devops_agent_runs/devops_agent_run_router.py#L74-L77) · **Source:** read from the diff, noted by the reviewer

| Option | For | Against |
| --- | --- | --- |
| ✅ After storing | The run's own cost is counted, so the notice is at once (D398); a failure is logged and does not lose the record | The run that crosses the line is already stored |
| Before storing | Would refuse a run early | The cost of the run is not known to the figures yet, and a record would be lost on failure |

**Trade-off:** the stop is applied to the next run, as criterion 3 asks, not to the run in progress.

**Revisit when:** a run must be cut mid-way, which no specification asks.

## <a id="d3"></a>D3: How the maintainers are told

**Chosen:** a stored notice, logged at `WARNING` and listed at `/v1/budget-notices` · **Where:** [`backend/devops/src/erp_devops/service/budget/budget.py:104`](../../../backend/devops/src/erp_devops/service/budget/budget.py#L104) · **Source:** PLAN assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ In-app notice | Needs nothing outside; the console of T1.33 can list it | No email or GitHub message |
| Email and GitHub delivery | Listed in notifications.md, Channels | Not built by this ticket and no channel exists yet in this service |

**Trade-off:** criterion 2 is met with an in-app notice; the other channels wait.

**Revisit when:** T1.33 or a notification ticket adds the channels.

## <a id="d4"></a>D4: The minimum sample for "few runs"

**Chosen:** `min_runs` of 10, configurable · **Where:** [`backend/devops/src/erp_devops/models/quality_configs/quality_config.py:26`](../../../backend/devops/src/erp_devops/models/quality_configs/quality_config.py#L26) · **Source:** PLAN, approved by the person

| Option | For | Against |
| --- | --- | --- |
| ✅ 10 with a configuration key | The specifications give no value (UC-F25-19 2e); configurable as BR-F25-11 allows | The 10 itself is a proposal, not a measurement |
| No default | Invents nothing | The figures would never say "few runs" until someone set it |

**Trade-off:** a default the person approved against an unusable blank.

**Revisit when:** a specification states the minimum.

## <a id="d5"></a>D5: Where the KPI facts come from

**Chosen:** optional fields on the run record · **Where:** [`backend/devops/src/erp_devops/models/devops_agent_runs/devops_agent_run.py:126-140`](../../../backend/devops/src/erp_devops/models/devops_agent_runs/devops_agent_run.py#L126-L140) · **Source:** PLAN task K19, a plan change asked by the person

| Option | For | Against |
| --- | --- | --- |
| ✅ Fields on `AgentRun` | Criterion 7 asks every KPI to come from the run records; old records stay valid (optional) | The record of E-F25-10 grows |
| Stop the ticket | The plan's first stance if the record lacked a fact | Would leave the KPIs unbuilt |

**Trade-off:** the run record carries more, with no change to stored runs.

**Revisit when:** T1.12's record names these facts differently.

## <a id="d6"></a>D6: Who may call the routes

**Chosen:** a role header checked by a guard · **Where:** [`backend/devops/src/erp_devops/api/role_guard.py:46`](../../../backend/devops/src/erp_devops/api/role_guard.py#L46) · **Source:** read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Header checked per route | Setting is for maintainers and hosting engineers only, reading also for owners (S-F25-18, read-only) | The header is trusted as given; the review noted this |
| No check | Simplest | Anyone could set a budget |

**Trade-off:** authorisation by role without an identity provider in this service.

**Revisit when:** the service gets real authentication.

## 📝 Assumptions behind the choices

- The 80 % default threshold (BR-F22-05): supports [D1](#d1).
- The 10-run minimum approved in PLAN: supports [D4](#d4).
- EUR_PER_USD = 1: money is kept in euros, supports [D2](#d2).
- Owner read access per the Read-only state of S-F25-18: supports [D6](#d6).
