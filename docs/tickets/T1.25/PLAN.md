# T1.25: Plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📜 D398 Budgets warn, then stop](../../specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md)
- [📝 UC-F25-18 Follow the agents' costs and budgets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)
- [📝 UC-F25-19 Measure the quality of the agents' work](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md)
- [📏 BR-F25-11 Agents are metered and audited](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [📏 BR-F25-16 Agents' spec pull requests checked first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md)
- [🗃️ E-F25-10 Agent run](../../specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- [🔀 FL-F25-04 Approve and govern](../../specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [🖥️ S-F25-18 Agent costs](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md)
- [🖥️ S-F25-19 Agent quality](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md)
<!-- /ticket:specs -->

## Summary

T1.25 builds the agents' costs, budgets and quality figures in `backend/devops` (package `erp_devops`), from the run records of T1.12. It adds models for costs (per run, per request, per kind of work, a paged list), budgets (the request's money budget, its state, the run admission with the turn limit, the maintainer notice), quality (evaluation case, KPI figure, per-kind figures, report) and their configuration. It adds a budgets storage that keeps every budget version and each notice once. It adds three services: costs; budgets (warn at the set thresholds, default 80 %, tell the maintainers once per threshold, stop the next run at 100 %, D398); and quality (the evaluation set from past requests; approval rate, rework, time to triage, time to ship, repair cycles, first-pass verification and spec-check pass rate; "not enough runs" below a configured minimum). Versioned /v1 routers expose them, and the READMEs and graphs are updated.

The graph has 18 tasks in 6 waves: 8 test-writers in wave 1, the four models layers in wave 2, storage, the costs service and the quality service in wave 3, the budgets service in wave 4, the API and its wiring in wave 5, and the READMEs in wave 6.

**For the person's decision at approval:**

- The default minimum sample of 10 runs (`quality.min_runs`), which no specification states.
- The condition that the ticket stops if T1.12's record lacks a fact a KPI needs.

## Assumptions

- The roadmap names no per-request budget amount or warning threshold: they are configurable (BR-F25-11) and warning thresholds follow D398.
- The turn limits have no value in the specifications: configurable, none invented.
- S-F25-18 and S-F25-19 are built by T1.33, so TICKET.md lists no screen (No screen line).
- The Budgets touched section links performance.md because UC-F25-18/19 cite D408 targets; the roadmap row names no budget.
- check_ticket.py was not run by the planner; anchors t1-25, s07, epics and dependencies were taken from the phase page headings.
- The devops service does not exist in this checkout yet: T1.06 creates it and T1.12 adds the run record. The plan assumes T1.06 follows the layout of backend/platform: uv package `devops`, Python package `erp_devops`, root configuration model in `models/config/`, application builder and factory in `api/`. K12 and K17 therefore own whole folders (`models/config/`, `api/`) rather than guessed file names.
- "Per kind" (UC-F25-18 acceptance criterion 1, UC-F25-19 2a, S-F25-19 "quality figures per kind of work") is read as the kind of agent work, the job kind T1.12's record carries, not the request kind (bug or feature).
- Every KPI must come from T1.12's run records (acceptance criterion 7). T1.12's record must therefore carry, per request, the facts the KPIs need: request, USER ticket and release times, approval first time, rejected and first candidate verdicts, spec check results and revision runs. If it does not, K06 or K15 report blocked rather than add fields to T1.12's files, and the ticket stops for the person.
- Money is in EUR as Decimal with 2 decimals, as in every F25 example (214.00 EUR, 0.42). This ticket has no other currency.
- No default per-request budget is set: a request without a budget is never warned or stopped, and budgets are set by maintainers or hosting engineers through the API (UC-F25-18 "Set budgets, Save").
- The default warning threshold, 80 %, and the stop at 100 % come from BR-F22-05 and BR-F22-06, the consequences of D398, and are configurable. A notice is raised once per request, kind and threshold (BR-F22-05 "once per threshold and period", with the request as the period).
- Turn limits are configurable per kind of work, with no default value (null), because no specification gives one (BR-F25-30 leaves them to the maintainers). The run admission hands the limit to the workflow.
- The minimum sample for "few runs" (UC-F25-19 2e) has no value in the specifications: `quality.min_runs` defaults to 10, a planning proposal the person confirms when approving the plan.
- Rework is read as the revision runs per request (UC-F25-13), since reports.md lists it on the dashboards without a definition. Time to triage and time to ship are given as medians in hours, and repair cycles as a mean per ticket.
- The "evaluation set from past requests" is the set of past requests of a period, one evaluation case each, over which the KPIs are computed. It is built on demand and not stored.
- "Maintainers told" is delivered as an in-app notice: stored at once, logged at WARNING and listed by `GET /v1/budget-notices` for the console of T1.33. Email and GitHub delivery (notifications.md, Channels) are not built here and are a follow-up.
- Budget changes are audited by keeping every budget version with who set it and when (UC-F25-18, "Audit events: Budgets"), rather than writing into T1.12's audit, whose interface is unknown until it is built.
- The relayed user request (`/issue-plan P1`) was addressed to the coordinator, not to this planner. Nothing was changed for it (TKT-19).
- The run that budget evaluation hooks into is T1.12's run-record route. K17 owns the whole `api/` folder so that it can add the call there.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K19](#k19) | 5 of 5 |
| 3 | [K13](#k13), [K14](#k14) | 2 of 2 |
| 4 | [K15](#k15), [K16](#k16) | 2 of 2 |
| 5 | [K17](#k17) | 1 of 1 |
| 6 | [K18](#k18) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: cost and budget models | 🧪 test-writer | none | [K09](#k09), [K10](#k10) |
| 1 | [K02](#k02) Tests: quality models | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K03](#k03) Tests: budgets and quality configuration | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K04](#k04) Tests: cost service | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K05](#k05) Tests: budget service, warnings, stop and turn limits | 🧪 test-writer | none | [K16](#k16) |
| 1 | [K06](#k06) Tests: quality service and KPIs | 🧪 test-writer | none | [K15](#k15), [K19](#k19) |
| 1 | [K07](#k07) Tests: budget and notice storage | 🧪 test-writer | none | [K13](#k13) |
| 1 | [K08](#k08) Tests: costs, budgets and quality HTTP API | 🧪 test-writer | none | [K17](#k17) |
| 2 | [K09](#k09) Models: costs | 🐍 implementer | [K01](#k01) | [K14](#k14) |
| 2 | [K10](#k10) Models: budgets, admission and notices | 🐍 implementer | [K01](#k01) | [K13](#k13), [K16](#k16) |
| 2 | [K11](#k11) Models: quality | 🐍 implementer | [K02](#k02) | [K15](#k15) |
| 2 | [K12](#k12) Models: budgets and quality configuration, conf/app.yaml | 🐍 implementer | [K03](#k03) | [K15](#k15), [K16](#k16) |
| 3 | [K13](#k13) Storage: budgets and notices | 🐍 implementer | [K07](#k07), [K10](#k10) | [K16](#k16) |
| 3 | [K14](#k14) Service: costs per run, per request and per kind | 🐍 implementer | [K04](#k04), [K09](#k09) | [K15](#k15), [K16](#k16), [K17](#k17) |
| 4 | [K15](#k15) Service: evaluation set and quality KPIs | 🐍 implementer | [K06](#k06), [K11](#k11), [K12](#k12), [K19](#k19), [K14](#k14) | [K17](#k17) |
| 4 | [K16](#k16) Service: budgets warn, then stop, with turn limits | 🐍 implementer | [K05](#k05), [K10](#k10), [K12](#k12), [K13](#k13), [K14](#k14) | [K17](#k17) |
| 5 | [K17](#k17) API: costs, budgets, admission and quality routers, and their wiring | 🐍 implementer | [K08](#k08), [K14](#k14), [K15](#k15), [K16](#k16) | [K18](#k18) |
| 6 | [K18](#k18) READMEs of the devops service and the folders above it | 📝 doc-writer | [K17](#k17) | none |
| 2 | [K19](#k19) Optional KPI facts on AgentRun (E-F25-10) so the quality KPIs of UC-F25-19 can be computed (plan change asked by the person) | 🐍 implementer | [K06](#k06) | [K15](#k15) |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: cost and budget models"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: quality models"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: budgets and quality configuration"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: cost service"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: budget service, warnings, stop and turn limits"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: quality service and KPIs"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: budget and notice storage"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: costs, budgets and quality HTTP API"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Models: costs"]:::implementer
    K10["K10 · 🐍 implementer<br/>Models: budgets, admission and notices"]:::implementer
    K11["K11 · 🐍 implementer<br/>Models: quality"]:::implementer
    K12["K12 · 🐍 implementer<br/>Models: budgets and quality configuration, conf/app.yaml"]:::implementer
    K19["K19 · 🐍 implementer<br/>Optional KPI facts on AgentRun (E-F25-10) so the quality KPIs of UC-F25-19 can be computed (plan change asked by the person)"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K13["K13 · 🐍 implementer<br/>Storage: budgets and notices"]:::implementer
    K14["K14 · 🐍 implementer<br/>Service: costs per run, per request and per kind"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Service: evaluation set and quality KPIs"]:::implementer
    K16["K16 · 🐍 implementer<br/>Service: budgets warn, then stop, with turn limits"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K17["K17 · 🐍 implementer<br/>API: costs, budgets, admission and quality routers, and their wiring"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K18["K18 · 📝 doc-writer<br/>READMEs of the devops service and the folders above it"]:::doc_writer
  end
  K01 --> K09
  K01 --> K10
  K02 --> K11
  K03 --> K12
  K07 --> K13
  K10 --> K13
  K04 --> K14
  K09 --> K14
  K06 --> K15
  K11 --> K15
  K12 --> K15
  K19 --> K15
  K14 --> K15
  K05 --> K16
  K10 --> K16
  K12 --> K16
  K13 --> K16
  K14 --> K16
  K08 --> K17
  K14 --> K17
  K15 --> K17
  K16 --> K17
  K17 --> K18
  K06 --> K19
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: cost and budget models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/costs/`
- `backend/devops/tests/models/budgets/`
- `backend/devops/tests/models/kind_costs/test_kind_cost.py`
- `backend/devops/tests/models/request_costs/test_request_costs.py`
- `backend/devops/tests/models/request_costs_pages/test_request_costs_page.py`
- `backend/devops/tests/models/run_costs/test_run_cost.py`
- `backend/devops/tests/models/budgets/test_budget_notice.py`
- `backend/devops/tests/models/budgets/test_budget_status.py`
- `backend/devops/tests/models/budgets/test_enums.py`
- `backend/devops/tests/models/request_budgets/test_request_budget.py`
- `backend/devops/tests/models/run_admissions/test_run_admission.py`

**Done when:** The test files exist under backend/devops/tests/models/costs/ and backend/devops/tests/models/budgets/. `uv run ruff check backend/devops/tests/models/costs backend/devops/tests/models/budgets` passes. `uv run --package devops pytest backend/devops/tests/models/costs -n 2` fails only because the erp_devops.models.costs and erp_devops.models.budgets modules of K09 and K10 are missing.

**Brief:**

Write the model tests (tests first, TKT-4) of the cost and budget models of the devops service. The service is `backend/devops` (uv package `devops`, Python package `erp_devops`), built by T1.06 and holding T1.12's agent run record. Read that code first, and follow `AGENT.md` (one class per file, at most five Python files per folder, the six model tests of 'Tests', no mocks).

Models to test. Each test file mirrors the source path given; the code comes in K09 and K10.
- `erp_devops.models.costs.run_cost.RunCost`: run id, request id, kind of work (the job kind of T1.12's record), cost in EUR as a `Decimal` with 2 decimals and at least 0, and turns as an int of at least 0.
- `erp_devops.models.costs.kind_cost.KindCost`: kind of work, run count and cost in EUR.
- `erp_devops.models.costs.request_costs.RequestCosts`: request id, total in EUR, its `KindCost` lines and its `RunCost` runs. The total equals the sum of the runs, checked in a model validator.
- `erp_devops.models.costs.request_costs_page.RequestCostsPage`: a page of `RequestCosts`, with page, size (bounds `SIZE_MIN`/`SIZE_MAX` as ClassVars) and total count.
- `erp_devops.models.budgets.request_budget.RequestBudget`: request id, amount in EUR (greater than 0), who set it and when.
- `erp_devops.models.budgets.budget_status.BudgetStatus`: request id, optional amount, spent, share in percent, state, and the warning thresholds reached.
- `erp_devops.models.budgets.run_admission.RunAdmission`: request id, kind of work, decision, optional turn limit, and its `BudgetStatus`.
- `erp_devops.models.budgets.budget_notice.BudgetNotice`: request id, notice kind, threshold in percent, spent, amount, raised at, and recipients 'maintainers'.
- The enums `erp_devops.models.budgets.enums`: `BudgetState` (within, warned, reached), `AdmissionDecision` (allowed, stopped) and `BudgetNoticeKind` (warning, reached).

Each model gets the six tests, and bad values assert the model's own `SE...` exception from its `exceptions` package. Also test the following: a bool is rejected for an amount; a negative cost is refused; the example of [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md) holds, a request of 214.00 EUR split per kind; the enums' members. Put several test classes of one source in a folder of its name, keeping five files or fewer per folder.

Specifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

### <a id="k02"></a>K02: Tests: quality models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/quality/`
- `backend/devops/tests/models/quality/test_enums.py`
- `backend/devops/tests/models/evaluation_cases/test_evaluation_case.py`
- `backend/devops/tests/models/kind_qualities/test_kind_quality.py`
- `backend/devops/tests/models/kpi_figures/test_kpi_figure.py`
- `backend/devops/tests/models/quality/test_quality_report.py`

**Done when:** The test files exist under backend/devops/tests/models/quality/. `uv run ruff check backend/devops/tests/models/quality` passes. `uv run --package devops pytest backend/devops/tests/models/quality -n 2` fails only because erp_devops.models.quality (K11) is missing.

**Brief:**

Write the model tests of the quality models of the devops service (`backend/devops`, package `erp_devops`, uv package `devops`; built by T1.06, run records by T1.12). The code comes in K11. Follow `AGENT.md`: the six model tests, one class per file, at most five files per folder.

Models:
- `erp_devops.models.quality.evaluation_case.EvaluationCase` is one past request of the evaluation set. It holds: request id; kind of work; requested at; USER ticket at (optional); released at (optional); approved first time (optional bool); candidate commits rejected (int of at least 0, optional); first candidate passed (optional bool); spec checks run and passed (ints of at least 0, passed at most run); and revision runs (int of at least 0). Each field comes from a KPI of [reports](docs/specs/02-functional/f25-devops-agents/reports.md) or from [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md). Test the following: a USER ticket time before the request time is refused; a release before the request is refused; passed greater than run is refused.
- `erp_devops.models.quality.kpi_figure.KpiFigure`: KPI name, value (optional: none when nothing can be computed), unit (share in percent, hours, or cycles per ticket), sample size, and enough (bool).
- `erp_devops.models.quality.kind_quality.KindQuality`: kind of work, its run count and its `KpiFigure` list.
- `erp_devops.models.quality.quality_report.QualityReport`: period from and to, the overall figures, the per-kind figures, enough, and an optional message. The message must be the text 'Not enough runs' (as on [S-F25-19](docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md)) when enough is false.
- The enum `erp_devops.models.quality.enums.KpiName`: approval rate, time to triage, time to ship, repair cycles, first-pass verification, spec check pass rate, rework.

Also test the example of [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md): 71 % of tickets approved first time is held as a share of 71.

Specifications: [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md).

### <a id="k03"></a>K03: Tests: budgets and quality configuration

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/config/budgets/`
- `backend/devops/tests/conf/test_app_yaml.py`
- `backend/devops/tests/models/budgets_configs/test_budgets_config.py`
- `backend/devops/tests/models/quality_configs/test_quality_config.py`

**Done when:** The tests exist. `uv run ruff check backend/devops/tests/models/config/budgets backend/devops/tests/conf/test_app_yaml.py` passes. `uv run --package devops pytest backend/devops/tests/models/config/budgets -n 2` fails only because K12's modules are missing.

**Brief:**

Write the tests of the configuration sections this ticket adds to the devops service (`backend/devops`, package `erp_devops`). Read T1.06's root configuration model in `erp_devops/models/config/` and its test `tests/conf/test_app_yaml.py` first. The code comes in K12.

Models:
- `erp_devops.models.config.budgets.budgets_config.BudgetsConfig`. `warning_thresholds_pct` is a list of ints in (0, 100), sorted and unique, default `[80]`, from [BR-F22-05](docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-05-warn-at-thresholds.md), the consequence of [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md). `turn_limits` maps a kind of work to an int of 1 or more, default empty. `default_turn_limit` is an optional int of 1 or more, default none, because no specification gives a value ([BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md) says the maintainers configure it).
- `erp_devops.models.config.budgets.quality_config.QualityConfig`. `min_runs` is an int of 1 or more, default 10. The default is a planning assumption the person confirms, and the 'few runs' case of [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md) depends on it.

Give each the six model tests, plus these: a threshold of 0 or 100 or more is refused; unsorted thresholds are refused; a bool is rejected. Extend `tests/conf/test_app_yaml.py` so that `conf/app.yaml` loads with the new `budgets` and `quality` sections, every default written out (`AGENT.md`, Layout).

Specifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md) ('Configurable: Budgets'), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

### <a id="k04"></a>K04: Tests: cost service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/costs/`
- `backend/devops/tests/service/cost/test_cost.py`
- `backend/devops/tests/service/cost/test_cost_service_page.py`
- `backend/devops/tests/service/cost/helpers.py`
- `backend/devops/tests/service/cost/conftest.py`
- `backend/devops/tests/service/cost/test_cost_service_performance.py`

**Done when:** `uv run ruff check backend/devops/tests/service/costs` passes. `uv run --package devops pytest backend/devops/tests/service/costs -n 2` fails only because K09's and K14's code is missing.

**Brief:**

Write the tests of `erp_devops.service.costs.cost_service.CostService` (code in K14) in the devops service (`backend/devops`). The service reads T1.12's agent run records through T1.12's run repository in `erp_devops/storage/` (read it first, and use the real repository on a temporary store, never a mock). It computes:
- the costs of one run (`RunCost`);
- the costs of one request, its total and its lines per kind of work (`RequestCosts`);
- a page of requests with their costs (`RequestCostsPage`), paged on the server, newest first.

Cases:
- Acceptance criterion 1 of TICKET.md: a request whose runs cost 214.00 EUR in total gives 214.00 split per kind of work, with no rounding loss (`Decimal`).
- A request with no run gives a total of 0.00 and no lines.
- An unknown request raises the service's own `SE...` error.
- A page beyond the last is empty.
- Building the first page over 10,000 records of a temporary store takes under 1 second ([performance](docs/specs/05-non-functional/performance.md), D408).

The models are those of K09 (`erp_devops.models.costs`). Follow `AGENT.md` 'Tests'.

Specifications: [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [performance](docs/specs/05-non-functional/performance.md), [DevOps design](docs/technical/operations/devops.md). The cost models of K09 are authoritative: read RunCost.request and .work_kind, KindCost.work_kind and .runs, RequestCosts.request and RequestCostsPage.items (never request_id, kind, run_count or requests).

### <a id="k05"></a>K05: Tests: budget service, warnings, stop and turn limits

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/budgets/`
- `backend/devops/tests/service/budget/budget/test_budget_setting.py`
- `backend/devops/tests/service/budget/budget/test_budget_warnings.py`
- `backend/devops/tests/service/budget/conftest.py`
- `backend/devops/tests/service/budget/helpers.py`
- `backend/devops/tests/service/run_admission/test_run_admission.py`
- `backend/devops/tests/service/assemblies/test_budget_services.py`

**Done when:** `uv run ruff check backend/devops/tests/service/budgets` passes. `uv run --package devops pytest backend/devops/tests/service/budgets -n 2` fails only because the code of K10, K12, K13, K14 and K16 is missing.

**Brief:**

Write the tests of the budget service of the devops service (`backend/devops`, package `erp_devops`). The code comes in K16: `erp_devops.service.budgets.budget_service.BudgetService` and `erp_devops.service.budgets.admission_service.AdmissionService`. Use real objects: the budget storage of K13 (`erp_devops.storage.budgets`) on a temporary store, T1.12's run repository on a temporary store, the `CostService` of K14 and the `BudgetsConfig` of K12.

Behaviour, from [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F22-05](docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-05-warn-at-thresholds.md) and [BR-F22-06](docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-06-stop-at-budget-legal-duties-kept.md):
1. A budget is set on a request by a maintainer or a hosting engineer and saved with who set it and when. Every change is kept, because budgets are audited ([UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)).
2. `evaluate(request_id)` follows this behaviour:
   - Spending that reaches a warning threshold (default 80 %) sets the state to warned and records one `BudgetNotice` of kind warning for the maintainers ([notifications](docs/specs/02-functional/f25-devops-agents/notifications.md): 'Agent budget reached | maintainers | at once'). This is acceptance criterion 2.
   - Evaluating again does not record a second notice for the same threshold.
   - At 100 % or more, the state becomes reached and one notice of kind reached is recorded.
   - A request without a budget stays within and records nothing.
3. `AdmissionService.admit(request_id, kind)` decides whether the next run may start:
   - A request whose spending is at or over its budget gets a stopped decision, and the run never starts (acceptance criterion 3). A run in progress is not touched, as D398 says: stopped cleanly, never half-written.
   - Raising the budget makes the next admission allowed again ([BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md): 'resumes only once the budget is raised').
   - The admission carries the turn limit of the kind from `BudgetsConfig.turn_limits`, else `default_turn_limit`, else none.
4. An invalid budget amount raises the model's exception, and an unknown request raises the service's `SE...` error.

Specifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md).

### <a id="k06"></a>K06: Tests: quality service and KPIs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/quality/`
- `backend/devops/tests/models/devops_agent_runs/test_devops_agent_run.py`
- `backend/devops/tests/models/devops_agent_runs/test_enums.py`
- `backend/devops/tests/service/quality/conftest.py`
- `backend/devops/tests/service/quality/helpers.py`
- `backend/devops/tests/service/evaluation_set_builder/test_evaluation_set_builder.py`
- `backend/devops/tests/service/kpi_calculator/test_kpi_calculator.py`
- `backend/devops/tests/service/quality/test_quality.py`
- `backend/devops/tests/service/quality/test_quality_service_performance.py`

**Done when:** `uv run ruff check backend/devops/tests/service/quality` passes. `uv run --package devops pytest backend/devops/tests/service/quality -n 2` fails only because the code of K11, K12 and K15 is missing.

**Brief:**

Write the tests of the quality service of the devops service (`backend/devops`, package `erp_devops`). The code comes in K15. The classes:
- `erp_devops.service.quality.evaluation_set_builder.EvaluationSetBuilder` builds the evaluation set: one `EvaluationCase` per past request of a period, from T1.12's run records grouped by request.
- `erp_devops.service.quality.kpi_calculator.KpiCalculator` computes the KPIs of [reports](docs/specs/02-functional/f25-devops-agents/reports.md) from a list of cases.
- `erp_devops.service.quality.quality_service.QualityService` reads the records of a period, builds the set and returns a `QualityReport`, overall and per kind of work.

Read T1.12's run record model and repository first, and build records with them on a temporary store. If T1.12's record does not carry a fact a KPI needs, do not invent a field: report the task as blocked and name the missing fact (TKT-8, TKT-19).

KPI definitions ([reports](docs/specs/02-functional/f25-devops-agents/reports.md)):
- Approval rate: the share of agent tickets approved first time.
- Time to triage: from the request to the USER ticket, in hours, median.
- Time to ship: from the request to the release, in hours, median.
- Repair cycles: the candidate commits rejected per ticket before the draft pull request, as a mean.
- First-pass verification: the share of tickets whose first candidate commit passes.
- Spec check pass rate: the spec checks passed over the spec checks run ([BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md)).
- Rework: the revision runs per request.

Cases:
- Acceptance criterion 4: 71 of 100 tickets approved first time give 71 %.
- Acceptance criterion 5: spec checks counted give their pass rate.
- Acceptance criterion 6: fewer runs than `QualityConfig.min_runs` give enough false and the message 'Not enough runs', overall and per kind.
- Acceptance criterion 7: every KPI above is computed from T1.12's run records.
- A case lacking a fact, such as a request not yet shipped, is left out of that KPI's sample only.
- Figures are given per kind of work (UC-F25-19, 2a).
- A report over 10,000 records takes under 5 seconds ([performance](docs/specs/05-non-functional/performance.md)).

Specifications: [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [reports](docs/specs/02-functional/f25-devops-agents/reports.md), [DevOps design](docs/technical/operations/devops.md). Plan change approved by the person on 2026-12-02: the KPI facts become OPTIONAL fields of AgentRun (E-F25-10), implemented by K19 after you. Write their tests first in tests/models/runs/test_agent_run.py and test_enums.py (keep every existing test): requested_at, user_ticket_at, released_at (timezone-aware, optional), approved_first_time, first_candidate_passed, revision (optional bool), candidates_rejected, spec_checks_run, spec_checks_passed (int >= 0, default 0, passed &lt;= run), work_kind (optional WorkKind StrEnum with the kinds of work the F25 specifications name); a record without these keys still loads; user_ticket_at and released_at before requested_at are refused. Then write the KPI tests against these names.

### <a id="k07"></a>K07: Tests: budget and notice storage

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/budgets/`
- `backend/devops/tests/storage/budget_notice/helpers.py`
- `backend/devops/tests/storage/budget_notice/test_budget_notice.py`
- `backend/devops/tests/storage/request_budget/test_request_budget.py`

**Done when:** `uv run ruff check backend/devops/tests/storage/budgets` passes. `uv run --package devops pytest backend/devops/tests/storage/budgets -n 2` fails only because the code of K10 and K13 is missing.

**Brief:**

Write the tests of the budgets storage of the devops service (`backend/devops`, package `erp_devops`). The code comes in K13. Use the same storage technology T1.12's run repository uses (read it first), on a temporary store, with no mocks. Classes:
- `erp_devops.storage.budgets.request_budget_repository.RequestBudgetRepository`. It saves a `RequestBudget` as a new version and never overwrites one, because budgets are audited ([UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)). It reads the latest budget of a request (none when unset) and the history of a request, oldest first.
- `erp_devops.storage.budgets.budget_notice_repository.BudgetNoticeRepository`. It adds a `BudgetNotice` only once per request, kind and threshold, and says whether it was added. It lists the notices newest first, paged on the server ([performance](docs/specs/05-non-functional/performance.md)).

Also test that an unreadable store raises the storage layer's own `SE...Error`, with the cause kept. The models are those of K10 (`erp_devops.models.budgets`).

Specifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). Build BudgetNotice with its field notice_kind (the helper parameter may stay kind).

### <a id="k08"></a>K08: Tests: costs, budgets and quality HTTP API

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/costs/`
- `backend/devops/tests/api/v1/budgets/`
- `backend/devops/tests/api/v1/quality/`
- `backend/devops/tests/api/v1/costs/conftest.py`
- `backend/devops/tests/api/v1/costs/helpers.py`
- `backend/devops/tests/api/v1/costs/test_costs_router.py`
- `backend/devops/tests/api/v1/budgets/conftest.py`
- `backend/devops/tests/api/v1/budgets/test_budget_notices.py`
- `backend/devops/tests/api/v1/budgets/test_budgets_router.py`
- `backend/devops/tests/api/v1/budgets/test_budgets_run_admission.py`
- `backend/devops/tests/api/v1/quality/conftest.py`
- `backend/devops/tests/api/v1/quality/test_quality_router.py`

**Done when:** `uv run ruff check backend/devops/tests/api/v1/costs backend/devops/tests/api/v1/budgets backend/devops/tests/api/v1/quality` passes. Pytest on those folders fails only because the code of K09 to K17 is missing.

**Brief:**

Write the API tests, with FastAPI's `TestClient` on the application built by `AppFactory(config).build()` (`backend/devops/src/erp_devops/api/app_factory.py`), with a `DevopsConfig` on a temporary store and conf. Follow T1.06's and T1.12's existing API tests for building the app and the caller's rights. The code comes in K17. Every route is versioned under `/v1`.

Routes of `erp_devops.api.v1.costs.costs_router.CostsRouter`, for the maintainer and the hosting engineer, read-only for owners ([S-F25-18](docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md)):
- `GET /v1/costs/requests?page=&size=` gives a `RequestCostsPage`.
- `GET /v1/costs/requests/{request_id}` gives `RequestCosts`, per run and per kind. This is acceptance criterion 1, with 214.00 EUR.

Routes of `erp_devops.api.v1.budgets.budgets_router.BudgetsRouter`:
- `PUT /v1/requests/{request_id}/budget` is for the maintainer and the hosting engineer only, and saves the budget.
- `GET /v1/requests/{request_id}/budget` gives the `BudgetStatus`.
- `GET /v1/requests/{request_id}/run-admission?kind=` gives a `RunAdmission`. It is stopped when the request is over its budget (acceptance criterion 3), and carries the turn limit.
- `GET /v1/budget-notices?page=&size=` gives the maintainers' notices.

Also test that a run record sent to T1.12's run-record route, which takes the spending to the warning threshold, makes one warning notice appear at once (acceptance criterion 2, [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md)).

Route of `erp_devops.api.v1.quality.quality_router.QualityRouter`, for the maintainer only:
- `GET /v1/quality?from=&to=` gives the `QualityReport` (acceptance criteria 4 to 7), with 'Not enough runs' when there are few runs.

Cases: a caller without the role is refused, as T1.12's rights refuse; bad parameters are refused with problem+json; the first page of each list answers within 1 second ([performance](docs/specs/05-non-functional/performance.md)).

Specifications: [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). The runs of the quality API tests carry a work_kind (bug or feature): the quality report groups runs by work_kind, never by workflow.

### <a id="k09"></a>K09: Models: costs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/costs/`
- `backend/devops/src/erp_devops/models/kind_costs/__init__.py`
- `backend/devops/src/erp_devops/models/kind_costs/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/kind_costs/exceptions/kind_cost_exceptions.py`
- `backend/devops/src/erp_devops/models/request_costs/exceptions/request_costs_exceptions.py`
- `backend/devops/src/erp_devops/models/request_costs_pages/exceptions/request_costs_page_exceptions.py`
- `backend/devops/src/erp_devops/models/run_costs/exceptions/run_cost_exceptions.py`
- `backend/devops/src/erp_devops/models/kind_costs/kind_cost.py`
- `backend/devops/src/erp_devops/models/request_costs/request_costs.py`
- `backend/devops/src/erp_devops/models/request_costs_pages/request_costs_page.py`
- `backend/devops/src/erp_devops/models/run_costs/run_cost.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/costs -n 2` passes, and `uv run ruff check backend/devops/src/erp_devops/models/costs` and `uv run mypy backend/devops/src` pass.

**Brief:**

Implement the cost models that K01's tests in `backend/devops/tests/models/costs/` describe, under `backend/devops/src/erp_devops/models/costs/`: `RunCost` (run_cost.py), `KindCost` (kind_cost.py), `RequestCosts` (request_costs.py) and `RequestCostsPage` (request_costs_page.py), with their `exceptions/` package, one file per exception, re-exported by a sorted `__all__`.

Follow `AGENT.md` 'Pydantic models':
- `Field(description=...)` on every field, and `validate_<field>` validators with `mode="before"` that raise their own exception.
- `extra="forbid"`, and `frozen=True` because figures do not change.
- Amounts as `Decimal` in EUR, 2 decimals; bool rejected.
- The total of a request checked against its runs in a model validator.
- No logging in models, at most five files per folder.

Read T1.12's run record model so that the kind of work and the run id use the same types.

Specifications: [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

### <a id="k10"></a>K10: Models: budgets, admission and notices

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K13](#k13), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/budgets/`
- `backend/devops/src/erp_devops/models/budgets/__init__.py`
- `backend/devops/src/erp_devops/models/budgets/budget_notice.py`
- `backend/devops/src/erp_devops/models/budgets/budget_status.py`
- `backend/devops/src/erp_devops/models/budgets/enums.py`
- `backend/devops/src/erp_devops/models/budgets/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/budgets/exceptions/budget_notice_exceptions.py`
- `backend/devops/src/erp_devops/models/budgets/exceptions/budget_status_exceptions.py`
- `backend/devops/src/erp_devops/models/request_budgets/exceptions/request_budget_exceptions.py`
- `backend/devops/src/erp_devops/models/run_admissions/exceptions/run_admission_exceptions.py`
- `backend/devops/src/erp_devops/models/request_budgets/request_budget.py`
- `backend/devops/src/erp_devops/models/run_admissions/run_admission.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/budgets -n 2` passes, and ruff check and mypy pass on backend/devops/src.

**Brief:**

Implement the budget models that K01's tests in `backend/devops/tests/models/budgets/` describe, under `backend/devops/src/erp_devops/models/budgets/`: `RequestBudget` (request_budget.py), `BudgetStatus` (budget_status.py), `RunAdmission` (run_admission.py) and `BudgetNotice` (budget_notice.py). The enums go in `enums/` (`BudgetState`, `AdmissionDecision`, `BudgetNoticeKind`; `StrEnum` with `@unique`, members listed under `Attributes:`), and the exceptions in `exceptions/`. Each enums or exceptions package's `__init__.py` re-exports everything under it with a sorted `__all__`.

Rules of `AGENT.md` 'Pydantic models' and 'Data and enums' apply. Amounts are `Decimal` EUR, the share in percent, and the threshold an int in (0, 100]; amount and threshold bounds are ClassVars `<FIELD>_MIN`/`<FIELD>_MAX`. Models do not log.

Specifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md).

### <a id="k11"></a>K11: Models: quality

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/quality/`
- `backend/devops/src/erp_devops/models/quality/__init__.py`
- `backend/devops/src/erp_devops/models/quality/enums.py`
- `backend/devops/src/erp_devops/models/evaluation_cases/evaluation_case.py`
- `backend/devops/src/erp_devops/models/quality/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/evaluation_cases/exceptions/evaluation_case_exceptions.py`
- `backend/devops/src/erp_devops/models/kind_qualities/exceptions/kind_quality_exceptions.py`
- `backend/devops/src/erp_devops/models/kpi_figures/exceptions/kpi_figure_exceptions.py`
- `backend/devops/src/erp_devops/models/quality/exceptions/quality_report_exceptions.py`
- `backend/devops/src/erp_devops/models/kind_qualities/kind_quality.py`
- `backend/devops/src/erp_devops/models/kpi_figures/kpi_figure.py`
- `backend/devops/src/erp_devops/models/quality/quality_report.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/quality -n 2` passes, and ruff check and mypy pass on backend/devops/src.

**Brief:**

Implement the quality models that K02's tests in `backend/devops/tests/models/quality/` describe, under `backend/devops/src/erp_devops/models/quality/`: `EvaluationCase` (evaluation_case.py), `KpiFigure` (kpi_figure.py), `KindQuality` (kind_quality.py) and `QualityReport` (quality_report.py), with `enums/kpi_name.py` (`KpiName`, a `StrEnum` with `@unique`) and `exceptions/`.

The cross-field rules go in `@model_validator(mode="after")`: USER ticket and release not before the request; spec checks passed at most run; message 'Not enough runs' when enough is false. Follow `AGENT.md`: frozen, `extra="forbid"`, one class per file, at most five files per folder, no logging.

Specifications: [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [reports](docs/specs/02-functional/f25-devops-agents/reports.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md).

### <a id="k12"></a>K12: Models: budgets and quality configuration, conf/app.yaml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K15](#k15), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/config/`
- `backend/devops/conf/app.yaml`
- `backend/devops/tests/models/devops_configs/test_devops_config.py`
- `backend/devops/src/erp_devops/models/config/__init__.py`
- `backend/devops/src/erp_devops/models/budgets_configs/__init__.py`
- `backend/devops/src/erp_devops/models/budgets_configs/budgets_config.py`
- `backend/devops/src/erp_devops/models/budgets_configs/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/budgets_configs/exceptions/budgets_config_exceptions.py`
- `backend/devops/src/erp_devops/models/quality_configs/exceptions/quality_config_exceptions.py`
- `backend/devops/src/erp_devops/models/quality_configs/quality_config.py`
- `backend/devops/src/erp_devops/models/copies_configs/__init__.py`
- `backend/devops/src/erp_devops/models/copies_configs/copies_config.py`
- `backend/devops/src/erp_devops/models/copies_configs/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/copies_configs/exceptions/copies_config_exceptions.py`
- `backend/devops/src/erp_devops/models/devops_configs/devops_config.py`
- `backend/devops/src/erp_devops/models/config/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/devops_configs/exceptions/devops_config_exceptions.py`
- `backend/devops/src/erp_devops/models/config/intake/__init__.py`
- `backend/devops/src/erp_devops/models/config/intake/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/github_app_configs/exceptions/github_app_config_exceptions.py`
- `backend/devops/src/erp_devops/models/intake_configs/exceptions/intake_config_exceptions.py`
- `backend/devops/src/erp_devops/models/github_app_configs/github_app_config.py`
- `backend/devops/src/erp_devops/models/intake_configs/intake_config.py`
- `backend/devops/src/erp_devops/models/config/triage_targets/__init__.py`
- `backend/devops/src/erp_devops/models/config/triage_targets/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/triage_targets/exceptions/triage_target_exceptions.py`
- `backend/devops/src/erp_devops/models/triage_targets_configs/exceptions/triage_targets_config_exceptions.py`
- `backend/devops/src/erp_devops/models/triage_targets/triage_target.py`
- `backend/devops/src/erp_devops/models/triage_targets_configs/triage_targets_config.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/config backend/devops/tests/conf -n 2` passes, and ruff check and mypy pass on backend/devops/src.

**Brief:**

Implement `BudgetsConfig` (`erp_devops/models/config/budgets/budgets_config.py`) and `QualityConfig` (`erp_devops/models/config/budgets/quality_config.py`) with their exceptions, as K03's tests describe. Then add them as the `budgets` and `quality` sections of T1.06's root configuration model in `erp_devops/models/config/`. Write every default out in `backend/devops/conf/app.yaml`:
- `budgets.warning_thresholds_pct: [80]`, from [BR-F22-05](docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-05-warn-at-thresholds.md) under [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md);
- `budgets.turn_limits: {}`;
- `budgets.default_turn_limit: null`;
- `quality.min_runs: 10`.

Configuration sections use `extra="forbid", validate_default=True` (`AGENT.md`). Keep T1.06's existing sections and tests passing.

Specifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md). Update test_devops_config.py so the expected DevopsConfig sections include budgets and quality.

### <a id="k13"></a>K13: Storage: budgets and notices

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K07](#k07), [K10](#k10) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/budgets/`
- `backend/devops/src/erp_devops/storage/request_budget/__init__.py`
- `backend/devops/src/erp_devops/storage/budget_notice/budget_notice.py`
- `backend/devops/src/erp_devops/storage/request_budget/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/request_budget/exceptions/request_budget_storage_errors.py`
- `backend/devops/src/erp_devops/storage/request_budget/request_budget.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/budgets -n 2` passes, and ruff check and mypy pass on backend/devops/src.

**Brief:**

Implement `RequestBudgetRepository` (request_budget_repository.py) and `BudgetNoticeRepository` (budget_notice_repository.py) under `backend/devops/src/erp_devops/storage/budgets/`, with `exceptions/` (a layer base `SEBudgetStorageError` and its specific errors), as K07's tests in `backend/devops/tests/storage/budgets/` describe.

Use the storage technology T1.12's run repository uses. Rules:
- Budget versions are appended, never overwritten: budgets are audited ([UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)).
- A notice is stored once per request, kind and threshold.
- Lists are paged on the server ([performance](docs/specs/05-non-functional/performance.md)).

Storage only reads and writes, with no business rule. Follow `AGENT.md`: the logger as the last constructor argument, log at ERROR before raising, keep the cause, lazy log arguments, docstrings.

Specifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

### <a id="k14"></a>K14: Service: costs per run, per request and per kind

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K09](#k09) | [K15](#k15), [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/costs/`
- `backend/devops/src/erp_devops/storage/devops_agent_run/devops_agent_run.py`
- `backend/devops/tests/storage/devops_agent_run/test_devops_agent_run.py`
- `backend/devops/src/erp_devops/service/cost/__init__.py`
- `backend/devops/src/erp_devops/service/cost/cost.py`
- `backend/devops/src/erp_devops/service/cost/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/cost/exceptions/cost_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/costs -n 2` passes, and ruff check and mypy pass on backend/devops/src.

**Brief:**

Implement `CostService` (`backend/devops/src/erp_devops/service/cost/cost.py`) with its `exceptions/` package, as K04's tests in `backend/devops/tests/service/costs/` describe. It reads T1.12's agent run records through T1.12's run repository and gives:
- the costs of one run;
- the costs of one request, its total and its lines per kind of work (acceptance criterion 1, 214.00 EUR);
- a page of requests with their costs, paged on the server, with the first page within 1 second ([performance](docs/specs/05-non-functional/performance.md)).

Sum with `Decimal` and no float. Log what was done at INFO and decisions at DEBUG; log an unknown request at ERROR before raising the service's own `SE...` error. `service` imports `storage` and `models` only (`AGENT.md`).

Specifications: [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [DevOps design](docs/technical/operations/devops.md). Add the public `async def list_all(self) -> List[AgentRun]` to AgentRunRepository (it returns every run, through _all()) with its test in test_agent_run_repository.py; CostService reads every run through it. The K09 cost models are authoritative and never change in this task: when a K04 service test reads a name the models do not have, report that test file (backend/devops/tests/service/costs/...) in blocked_by, never a model file.

### <a id="k15"></a>K15: Service: evaluation set and quality KPIs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K06](#k06), [K11](#k11), [K12](#k12), [K19](#k19), [K14](#k14) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/quality/`
- `backend/devops/src/erp_devops/service/quality/__init__.py`
- `backend/devops/src/erp_devops/service/evaluation_set_builder/evaluation_set_builder.py`
- `backend/devops/src/erp_devops/service/quality/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/quality/exceptions/quality_errors.py`
- `backend/devops/src/erp_devops/service/kpi_calculator/kpi_calculator.py`
- `backend/devops/src/erp_devops/service/quality/quality.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/quality -n 2` passes, and ruff check and mypy pass on backend/devops/src.

**Brief:**

Implement `EvaluationSetBuilder` (evaluation_set_builder.py), `KpiCalculator` (kpi_calculator.py) and `QualityService` (quality_service.py) under `backend/devops/src/erp_devops/service/quality/`, with `exceptions/`, as K06's tests in `backend/devops/tests/service/quality/` describe.
- The builder turns T1.12's run records of a period into one `EvaluationCase` per past request.
- The calculator computes approval rate, time to triage, time to ship, repair cycles, first-pass verification, spec check pass rate and rework, as [reports](docs/specs/02-functional/f25-devops-agents/reports.md) and [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md) define them. Each KPI is computed on the cases that carry its fact.
- The service returns the `QualityReport`, overall and per kind of work. It sets enough false and the message 'Not enough runs' below `QualityConfig.min_runs` (acceptance criterion 6), and answers within 5 seconds on 10,000 records ([performance](docs/specs/05-non-functional/performance.md)).

If T1.12's record lacks a fact a KPI needs, report blocked and never add a field to T1.12's files (TKT-8, TKT-19). Follow `AGENT.md` for logging, docstrings and the layers.

Specifications: [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [reports](docs/specs/02-functional/f25-devops-agents/reports.md). Read every run through AgentRunRepository.list_all() (added by K14), never the protected _all().

### <a id="k16"></a>K16: Service: budgets warn, then stop, with turn limits

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K10](#k10), [K12](#k12), [K13](#k13), [K14](#k14) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/budgets/`
- `backend/devops/src/erp_devops/service/assemblies/budget_services.py`
- `backend/devops/tests/service/assemblies/test_budget_services.py`
- `backend/devops/src/erp_devops/service/budget/__init__.py`
- `backend/devops/src/erp_devops/service/run_admission/run_admission.py`
- `backend/devops/src/erp_devops/service/budget/budget.py`
- `backend/devops/src/erp_devops/service/budget/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/budget/exceptions/budget_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/budgets -n 2` passes, and ruff check and mypy pass on backend/devops/src.

**Brief:**

Implement `BudgetService` (budget_service.py) and `AdmissionService` (admission_service.py) under `backend/devops/src/erp_devops/service/budgets/`, with `exceptions/`, as K05's tests in `backend/devops/tests/service/budgets/` describe.
- `BudgetService` sets a request's budget (a new audited version) and gives its `BudgetStatus` from `CostService`'s total.
- `BudgetService.evaluate(request_id)` raises one warning notice for the maintainers per threshold reached (default 80 %, [BR-F22-05](docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-05-warn-at-thresholds.md)), and one reached notice at 100 % ([notifications](docs/specs/02-functional/f25-devops-agents/notifications.md): 'Agent budget reached | maintainers | at once'). Log each notice at WARNING.
- `AdmissionService.admit(request_id, kind)` stops the next run of a request at or over its budget and allows it again once the budget is raised ([D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)). It never touches a run in progress, and it carries the kind's turn limit from `BudgetsConfig`.

The acceptance criteria are 2 and 3. Follow `AGENT.md`: the logger as the last constructor argument, every method logging at its levels, and `match`/`case` on the enums.

Specifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md). Also write service/budgets/budget_services.py: class BudgetServices(store: StoreConfig, budgets: BudgetsConfig, quality: QualityConfig, logger: Optional[Logger] = None), the assembler the api layer uses (as CopyServices does for the copies), which builds one AgentRunRepository(Path(store.runs_path)), RequestBudgetRepository(folder / "budgets.jsonl") and BudgetNoticeRepository(folder / "budget_notices.jsonl") with folder = Path(store.runs_path).parent, and exposes cost_service, budget_service, admission_service and quality_service; with its test in tests/service/budgets/test_budget_services.py.

### <a id="k17"></a>K17: API: costs, budgets, admission and quality routers, and their wiring

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K08](#k08), [K14](#k14), [K15](#k15), [K16](#k16) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/`
- `backend/devops/conf/catalogs/error_codes.yaml`
- `backend/devops/tests/api/test_app_factory.py`
- `backend/devops/tests/api/openapi_before.json`
- `backend/devops/src/erp_devops/api/__init__.py`
- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/src/erp_devops/api/app_lifespan.py`
- `backend/devops/src/erp_devops/api/dependencies.py`
- `backend/devops/src/erp_devops/api/exception_handlers/__init__.py`
- `backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py`
- `backend/devops/src/erp_devops/api/exception_handlers/problem_handler.py`
- `backend/devops/src/erp_devops/api/exception_handlers/read_problem_handler.py`
- `backend/devops/src/erp_devops/api/copy_mcp_servers/__init__.py`
- `backend/devops/src/erp_devops/api/copy_mcp_servers/copy_mcp_server.py`
- `backend/devops/src/erp_devops/api/v1/__init__.py`
- `backend/devops/src/erp_devops/api/v1/audit/__init__.py`
- `backend/devops/src/erp_devops/api/v1/audit/audit_router.py`
- `backend/devops/src/erp_devops/api/v1/copies/__init__.py`
- `backend/devops/src/erp_devops/api/v1/copies/copy_router.py`
- `backend/devops/src/erp_devops/api/v1/health.py`
- `backend/devops/src/erp_devops/api/v1/intake/__init__.py`
- `backend/devops/src/erp_devops/api/v1/requests/requests.py`
- `backend/devops/src/erp_devops/api/v1/user_features/user_features.py`
- `backend/devops/src/erp_devops/api/v1/user_tickets/user_tickets.py`
- `backend/devops/src/erp_devops/api/v1/rights/__init__.py`
- `backend/devops/src/erp_devops/api/v1/devops_agent_rights/devops_agent_rights_router.py`
- `backend/devops/src/erp_devops/api/v1/runs/__init__.py`
- `backend/devops/src/erp_devops/api/v1/devops_agent_runs/devops_agent_run_router.py`
- `backend/devops/src/erp_devops/api/v1/runs/run_problem_builder.py`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes in full, with `uv run ruff check backend/devops` and `uv run mypy backend/devops/src`.

**Brief:**

Implement the `/v1` routers K08's tests in `backend/devops/tests/api/v1/{costs,budgets,quality}/` describe:
- `CostsRouter` (`api/v1/costs/costs_router.py`);
- `BudgetsRouter` (`api/v1/budgets/budgets_router.py`), with the run-admission and the budget-notices routes;
- `QualityRouter` (`api/v1/quality/quality_router.py`).

Each router is a class holding an `APIRouter`, like T1.06's routers. Register them in `AppFactory.build()` of T1.06's application factory (`backend/devops/src/erp_devops/api/app_factory.py`), with the caller's rights of T1.12: costs for the maintainer and the hosting engineer, read-only for owners ([S-F25-18](docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md)); quality for the maintainer ([S-F25-19](docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md)); setting a budget for the maintainer and the hosting engineer.

After T1.12's run-record route stores a record, call `BudgetService.evaluate` for its request, so that the maintainers are told at once (acceptance criterion 2). Add any new problem codes to `conf/catalogs/error_codes.yaml`. Regenerate `backend/devops/tests/api/openapi_before.json`, the snapshot that `backend/devops/tests/api/test_openapi.py` compares to the OpenAPI document, from `AppFactory(DevopsConfig()).build().openapi()`, with sorted keys and a two-space indent. Keep `backend/devops/tests/api/test_app_factory.py` passing, and write the wiring tests there: it counts the endpoints and wants every route under `/v1/` and tagged, so update its count. Routers call `service` only and hold no business rule; `api` never imports `storage` (`AGENT.md`).

Specifications: [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md), [performance](docs/specs/05-non-functional/performance.md), [repository layout](docs/technical/architecture/repository-layout.md).

### <a id="k18"></a>K18: READMEs of the devops service and the folders above it

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K17](#k17) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/`
- `backend/README.md`
- `backend/.graphify/`
- `backend/devops/.graphify/GRAPH_REPORT.md`
- `backend/devops/.graphify/graph.svg`
- `backend/.graphify/GRAPH_REPORT.md`
- `backend/.graphify/graph.svg`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.

**Brief:**

Update, with the `readme` skill (`.claude/skills/readme/`) and TKT-29, the README of `backend/devops/` and that of `backend/`.

The devops README gets:
- the costs per run, per request and per kind;
- the request's budget, warned at the set thresholds then stopping the next run ([D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md)), with the maintainers told ([notifications](docs/specs/02-functional/f25-devops-agents/notifications.md));
- the turn limits;
- the quality KPIs and the evaluation set ([reports](docs/specs/02-functional/f25-devops-agents/reports.md), [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md));
- the `/v1` routes;
- the `budgets` and `quality` configuration sections.

It covers business logic with the IDs ([UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md)), how it works step by step with links to the files and a Mermaid diagram, and the tree. Say that the screens come with T1.33 and the platform's cost management with P3. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. Invent nothing (TKT-8).

### <a id="k19"></a>K19: Optional KPI facts on AgentRun (E-F25-10) so the quality KPIs of UC-F25-19 can be computed (plan change asked by the person)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K06](#k06) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/devops_agent_runs/devops_agent_run.py`
- `backend/devops/src/erp_devops/models/devops_agent_runs/enums.py`
- `backend/devops/src/erp_devops/models/devops_agent_runs/exceptions/devops_agent_run_exceptions.py`
- `backend/devops/src/erp_devops/models/evaluation_cases/exceptions/__init__.py`

**Done when:** uv run --package devops pytest backend/devops/tests/models/runs -n 2 passes; an AgentRun stored before this change (no new keys) still loads; ruff and mypy pass on the changed files.

**Brief:**

Ticket T1.25 (docs/tickets/T1.25/TICKET.md), plan change approved by the person on 2026-12-02: the quality KPIs of UC-F25-19 need facts per run that T1.12's AgentRun (E-F25-10 Agent run, BR-F25-11) does not hold. Add them to AgentRun as OPTIONAL fields, each with its Field(description=...) and its own validator and exception (AGENT.md, Pydantic models), every default None (or 0 / [] where a count or list), so every record already stored still loads unchanged: requested_at (the request's creation time), user_ticket_at (the USER ticket's time), released_at (the release time), approved_first_time (bool), first_candidate_passed (bool), candidates_rejected (int >= 0, candidate commits rejected before the draft pull request), spec_checks_run and spec_checks_passed (int >= 0, BR-F25-16; passed &lt;= run), revision (bool, a revision run) and work_kind (a new StrEnum WorkKind in models/runs/enums.py with the kinds of work the F25 specifications name, sorted). Datetimes are timezone-aware; a model validator refuses user_ticket_at or released_at before requested_at and spec_checks_passed above spec_checks_run. Keep every existing field and validator; make K06's tests in tests/models/runs pass (do not edit them; a wrong test goes back to K06). Do not touch the repository or any other model. Re-export the ten new exceptions from exceptions/__init__.py, in its sorted __all__.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: cost and budget models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/costs/",
      "backend/devops/tests/models/budgets/",
      "backend/devops/tests/models/kind_costs/test_kind_cost.py",
      "backend/devops/tests/models/request_costs/test_request_costs.py",
      "backend/devops/tests/models/request_costs_pages/test_request_costs_page.py",
      "backend/devops/tests/models/run_costs/test_run_cost.py",
      "backend/devops/tests/models/budgets/test_budget_notice.py",
      "backend/devops/tests/models/budgets/test_budget_status.py",
      "backend/devops/tests/models/budgets/test_enums.py",
      "backend/devops/tests/models/request_budgets/test_request_budget.py",
      "backend/devops/tests/models/run_admissions/test_run_admission.py"
    ],
    "brief": "Write the model tests (tests first, TKT-4) of the cost and budget models of the devops service. The service is `backend/devops` (uv package `devops`, Python package `erp_devops`), built by T1.06 and holding T1.12's agent run record. Read that code first, and follow `AGENT.md` (one class per file, at most five Python files per folder, the six model tests of 'Tests', no mocks).\n\nModels to test. Each test file mirrors the source path given; the code comes in K09 and K10.\n- `erp_devops.models.costs.run_cost.RunCost`: run id, request id, kind of work (the job kind of T1.12's record), cost in EUR as a `Decimal` with 2 decimals and at least 0, and turns as an int of at least 0.\n- `erp_devops.models.costs.kind_cost.KindCost`: kind of work, run count and cost in EUR.\n- `erp_devops.models.costs.request_costs.RequestCosts`: request id, total in EUR, its `KindCost` lines and its `RunCost` runs. The total equals the sum of the runs, checked in a model validator.\n- `erp_devops.models.costs.request_costs_page.RequestCostsPage`: a page of `RequestCosts`, with page, size (bounds `SIZE_MIN`/`SIZE_MAX` as ClassVars) and total count.\n- `erp_devops.models.budgets.request_budget.RequestBudget`: request id, amount in EUR (greater than 0), who set it and when.\n- `erp_devops.models.budgets.budget_status.BudgetStatus`: request id, optional amount, spent, share in percent, state, and the warning thresholds reached.\n- `erp_devops.models.budgets.run_admission.RunAdmission`: request id, kind of work, decision, optional turn limit, and its `BudgetStatus`.\n- `erp_devops.models.budgets.budget_notice.BudgetNotice`: request id, notice kind, threshold in percent, spent, amount, raised at, and recipients 'maintainers'.\n- The enums `erp_devops.models.budgets.enums`: `BudgetState` (within, warned, reached), `AdmissionDecision` (allowed, stopped) and `BudgetNoticeKind` (warning, reached).\n\nEach model gets the six tests, and bad values assert the model's own `SE...` exception from its `exceptions` package. Also test the following: a bool is rejected for an amount; a negative cost is refused; the example of [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md) holds, a request of 214.00 EUR split per kind; the enums' members. Put several test classes of one source in a folder of its name, keeping five files or fewer per folder.\n\nSpecifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).",
    "done_when": "The test files exist under backend/devops/tests/models/costs/ and backend/devops/tests/models/budgets/. `uv run ruff check backend/devops/tests/models/costs backend/devops/tests/models/budgets` passes. `uv run --package devops pytest backend/devops/tests/models/costs -n 2` fails only because the erp_devops.models.costs and erp_devops.models.budgets modules of K09 and K10 are missing.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: quality models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/quality/",
      "backend/devops/tests/models/quality/test_enums.py",
      "backend/devops/tests/models/evaluation_cases/test_evaluation_case.py",
      "backend/devops/tests/models/kind_qualities/test_kind_quality.py",
      "backend/devops/tests/models/kpi_figures/test_kpi_figure.py",
      "backend/devops/tests/models/quality/test_quality_report.py"
    ],
    "brief": "Write the model tests of the quality models of the devops service (`backend/devops`, package `erp_devops`, uv package `devops`; built by T1.06, run records by T1.12). The code comes in K11. Follow `AGENT.md`: the six model tests, one class per file, at most five files per folder.\n\nModels:\n- `erp_devops.models.quality.evaluation_case.EvaluationCase` is one past request of the evaluation set. It holds: request id; kind of work; requested at; USER ticket at (optional); released at (optional); approved first time (optional bool); candidate commits rejected (int of at least 0, optional); first candidate passed (optional bool); spec checks run and passed (ints of at least 0, passed at most run); and revision runs (int of at least 0). Each field comes from a KPI of [reports](docs/specs/02-functional/f25-devops-agents/reports.md) or from [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md). Test the following: a USER ticket time before the request time is refused; a release before the request is refused; passed greater than run is refused.\n- `erp_devops.models.quality.kpi_figure.KpiFigure`: KPI name, value (optional: none when nothing can be computed), unit (share in percent, hours, or cycles per ticket), sample size, and enough (bool).\n- `erp_devops.models.quality.kind_quality.KindQuality`: kind of work, its run count and its `KpiFigure` list.\n- `erp_devops.models.quality.quality_report.QualityReport`: period from and to, the overall figures, the per-kind figures, enough, and an optional message. The message must be the text 'Not enough runs' (as on [S-F25-19](docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md)) when enough is false.\n- The enum `erp_devops.models.quality.enums.KpiName`: approval rate, time to triage, time to ship, repair cycles, first-pass verification, spec check pass rate, rework.\n\nAlso test the example of [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md): 71 % of tickets approved first time is held as a share of 71.\n\nSpecifications: [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md).",
    "done_when": "The test files exist under backend/devops/tests/models/quality/. `uv run ruff check backend/devops/tests/models/quality` passes. `uv run --package devops pytest backend/devops/tests/models/quality -n 2` fails only because erp_devops.models.quality (K11) is missing.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: budgets and quality configuration",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/config/budgets/",
      "backend/devops/tests/conf/test_app_yaml.py",
      "backend/devops/tests/models/budgets_configs/test_budgets_config.py",
      "backend/devops/tests/models/quality_configs/test_quality_config.py"
    ],
    "brief": "Write the tests of the configuration sections this ticket adds to the devops service (`backend/devops`, package `erp_devops`). Read T1.06's root configuration model in `erp_devops/models/config/` and its test `tests/conf/test_app_yaml.py` first. The code comes in K12.\n\nModels:\n- `erp_devops.models.config.budgets.budgets_config.BudgetsConfig`. `warning_thresholds_pct` is a list of ints in (0, 100), sorted and unique, default `[80]`, from [BR-F22-05](docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-05-warn-at-thresholds.md), the consequence of [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md). `turn_limits` maps a kind of work to an int of 1 or more, default empty. `default_turn_limit` is an optional int of 1 or more, default none, because no specification gives a value ([BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md) says the maintainers configure it).\n- `erp_devops.models.config.budgets.quality_config.QualityConfig`. `min_runs` is an int of 1 or more, default 10. The default is a planning assumption the person confirms, and the 'few runs' case of [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md) depends on it.\n\nGive each the six model tests, plus these: a threshold of 0 or 100 or more is refused; unsorted thresholds are refused; a bool is rejected. Extend `tests/conf/test_app_yaml.py` so that `conf/app.yaml` loads with the new `budgets` and `quality` sections, every default written out (`AGENT.md`, Layout).\n\nSpecifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md) ('Configurable: Budgets'), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).",
    "done_when": "The tests exist. `uv run ruff check backend/devops/tests/models/config/budgets backend/devops/tests/conf/test_app_yaml.py` passes. `uv run --package devops pytest backend/devops/tests/models/config/budgets -n 2` fails only because K12's modules are missing.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: cost service",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/costs/",
      "backend/devops/tests/service/cost/test_cost.py",
      "backend/devops/tests/service/cost/test_cost_service_page.py",
      "backend/devops/tests/service/cost/helpers.py",
      "backend/devops/tests/service/cost/conftest.py",
      "backend/devops/tests/service/cost/test_cost_service_performance.py"
    ],
    "brief": "Write the tests of `erp_devops.service.costs.cost_service.CostService` (code in K14) in the devops service (`backend/devops`). The service reads T1.12's agent run records through T1.12's run repository in `erp_devops/storage/` (read it first, and use the real repository on a temporary store, never a mock). It computes:\n- the costs of one run (`RunCost`);\n- the costs of one request, its total and its lines per kind of work (`RequestCosts`);\n- a page of requests with their costs (`RequestCostsPage`), paged on the server, newest first.\n\nCases:\n- Acceptance criterion 1 of TICKET.md: a request whose runs cost 214.00 EUR in total gives 214.00 split per kind of work, with no rounding loss (`Decimal`).\n- A request with no run gives a total of 0.00 and no lines.\n- An unknown request raises the service's own `SE...` error.\n- A page beyond the last is empty.\n- Building the first page over 10,000 records of a temporary store takes under 1 second ([performance](docs/specs/05-non-functional/performance.md), D408).\n\nThe models are those of K09 (`erp_devops.models.costs`). Follow `AGENT.md` 'Tests'.\n\nSpecifications: [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [performance](docs/specs/05-non-functional/performance.md), [DevOps design](docs/technical/operations/devops.md). The cost models of K09 are authoritative: read RunCost.request and .work_kind, KindCost.work_kind and .runs, RequestCosts.request and RequestCostsPage.items (never request_id, kind, run_count or requests).",
    "done_when": "`uv run ruff check backend/devops/tests/service/costs` passes. `uv run --package devops pytest backend/devops/tests/service/costs -n 2` fails only because K09's and K14's code is missing.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: budget service, warnings, stop and turn limits",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/budgets/",
      "backend/devops/tests/service/budget/budget/test_budget_setting.py",
      "backend/devops/tests/service/budget/budget/test_budget_warnings.py",
      "backend/devops/tests/service/budget/conftest.py",
      "backend/devops/tests/service/budget/helpers.py",
      "backend/devops/tests/service/run_admission/test_run_admission.py",
      "backend/devops/tests/service/assemblies/test_budget_services.py"
    ],
    "brief": "Write the tests of the budget service of the devops service (`backend/devops`, package `erp_devops`). The code comes in K16: `erp_devops.service.budgets.budget_service.BudgetService` and `erp_devops.service.budgets.admission_service.AdmissionService`. Use real objects: the budget storage of K13 (`erp_devops.storage.budgets`) on a temporary store, T1.12's run repository on a temporary store, the `CostService` of K14 and the `BudgetsConfig` of K12.\n\nBehaviour, from [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F22-05](docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-05-warn-at-thresholds.md) and [BR-F22-06](docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-06-stop-at-budget-legal-duties-kept.md):\n1. A budget is set on a request by a maintainer or a hosting engineer and saved with who set it and when. Every change is kept, because budgets are audited ([UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)).\n2. `evaluate(request_id)` follows this behaviour:\n   - Spending that reaches a warning threshold (default 80 %) sets the state to warned and records one `BudgetNotice` of kind warning for the maintainers ([notifications](docs/specs/02-functional/f25-devops-agents/notifications.md): 'Agent budget reached | maintainers | at once'). This is acceptance criterion 2.\n   - Evaluating again does not record a second notice for the same threshold.\n   - At 100 % or more, the state becomes reached and one notice of kind reached is recorded.\n   - A request without a budget stays within and records nothing.\n3. `AdmissionService.admit(request_id, kind)` decides whether the next run may start:\n   - A request whose spending is at or over its budget gets a stopped decision, and the run never starts (acceptance criterion 3). A run in progress is not touched, as D398 says: stopped cleanly, never half-written.\n   - Raising the budget makes the next admission allowed again ([BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md): 'resumes only once the budget is raised').\n   - The admission carries the turn limit of the kind from `BudgetsConfig.turn_limits`, else `default_turn_limit`, else none.\n4. An invalid budget amount raises the model's exception, and an unknown request raises the service's `SE...` error.\n\nSpecifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md).",
    "done_when": "`uv run ruff check backend/devops/tests/service/budgets` passes. `uv run --package devops pytest backend/devops/tests/service/budgets -n 2` fails only because the code of K10, K12, K13, K14 and K16 is missing.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: quality service and KPIs",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/quality/",
      "backend/devops/tests/models/devops_agent_runs/test_devops_agent_run.py",
      "backend/devops/tests/models/devops_agent_runs/test_enums.py",
      "backend/devops/tests/service/quality/conftest.py",
      "backend/devops/tests/service/quality/helpers.py",
      "backend/devops/tests/service/evaluation_set_builder/test_evaluation_set_builder.py",
      "backend/devops/tests/service/kpi_calculator/test_kpi_calculator.py",
      "backend/devops/tests/service/quality/test_quality.py",
      "backend/devops/tests/service/quality/test_quality_service_performance.py"
    ],
    "brief": "Write the tests of the quality service of the devops service (`backend/devops`, package `erp_devops`). The code comes in K15. The classes:\n- `erp_devops.service.quality.evaluation_set_builder.EvaluationSetBuilder` builds the evaluation set: one `EvaluationCase` per past request of a period, from T1.12's run records grouped by request.\n- `erp_devops.service.quality.kpi_calculator.KpiCalculator` computes the KPIs of [reports](docs/specs/02-functional/f25-devops-agents/reports.md) from a list of cases.\n- `erp_devops.service.quality.quality_service.QualityService` reads the records of a period, builds the set and returns a `QualityReport`, overall and per kind of work.\n\nRead T1.12's run record model and repository first, and build records with them on a temporary store. If T1.12's record does not carry a fact a KPI needs, do not invent a field: report the task as blocked and name the missing fact (TKT-8, TKT-19).\n\nKPI definitions ([reports](docs/specs/02-functional/f25-devops-agents/reports.md)):\n- Approval rate: the share of agent tickets approved first time.\n- Time to triage: from the request to the USER ticket, in hours, median.\n- Time to ship: from the request to the release, in hours, median.\n- Repair cycles: the candidate commits rejected per ticket before the draft pull request, as a mean.\n- First-pass verification: the share of tickets whose first candidate commit passes.\n- Spec check pass rate: the spec checks passed over the spec checks run ([BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md)).\n- Rework: the revision runs per request.\n\nCases:\n- Acceptance criterion 4: 71 of 100 tickets approved first time give 71 %.\n- Acceptance criterion 5: spec checks counted give their pass rate.\n- Acceptance criterion 6: fewer runs than `QualityConfig.min_runs` give enough false and the message 'Not enough runs', overall and per kind.\n- Acceptance criterion 7: every KPI above is computed from T1.12's run records.\n- A case lacking a fact, such as a request not yet shipped, is left out of that KPI's sample only.\n- Figures are given per kind of work (UC-F25-19, 2a).\n- A report over 10,000 records takes under 5 seconds ([performance](docs/specs/05-non-functional/performance.md)).\n\nSpecifications: [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [reports](docs/specs/02-functional/f25-devops-agents/reports.md), [DevOps design](docs/technical/operations/devops.md). Plan change approved by the person on 2026-12-02: the KPI facts become OPTIONAL fields of AgentRun (E-F25-10), implemented by K19 after you. Write their tests first in tests/models/runs/test_agent_run.py and test_enums.py (keep every existing test): requested_at, user_ticket_at, released_at (timezone-aware, optional), approved_first_time, first_candidate_passed, revision (optional bool), candidates_rejected, spec_checks_run, spec_checks_passed (int >= 0, default 0, passed <= run), work_kind (optional WorkKind StrEnum with the kinds of work the F25 specifications name); a record without these keys still loads; user_ticket_at and released_at before requested_at are refused. Then write the KPI tests against these names.",
    "done_when": "`uv run ruff check backend/devops/tests/service/quality` passes. `uv run --package devops pytest backend/devops/tests/service/quality -n 2` fails only because the code of K11, K12 and K15 is missing.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: budget and notice storage",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/budgets/",
      "backend/devops/tests/storage/budget_notice/helpers.py",
      "backend/devops/tests/storage/budget_notice/test_budget_notice.py",
      "backend/devops/tests/storage/request_budget/test_request_budget.py"
    ],
    "brief": "Write the tests of the budgets storage of the devops service (`backend/devops`, package `erp_devops`). The code comes in K13. Use the same storage technology T1.12's run repository uses (read it first), on a temporary store, with no mocks. Classes:\n- `erp_devops.storage.budgets.request_budget_repository.RequestBudgetRepository`. It saves a `RequestBudget` as a new version and never overwrites one, because budgets are audited ([UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)). It reads the latest budget of a request (none when unset) and the history of a request, oldest first.\n- `erp_devops.storage.budgets.budget_notice_repository.BudgetNoticeRepository`. It adds a `BudgetNotice` only once per request, kind and threshold, and says whether it was added. It lists the notices newest first, paged on the server ([performance](docs/specs/05-non-functional/performance.md)).\n\nAlso test that an unreadable store raises the storage layer's own `SE...Error`, with the cause kept. The models are those of K10 (`erp_devops.models.budgets`).\n\nSpecifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). Build BudgetNotice with its field notice_kind (the helper parameter may stay kind).",
    "done_when": "`uv run ruff check backend/devops/tests/storage/budgets` passes. `uv run --package devops pytest backend/devops/tests/storage/budgets -n 2` fails only because the code of K10 and K13 is missing.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: costs, budgets and quality HTTP API",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/costs/",
      "backend/devops/tests/api/v1/budgets/",
      "backend/devops/tests/api/v1/quality/",
      "backend/devops/tests/api/v1/costs/conftest.py",
      "backend/devops/tests/api/v1/costs/helpers.py",
      "backend/devops/tests/api/v1/costs/test_costs_router.py",
      "backend/devops/tests/api/v1/budgets/conftest.py",
      "backend/devops/tests/api/v1/budgets/test_budget_notices.py",
      "backend/devops/tests/api/v1/budgets/test_budgets_router.py",
      "backend/devops/tests/api/v1/budgets/test_budgets_run_admission.py",
      "backend/devops/tests/api/v1/quality/conftest.py",
      "backend/devops/tests/api/v1/quality/test_quality_router.py"
    ],
    "brief": "Write the API tests, with FastAPI's `TestClient` on the application built by `AppFactory(config).build()` (`backend/devops/src/erp_devops/api/app_factory.py`), with a `DevopsConfig` on a temporary store and conf. Follow T1.06's and T1.12's existing API tests for building the app and the caller's rights. The code comes in K17. Every route is versioned under `/v1`.\n\nRoutes of `erp_devops.api.v1.costs.costs_router.CostsRouter`, for the maintainer and the hosting engineer, read-only for owners ([S-F25-18](docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md)):\n- `GET /v1/costs/requests?page=&size=` gives a `RequestCostsPage`.\n- `GET /v1/costs/requests/{request_id}` gives `RequestCosts`, per run and per kind. This is acceptance criterion 1, with 214.00 EUR.\n\nRoutes of `erp_devops.api.v1.budgets.budgets_router.BudgetsRouter`:\n- `PUT /v1/requests/{request_id}/budget` is for the maintainer and the hosting engineer only, and saves the budget.\n- `GET /v1/requests/{request_id}/budget` gives the `BudgetStatus`.\n- `GET /v1/requests/{request_id}/run-admission?kind=` gives a `RunAdmission`. It is stopped when the request is over its budget (acceptance criterion 3), and carries the turn limit.\n- `GET /v1/budget-notices?page=&size=` gives the maintainers' notices.\n\nAlso test that a run record sent to T1.12's run-record route, which takes the spending to the warning threshold, makes one warning notice appear at once (acceptance criterion 2, [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md)).\n\nRoute of `erp_devops.api.v1.quality.quality_router.QualityRouter`, for the maintainer only:\n- `GET /v1/quality?from=&to=` gives the `QualityReport` (acceptance criteria 4 to 7), with 'Not enough runs' when there are few runs.\n\nCases: a caller without the role is refused, as T1.12's rights refuse; bad parameters are refused with problem+json; the first page of each list answers within 1 second ([performance](docs/specs/05-non-functional/performance.md)).\n\nSpecifications: [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). The runs of the quality API tests carry a work_kind (bug or feature): the quality report groups runs by work_kind, never by workflow.",
    "done_when": "`uv run ruff check backend/devops/tests/api/v1/costs backend/devops/tests/api/v1/budgets backend/devops/tests/api/v1/quality` passes. Pytest on those folders fails only because the code of K09 to K17 is missing.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Models: costs",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/costs/",
      "backend/devops/src/erp_devops/models/kind_costs/__init__.py",
      "backend/devops/src/erp_devops/models/kind_costs/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/kind_costs/exceptions/kind_cost_exceptions.py",
      "backend/devops/src/erp_devops/models/request_costs/exceptions/request_costs_exceptions.py",
      "backend/devops/src/erp_devops/models/request_costs_pages/exceptions/request_costs_page_exceptions.py",
      "backend/devops/src/erp_devops/models/run_costs/exceptions/run_cost_exceptions.py",
      "backend/devops/src/erp_devops/models/kind_costs/kind_cost.py",
      "backend/devops/src/erp_devops/models/request_costs/request_costs.py",
      "backend/devops/src/erp_devops/models/request_costs_pages/request_costs_page.py",
      "backend/devops/src/erp_devops/models/run_costs/run_cost.py"
    ],
    "brief": "Implement the cost models that K01's tests in `backend/devops/tests/models/costs/` describe, under `backend/devops/src/erp_devops/models/costs/`: `RunCost` (run_cost.py), `KindCost` (kind_cost.py), `RequestCosts` (request_costs.py) and `RequestCostsPage` (request_costs_page.py), with their `exceptions/` package, one file per exception, re-exported by a sorted `__all__`.\n\nFollow `AGENT.md` 'Pydantic models':\n- `Field(description=...)` on every field, and `validate_<field>` validators with `mode=\"before\"` that raise their own exception.\n- `extra=\"forbid\"`, and `frozen=True` because figures do not change.\n- Amounts as `Decimal` in EUR, 2 decimals; bool rejected.\n- The total of a request checked against its runs in a model validator.\n- No logging in models, at most five files per folder.\n\nRead T1.12's run record model so that the kind of work and the run id use the same types.\n\nSpecifications: [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/costs -n 2` passes, and `uv run ruff check backend/devops/src/erp_devops/models/costs` and `uv run mypy backend/devops/src` pass.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Models: budgets, admission and notices",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/budgets/",
      "backend/devops/src/erp_devops/models/budgets/__init__.py",
      "backend/devops/src/erp_devops/models/budgets/budget_notice.py",
      "backend/devops/src/erp_devops/models/budgets/budget_status.py",
      "backend/devops/src/erp_devops/models/budgets/enums.py",
      "backend/devops/src/erp_devops/models/budgets/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/budgets/exceptions/budget_notice_exceptions.py",
      "backend/devops/src/erp_devops/models/budgets/exceptions/budget_status_exceptions.py",
      "backend/devops/src/erp_devops/models/request_budgets/exceptions/request_budget_exceptions.py",
      "backend/devops/src/erp_devops/models/run_admissions/exceptions/run_admission_exceptions.py",
      "backend/devops/src/erp_devops/models/request_budgets/request_budget.py",
      "backend/devops/src/erp_devops/models/run_admissions/run_admission.py"
    ],
    "brief": "Implement the budget models that K01's tests in `backend/devops/tests/models/budgets/` describe, under `backend/devops/src/erp_devops/models/budgets/`: `RequestBudget` (request_budget.py), `BudgetStatus` (budget_status.py), `RunAdmission` (run_admission.py) and `BudgetNotice` (budget_notice.py). The enums go in `enums/` (`BudgetState`, `AdmissionDecision`, `BudgetNoticeKind`; `StrEnum` with `@unique`, members listed under `Attributes:`), and the exceptions in `exceptions/`. Each enums or exceptions package's `__init__.py` re-exports everything under it with a sorted `__all__`.\n\nRules of `AGENT.md` 'Pydantic models' and 'Data and enums' apply. Amounts are `Decimal` EUR, the share in percent, and the threshold an int in (0, 100]; amount and threshold bounds are ClassVars `<FIELD>_MIN`/`<FIELD>_MAX`. Models do not log.\n\nSpecifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/budgets -n 2` passes, and ruff check and mypy pass on backend/devops/src.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Models: quality",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/quality/",
      "backend/devops/src/erp_devops/models/quality/__init__.py",
      "backend/devops/src/erp_devops/models/quality/enums.py",
      "backend/devops/src/erp_devops/models/evaluation_cases/evaluation_case.py",
      "backend/devops/src/erp_devops/models/quality/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/evaluation_cases/exceptions/evaluation_case_exceptions.py",
      "backend/devops/src/erp_devops/models/kind_qualities/exceptions/kind_quality_exceptions.py",
      "backend/devops/src/erp_devops/models/kpi_figures/exceptions/kpi_figure_exceptions.py",
      "backend/devops/src/erp_devops/models/quality/exceptions/quality_report_exceptions.py",
      "backend/devops/src/erp_devops/models/kind_qualities/kind_quality.py",
      "backend/devops/src/erp_devops/models/kpi_figures/kpi_figure.py",
      "backend/devops/src/erp_devops/models/quality/quality_report.py"
    ],
    "brief": "Implement the quality models that K02's tests in `backend/devops/tests/models/quality/` describe, under `backend/devops/src/erp_devops/models/quality/`: `EvaluationCase` (evaluation_case.py), `KpiFigure` (kpi_figure.py), `KindQuality` (kind_quality.py) and `QualityReport` (quality_report.py), with `enums/kpi_name.py` (`KpiName`, a `StrEnum` with `@unique`) and `exceptions/`.\n\nThe cross-field rules go in `@model_validator(mode=\"after\")`: USER ticket and release not before the request; spec checks passed at most run; message 'Not enough runs' when enough is false. Follow `AGENT.md`: frozen, `extra=\"forbid\"`, one class per file, at most five files per folder, no logging.\n\nSpecifications: [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [reports](docs/specs/02-functional/f25-devops-agents/reports.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/quality -n 2` passes, and ruff check and mypy pass on backend/devops/src.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Models: budgets and quality configuration, conf/app.yaml",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/config/",
      "backend/devops/conf/app.yaml",
      "backend/devops/tests/models/devops_configs/test_devops_config.py",
      "backend/devops/src/erp_devops/models/config/__init__.py",
      "backend/devops/src/erp_devops/models/budgets_configs/__init__.py",
      "backend/devops/src/erp_devops/models/budgets_configs/budgets_config.py",
      "backend/devops/src/erp_devops/models/budgets_configs/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/budgets_configs/exceptions/budgets_config_exceptions.py",
      "backend/devops/src/erp_devops/models/quality_configs/exceptions/quality_config_exceptions.py",
      "backend/devops/src/erp_devops/models/quality_configs/quality_config.py",
      "backend/devops/src/erp_devops/models/copies_configs/__init__.py",
      "backend/devops/src/erp_devops/models/copies_configs/copies_config.py",
      "backend/devops/src/erp_devops/models/copies_configs/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/copies_configs/exceptions/copies_config_exceptions.py",
      "backend/devops/src/erp_devops/models/devops_configs/devops_config.py",
      "backend/devops/src/erp_devops/models/config/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/devops_configs/exceptions/devops_config_exceptions.py",
      "backend/devops/src/erp_devops/models/config/intake/__init__.py",
      "backend/devops/src/erp_devops/models/config/intake/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/github_app_configs/exceptions/github_app_config_exceptions.py",
      "backend/devops/src/erp_devops/models/intake_configs/exceptions/intake_config_exceptions.py",
      "backend/devops/src/erp_devops/models/github_app_configs/github_app_config.py",
      "backend/devops/src/erp_devops/models/intake_configs/intake_config.py",
      "backend/devops/src/erp_devops/models/config/triage_targets/__init__.py",
      "backend/devops/src/erp_devops/models/config/triage_targets/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/triage_targets/exceptions/triage_target_exceptions.py",
      "backend/devops/src/erp_devops/models/triage_targets_configs/exceptions/triage_targets_config_exceptions.py",
      "backend/devops/src/erp_devops/models/triage_targets/triage_target.py",
      "backend/devops/src/erp_devops/models/triage_targets_configs/triage_targets_config.py"
    ],
    "brief": "Implement `BudgetsConfig` (`erp_devops/models/config/budgets/budgets_config.py`) and `QualityConfig` (`erp_devops/models/config/budgets/quality_config.py`) with their exceptions, as K03's tests describe. Then add them as the `budgets` and `quality` sections of T1.06's root configuration model in `erp_devops/models/config/`. Write every default out in `backend/devops/conf/app.yaml`:\n- `budgets.warning_thresholds_pct: [80]`, from [BR-F22-05](docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-05-warn-at-thresholds.md) under [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md);\n- `budgets.turn_limits: {}`;\n- `budgets.default_turn_limit: null`;\n- `quality.min_runs: 10`.\n\nConfiguration sections use `extra=\"forbid\", validate_default=True` (`AGENT.md`). Keep T1.06's existing sections and tests passing.\n\nSpecifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md). Update test_devops_config.py so the expected DevopsConfig sections include budgets and quality.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/config backend/devops/tests/conf -n 2` passes, and ruff check and mypy pass on backend/devops/src.",
    "wave": 2
  },
  {
    "id": "K13",
    "title": "Storage: budgets and notices",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K10"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/budgets/",
      "backend/devops/src/erp_devops/storage/request_budget/__init__.py",
      "backend/devops/src/erp_devops/storage/budget_notice/budget_notice.py",
      "backend/devops/src/erp_devops/storage/request_budget/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/request_budget/exceptions/request_budget_storage_errors.py",
      "backend/devops/src/erp_devops/storage/request_budget/request_budget.py"
    ],
    "brief": "Implement `RequestBudgetRepository` (request_budget_repository.py) and `BudgetNoticeRepository` (budget_notice_repository.py) under `backend/devops/src/erp_devops/storage/budgets/`, with `exceptions/` (a layer base `SEBudgetStorageError` and its specific errors), as K07's tests in `backend/devops/tests/storage/budgets/` describe.\n\nUse the storage technology T1.12's run repository uses. Rules:\n- Budget versions are appended, never overwritten: budgets are audited ([UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)).\n- A notice is stored once per request, kind and threshold.\n- Lists are paged on the server ([performance](docs/specs/05-non-functional/performance.md)).\n\nStorage only reads and writes, with no business rule. Follow `AGENT.md`: the logger as the last constructor argument, log at ERROR before raising, keep the cause, lazy log arguments, docstrings.\n\nSpecifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [notifications](docs/specs/02-functional/f25-devops-agents/notifications.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/budgets -n 2` passes, and ruff check and mypy pass on backend/devops/src.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Service: costs per run, per request and per kind",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K09"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/costs/",
      "backend/devops/src/erp_devops/storage/devops_agent_run/devops_agent_run.py",
      "backend/devops/tests/storage/devops_agent_run/test_devops_agent_run.py",
      "backend/devops/src/erp_devops/service/cost/__init__.py",
      "backend/devops/src/erp_devops/service/cost/cost.py",
      "backend/devops/src/erp_devops/service/cost/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/cost/exceptions/cost_errors.py"
    ],
    "brief": "Implement `CostService` (`backend/devops/src/erp_devops/service/cost/cost.py`) with its `exceptions/` package, as K04's tests in `backend/devops/tests/service/costs/` describe. It reads T1.12's agent run records through T1.12's run repository and gives:\n- the costs of one run;\n- the costs of one request, its total and its lines per kind of work (acceptance criterion 1, 214.00 EUR);\n- a page of requests with their costs, paged on the server, with the first page within 1 second ([performance](docs/specs/05-non-functional/performance.md)).\n\nSum with `Decimal` and no float. Log what was done at INFO and decisions at DEBUG; log an unknown request at ERROR before raising the service's own `SE...` error. `service` imports `storage` and `models` only (`AGENT.md`).\n\nSpecifications: [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [DevOps design](docs/technical/operations/devops.md). Add the public `async def list_all(self) -> List[AgentRun]` to AgentRunRepository (it returns every run, through _all()) with its test in test_agent_run_repository.py; CostService reads every run through it. The K09 cost models are authoritative and never change in this task: when a K04 service test reads a name the models do not have, report that test file (backend/devops/tests/service/costs/...) in blocked_by, never a model file.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/costs -n 2` passes, and ruff check and mypy pass on backend/devops/src.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Service: evaluation set and quality KPIs",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K11",
      "K12",
      "K19",
      "K14"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/quality/",
      "backend/devops/src/erp_devops/service/quality/__init__.py",
      "backend/devops/src/erp_devops/service/evaluation_set_builder/evaluation_set_builder.py",
      "backend/devops/src/erp_devops/service/quality/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/quality/exceptions/quality_errors.py",
      "backend/devops/src/erp_devops/service/kpi_calculator/kpi_calculator.py",
      "backend/devops/src/erp_devops/service/quality/quality.py"
    ],
    "brief": "Implement `EvaluationSetBuilder` (evaluation_set_builder.py), `KpiCalculator` (kpi_calculator.py) and `QualityService` (quality_service.py) under `backend/devops/src/erp_devops/service/quality/`, with `exceptions/`, as K06's tests in `backend/devops/tests/service/quality/` describe.\n- The builder turns T1.12's run records of a period into one `EvaluationCase` per past request.\n- The calculator computes approval rate, time to triage, time to ship, repair cycles, first-pass verification, spec check pass rate and rework, as [reports](docs/specs/02-functional/f25-devops-agents/reports.md) and [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md) define them. Each KPI is computed on the cases that carry its fact.\n- The service returns the `QualityReport`, overall and per kind of work. It sets enough false and the message 'Not enough runs' below `QualityConfig.min_runs` (acceptance criterion 6), and answers within 5 seconds on 10,000 records ([performance](docs/specs/05-non-functional/performance.md)).\n\nIf T1.12's record lacks a fact a KPI needs, report blocked and never add a field to T1.12's files (TKT-8, TKT-19). Follow `AGENT.md` for logging, docstrings and the layers.\n\nSpecifications: [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [reports](docs/specs/02-functional/f25-devops-agents/reports.md). Read every run through AgentRunRepository.list_all() (added by K14), never the protected _all().",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/quality -n 2` passes, and ruff check and mypy pass on backend/devops/src.",
    "wave": 4
  },
  {
    "id": "K16",
    "title": "Service: budgets warn, then stop, with turn limits",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K10",
      "K12",
      "K13",
      "K14"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/budgets/",
      "backend/devops/src/erp_devops/service/assemblies/budget_services.py",
      "backend/devops/tests/service/assemblies/test_budget_services.py",
      "backend/devops/src/erp_devops/service/budget/__init__.py",
      "backend/devops/src/erp_devops/service/run_admission/run_admission.py",
      "backend/devops/src/erp_devops/service/budget/budget.py",
      "backend/devops/src/erp_devops/service/budget/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/budget/exceptions/budget_errors.py"
    ],
    "brief": "Implement `BudgetService` (budget_service.py) and `AdmissionService` (admission_service.py) under `backend/devops/src/erp_devops/service/budgets/`, with `exceptions/`, as K05's tests in `backend/devops/tests/service/budgets/` describe.\n- `BudgetService` sets a request's budget (a new audited version) and gives its `BudgetStatus` from `CostService`'s total.\n- `BudgetService.evaluate(request_id)` raises one warning notice for the maintainers per threshold reached (default 80 %, [BR-F22-05](docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-05-warn-at-thresholds.md)), and one reached notice at 100 % ([notifications](docs/specs/02-functional/f25-devops-agents/notifications.md): 'Agent budget reached | maintainers | at once'). Log each notice at WARNING.\n- `AdmissionService.admit(request_id, kind)` stops the next run of a request at or over its budget and allows it again once the budget is raised ([D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [BR-F25-30](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)). It never touches a run in progress, and it carries the kind's turn limit from `BudgetsConfig`.\n\nThe acceptance criteria are 2 and 3. Follow `AGENT.md`: the logger as the last constructor argument, every method logging at its levels, and `match`/`case` on the enums.\n\nSpecifications: [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md). Also write service/budgets/budget_services.py: class BudgetServices(store: StoreConfig, budgets: BudgetsConfig, quality: QualityConfig, logger: Optional[Logger] = None), the assembler the api layer uses (as CopyServices does for the copies), which builds one AgentRunRepository(Path(store.runs_path)), RequestBudgetRepository(folder / \"budgets.jsonl\") and BudgetNoticeRepository(folder / \"budget_notices.jsonl\") with folder = Path(store.runs_path).parent, and exposes cost_service, budget_service, admission_service and quality_service; with its test in tests/service/budgets/test_budget_services.py.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/budgets -n 2` passes, and ruff check and mypy pass on backend/devops/src.",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "API: costs, budgets, admission and quality routers, and their wiring",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K14",
      "K15",
      "K16"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/",
      "backend/devops/conf/catalogs/error_codes.yaml",
      "backend/devops/tests/api/test_app_factory.py",
      "backend/devops/tests/api/openapi_before.json",
      "backend/devops/src/erp_devops/api/__init__.py",
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/src/erp_devops/api/app_lifespan.py",
      "backend/devops/src/erp_devops/api/dependencies.py",
      "backend/devops/src/erp_devops/api/exception_handlers/__init__.py",
      "backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py",
      "backend/devops/src/erp_devops/api/exception_handlers/problem_handler.py",
      "backend/devops/src/erp_devops/api/exception_handlers/read_problem_handler.py",
      "backend/devops/src/erp_devops/api/copy_mcp_servers/__init__.py",
      "backend/devops/src/erp_devops/api/copy_mcp_servers/copy_mcp_server.py",
      "backend/devops/src/erp_devops/api/v1/__init__.py",
      "backend/devops/src/erp_devops/api/v1/audit/__init__.py",
      "backend/devops/src/erp_devops/api/v1/audit/audit_router.py",
      "backend/devops/src/erp_devops/api/v1/copies/__init__.py",
      "backend/devops/src/erp_devops/api/v1/copies/copy_router.py",
      "backend/devops/src/erp_devops/api/v1/health.py",
      "backend/devops/src/erp_devops/api/v1/intake/__init__.py",
      "backend/devops/src/erp_devops/api/v1/requests/requests.py",
      "backend/devops/src/erp_devops/api/v1/user_features/user_features.py",
      "backend/devops/src/erp_devops/api/v1/user_tickets/user_tickets.py",
      "backend/devops/src/erp_devops/api/v1/rights/__init__.py",
      "backend/devops/src/erp_devops/api/v1/devops_agent_rights/devops_agent_rights_router.py",
      "backend/devops/src/erp_devops/api/v1/runs/__init__.py",
      "backend/devops/src/erp_devops/api/v1/devops_agent_runs/devops_agent_run_router.py",
      "backend/devops/src/erp_devops/api/v1/runs/run_problem_builder.py"
    ],
    "brief": "Implement the `/v1` routers K08's tests in `backend/devops/tests/api/v1/{costs,budgets,quality}/` describe:\n- `CostsRouter` (`api/v1/costs/costs_router.py`);\n- `BudgetsRouter` (`api/v1/budgets/budgets_router.py`), with the run-admission and the budget-notices routes;\n- `QualityRouter` (`api/v1/quality/quality_router.py`).\n\nEach router is a class holding an `APIRouter`, like T1.06's routers. Register them in `AppFactory.build()` of T1.06's application factory (`backend/devops/src/erp_devops/api/app_factory.py`), with the caller's rights of T1.12: costs for the maintainer and the hosting engineer, read-only for owners ([S-F25-18](docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md)); quality for the maintainer ([S-F25-19](docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md)); setting a budget for the maintainer and the hosting engineer.\n\nAfter T1.12's run-record route stores a record, call `BudgetService.evaluate` for its request, so that the maintainers are told at once (acceptance criterion 2). Add any new problem codes to `conf/catalogs/error_codes.yaml`. Regenerate `backend/devops/tests/api/openapi_before.json`, the snapshot that `backend/devops/tests/api/test_openapi.py` compares to the OpenAPI document, from `AppFactory(DevopsConfig()).build().openapi()`, with sorted keys and a two-space indent. Keep `backend/devops/tests/api/test_app_factory.py` passing, and write the wiring tests there: it counts the endpoints and wants every route under `/v1/` and tagged, so update its count. Routers call `service` only and hold no business rule; `api` never imports `storage` (`AGENT.md`).\n\nSpecifications: [UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md), [performance](docs/specs/05-non-functional/performance.md), [repository layout](docs/technical/architecture/repository-layout.md).",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes in full, with `uv run ruff check backend/devops` and `uv run mypy backend/devops/src`.",
    "wave": 5
  },
  {
    "id": "K18",
    "title": "READMEs of the devops service and the folders above it",
    "agent": "doc-writer",
    "depends_on": [
      "K17"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/",
      "backend/README.md",
      "backend/.graphify/",
      "backend/devops/.graphify/GRAPH_REPORT.md",
      "backend/devops/.graphify/graph.svg",
      "backend/.graphify/GRAPH_REPORT.md",
      "backend/.graphify/graph.svg"
    ],
    "brief": "Update, with the `readme` skill (`.claude/skills/readme/`) and TKT-29, the README of `backend/devops/` and that of `backend/`.\n\nThe devops README gets:\n- the costs per run, per request and per kind;\n- the request's budget, warned at the set thresholds then stopping the next run ([D398](docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md)), with the maintainers told ([notifications](docs/specs/02-functional/f25-devops-agents/notifications.md));\n- the turn limits;\n- the quality KPIs and the evaluation set ([reports](docs/specs/02-functional/f25-devops-agents/reports.md), [UC-F25-19](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [BR-F25-16](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md));\n- the `/v1` routes;\n- the `budgets` and `quality` configuration sections.\n\nIt covers business logic with the IDs ([UC-F25-18](docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [BR-F25-11](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [E-F25-10](docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md), [FL-F25-04](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md)), how it works step by step with links to the files and a Mermaid diagram, and the tree. Say that the screens come with T1.33 and the platform's cost management with P3. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. Invent nothing (TKT-8).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend` print nothing.",
    "wave": 6
  },
  {
    "id": "K19",
    "title": "Optional KPI facts on AgentRun (E-F25-10) so the quality KPIs of UC-F25-19 can be computed (plan change asked by the person)",
    "agent": "implementer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/devops_agent_runs/devops_agent_run.py",
      "backend/devops/src/erp_devops/models/devops_agent_runs/enums.py",
      "backend/devops/src/erp_devops/models/devops_agent_runs/exceptions/devops_agent_run_exceptions.py",
      "backend/devops/src/erp_devops/models/evaluation_cases/exceptions/__init__.py"
    ],
    "brief": "Ticket T1.25 (docs/tickets/T1.25/TICKET.md), plan change approved by the person on 2026-12-02: the quality KPIs of UC-F25-19 need facts per run that T1.12's AgentRun (E-F25-10 Agent run, BR-F25-11) does not hold. Add them to AgentRun as OPTIONAL fields, each with its Field(description=...) and its own validator and exception (AGENT.md, Pydantic models), every default None (or 0 / [] where a count or list), so every record already stored still loads unchanged: requested_at (the request's creation time), user_ticket_at (the USER ticket's time), released_at (the release time), approved_first_time (bool), first_candidate_passed (bool), candidates_rejected (int >= 0, candidate commits rejected before the draft pull request), spec_checks_run and spec_checks_passed (int >= 0, BR-F25-16; passed <= run), revision (bool, a revision run) and work_kind (a new StrEnum WorkKind in models/runs/enums.py with the kinds of work the F25 specifications name, sorted). Datetimes are timezone-aware; a model validator refuses user_ticket_at or released_at before requested_at and spec_checks_passed above spec_checks_run. Keep every existing field and validator; make K06's tests in tests/models/runs pass (do not edit them; a wrong test goes back to K06). Do not touch the repository or any other model. Re-export the ten new exceptions from exceptions/__init__.py, in its sorted __all__.",
    "done_when": "uv run --package devops pytest backend/devops/tests/models/runs -n 2 passes; an AgentRun stored before this change (no new keys) still loads; ruff and mypy pass on the changed files.",
    "wave": 2
  }
]
```

</details>
