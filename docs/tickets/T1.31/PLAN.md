# T1.31: Report credits, plan

**Plan:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-18](../../specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md)
- [S-F25-27](../../specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md)
- [S-F25-L18](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md)
- [UC-F25-27](../../specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md)
- [📏 BR-F25-20: Credits go to confirmed, non-duplicate reports only](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md)
- [📏 BR-F25-03: Duplicates are merged](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md)
- [📏 BR-F25-14: Triage with severity, priority and target times](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md)
- [📏 BR-F25-15: Vulnerabilities are handled under the CRA](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md)
- [🔀 FL-F25-07: Roadmap, beta, credits and changelog](../../specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)
- [📜 D544: Benchmark gaps of F25 DevOps agents](../../specs/06-decisions/f25-devops-agents/d544-benchmark-gaps-f25-devops-agents.md)
- [📜 D438: Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#measures)
<!-- /ticket:specs -->

## Summary

T1.31 (Report credits) is planned as 18 tasks in 7 waves, in backend/devops and frontend/devops on the D576 layout that T1.25 left. Wave 1 has 7 test-writer tasks: the credit models (K01), the credits configuration (K02), the JSON-lines repository (K03), the credit service and its rules BR-F25-20, BR-F25-03 and BR-F25-15 (K04), the HTTP API with its rights, wiring and app.yaml (K05), the Playwright tests of S-F25-27 and S-F25-L18 (K06, TKT-21), and the Vitest tests of the client and store (K07). The back end is then built one layer per wave: models and config (K08, K09), then storage (K11), then the service and its assembly (K14), then the router and the administrator role (K16), then the wiring with the problem codes, conf/app.yaml and the OpenAPI snapshot (K17). The front end runs alongside: the client and Pinia store (K10), the two views with their own locale files (K12, K13), then the routes, added through createDevopsRouter.ts (K15). Last, a doc-writer updates the backend/devops README and its graph (K18). T1.32 holds routes.ts, items.ts, AppShell.vue, the frontend/devops README and its .graphify folder, so the plan does not touch them: the routes go in through the free createDevopsRouter.ts, and the menu entry and the front-end README are left as follow-ups. T1.28's interface is not known yet, so the vulnerability case reaches the credits only through record_disclosure(advisory, disclosed_on), a call that T1.28 or a maintainer makes.

## Assumptions

- Kept the existing TICKET.md and PROGRESS.md of docs/tickets/T1.31/ unchanged: both are complete (all template sections filled, Status Planned, Events table, tests-evidences/ present). I could not run check_ticket.py in this session, so it was not run by me.
- Criterion 6 is the use case's own third criterion, and criterion 2 restates it from the business rule: both are kept.
- The roadmap row gives no budget: the performance page and the use case's non-functional note are taken as the measures, as the most conservative reading.
- Criterion 7 adds the screen page's state list and the Playwright task that TKT-21 asks of a ticket that changes frontend/devops; Grant for the maintainer only follows the screen's Actions table.
- The schedule of amounts by severity is configuration published by the maintainers; the specifications give no values, so the ticket fixes none.
- T1.32, which is open, holds `frontend/devops/src/router/routes.ts`, `src/navigation/items.ts`, `src/shell/AppShell.vue`, `frontend/devops/README.md` and its `.graphify/` folder (planner facts). The plan touches none of them. The routes of the two screens go in through the free `src/router/createDevopsRouter.ts` (`[...routes, ...creditRoutes]`). The menu entry 'DevOps agents › Report credits' and the update of the `frontend/devops` README are follow-ups, to make once T1.32 releases those files.
- T1.28 (vulnerability case) is a prerequisite that is not committed yet, so its interface is unknown. The credit stores the advisory id, and `ReportCreditService.record_disclosure(advisory, disclosed_on)` records a disclosure. It is exposed as `POST /v1/report-credit-advisories/{advisory}/disclosure` for maintainers, and T1.28 can call it. Until then, a credit with an advisory and no recorded disclosure stays Pending and cannot be granted (BR-F25-15, criteria 2 and 6).
- The triage service supports no read (`get` and `list` are unsupported, see `service/triage/triage_service.py`). So the maintainer's confirmation states the triage's severity, and the credit stores it.
- The credit uses the triage's severity values (critical, high, normal, low) of `erp_devops.models.triage.enums.Severity` (BR-F25-14). E-F25-18's 'medium' is read as the triage's 'normal', shown as 'Medium' on the screens as the S-F25-27 wireframe shows it.
- The schedule of amounts is configuration (`credits.schedule` in `conf/app.yaml`), written out empty, as the TICKET.md assumption fixes no amount. Until the maintainers publish it, confirming or granting a credit of a severity without an amount is refused with `SECreditScheduleMissingError` (precondition of UC-F25-27). The amount is taken from the schedule at creation and again at the grant (criterion 3). It is not editable on the screen, although S-F25-27 lists the amount as editable by the maintainer.
- Following UC-F25-27 error 2e and ticket criterion 4, a duplicate, a report that cannot be reproduced and a second report of a fault create no credit. The decision answers why, and gives the earlier report for the reporter to see. A Pending credit becomes Refused (with amount 0, as the S-F25-27 wireframe shows) only when a maintainer refuses it, or when an earlier-timestamped report of the same fault is confirmed afterwards (BR-F25-20 example).
- 'A company claims the same fault twice' (UC-F25-27 3e, criterion 5) means a confirmation for a fault that already has a credit of that company, in any state. It is refused with 409.
- A fault is identified by the issue number the maintainer gives in the confirmation (`fault`), which is the report's own number for a first report.
- The grant is the maintainer's act once the fix is merged. The service cannot see a merge (no interface for it), so it does not check it. Applying a credit to a bill (`apply`) and withdrawing one (`withdraw`) are built in the service for the lifecycle of E-F25-18, but not exposed in the API: the hosted bill is out of scope (TICKET.md), and no screen action exists for them.
- There is no caller identity beyond the `X-SimpleERP-Role` header of `RoleGuard`. The plan adds the role `administrator` and a header `X-SimpleERP-Company` that limits an administrator to their company. Events record the actor as the role ('maintainer', or 'billing' for apply), as the budgets do.
- Accounting has no role in the devops service, so 'Open bill' is not built: there is no bill screen until hosted billing exists. 'Open report' leads to the user ticket screen.
- Notifications to the administrator (granted, applied, refused) and the credit note to accounting are not sent: there is no notification channel in the service yet, and hosted billing is out of scope. The administrator reads the state, the reason and the earlier report on S-F25-27. The audit is the credit's event history, appended with each version (E-F25-18 Audit).
- S-F25-L18 actions not built: the bulk bar (Change state, Tag, Delete), New report credit (a credit is created by the maintainer's confirmation), Export, Ask about this list, the plain-words filter and chart pinning. They depend on capabilities not built yet (F3 assistant, T3 audit of exports), and Delete is barred by the 10-year retention. Sorting, facets, the KPI strip, the saved views, the chips, paging and Open › are built.
- Total on S-F25-27 is the sum of the Granted and Applied amounts of the visible rows. 'New this month' (S-F25-L18) counts the credits whose bill is the current month. 'Applied this year' counts Applied credits whose bill is in the current year.
- Both routes live under `/report-credits` (the list) and `/report-credits/review` (S-F25-27, with `?credit=<id>` from Open ›). The specifications give no URLs.
- The Playwright tests stand in the devops API with `page.route`, as the existing devops e2e tests do (`e2e/fixtures/triageListApi.ts`), and run in the `compose.e2e.yaml` setup of CI.
- Both performance figures are tested: the first page within 1 second for 10,000 credits in storage and service (performance page), and the 2 seconds of UC-F25-27 for the screen.
- `backend/devops/tests/conf` already holds 5 of 5 files, so the configuration test goes in `tests/conf/credits/`. `models/credits/` reaches 5 files, so the query and the summary go in `models/credits/reads/`.
- The workflow passed no user request to this planner, so none was acted on (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07) | 7 of 7 |
| 2 | [K08](#k08), [K09](#k09), [K10](#k10) | 3 of 3 |
| 3 | [K11](#k11), [K12](#k12), [K13](#k13) | 3 of 3 |
| 4 | [K14](#k14), [K15](#k15) | 2 of 2 |
| 5 | [K16](#k16) | 1 of 1 |
| 6 | [K17](#k17) | 1 of 1 |
| 7 | [K18](#k18) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the report credit models and enums | 🧪 test-writer | none | [K08](#k08) |
| 1 | [K02](#k02) Tests of the credits configuration section | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K03](#k03) Tests of the report credit repository | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K04](#k04) Tests of the report credit service: decide, grant, refuse, apply, withdraw, disclosure, list | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K05](#k05) Tests of the report credits HTTP API, its rights, its wiring and app.yaml | 🧪 test-writer | none | [K16](#k16), [K17](#k17) |
| 1 | [K06](#k06) Playwright tests of S-F25-27 Report credits and S-F25-L18 Report credits list | 🧪 test-writer | none | [K12](#k12), [K13](#k13), [K15](#k15) |
| 1 | [K07](#k07) Vitest tests of the report credits client and store | 🧪 test-writer | none | [K10](#k10) |
| 2 | [K08](#k08) Report credit models, enums and exceptions | 🐍 implementer | [K01](#k01) | [K11](#k11), [K14](#k14) |
| 2 | [K09](#k09) Credits configuration section and the DevopsConfig field | 🐍 implementer | [K02](#k02) | [K14](#k14), [K17](#k17) |
| 2 | [K10](#k10) Front end: report credits API client and Pinia store | 🖥️ frontend-implementer | [K07](#k07) | [K12](#k12), [K13](#k13) |
| 3 | [K11](#k11) Report credit repository on JSON lines | 🐍 implementer | [K03](#k03), [K08](#k08) | [K14](#k14) |
| 3 | [K12](#k12) Front end: S-F25-27 Report credits screen | 🖥️ frontend-implementer | [K06](#k06), [K10](#k10) | [K15](#k15) |
| 3 | [K13](#k13) Front end: S-F25-L18 Report credits list | 🖥️ frontend-implementer | [K06](#k06), [K10](#k10) | [K15](#k15) |
| 4 | [K14](#k14) Report credit service, its errors and its assembly | 🐍 implementer | [K04](#k04), [K08](#k08), [K09](#k09), [K11](#k11) | [K16](#k16) |
| 4 | [K15](#k15) Front end: report credits routes | 🖥️ frontend-implementer | [K06](#k06), [K12](#k12), [K13](#k13) | none |
| 5 | [K16](#k16) Report credits router and the administrator role | 🐍 implementer | [K05](#k05), [K14](#k14) | [K17](#k17) |
| 6 | [K17](#k17) Wiring: app factory, problem codes, conf/app.yaml and the OpenAPI snapshot | 🐍 implementer | [K05](#k05), [K09](#k09), [K16](#k16) | [K18](#k18) |
| 7 | [K18](#k18) README of the devops service | 📝 doc-writer | [K17](#k17) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the report credit models and enums"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the credits configuration section"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the report credit repository"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the report credit service: decide, grant, refuse, apply, withdraw, disclosure, list"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of the report credits HTTP API, its rights, its wiring and app.yaml"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Playwright tests of S-F25-27 Report credits and S-F25-L18 Report credits list"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Vitest tests of the report credits client and store"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K08["K08 · 🐍 implementer<br/>Report credit models, enums and exceptions"]:::implementer
    K09["K09 · 🐍 implementer<br/>Credits configuration section and the DevopsConfig field"]:::implementer
    K10["K10 · 🖥️ frontend-implementer<br/>Front end: report credits API client and Pinia store"]:::frontend_implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K11["K11 · 🐍 implementer<br/>Report credit repository on JSON lines"]:::implementer
    K12["K12 · 🖥️ frontend-implementer<br/>Front end: S-F25-27 Report credits screen"]:::frontend_implementer
    K13["K13 · 🖥️ frontend-implementer<br/>Front end: S-F25-L18 Report credits list"]:::frontend_implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K14["K14 · 🐍 implementer<br/>Report credit service, its errors and its assembly"]:::implementer
    K15["K15 · 🖥️ frontend-implementer<br/>Front end: report credits routes"]:::frontend_implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K16["K16 · 🐍 implementer<br/>Report credits router and the administrator role"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K17["K17 · 🐍 implementer<br/>Wiring: app factory, problem codes, conf/app.yaml and the OpenAPI snapshot"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K18["K18 · 📝 doc-writer<br/>README of the devops service"]:::doc_writer
  end
  K01 --> K08
  K02 --> K09
  K07 --> K10
  K03 --> K11
  K08 --> K11
  K06 --> K12
  K10 --> K12
  K06 --> K13
  K10 --> K13
  K04 --> K14
  K08 --> K14
  K09 --> K14
  K11 --> K14
  K06 --> K15
  K12 --> K15
  K13 --> K15
  K05 --> K16
  K14 --> K16
  K05 --> K17
  K09 --> K17
  K16 --> K17
  K17 --> K18
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the report credit models and enums

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/credits/test_enums.py`
- `backend/devops/tests/models/credits/test_report_credit.py`
- `backend/devops/tests/models/credits/test_report_credit_event.py`
- `backend/devops/tests/models/credits/test_report_confirmation.py`
- `backend/devops/tests/models/credits/test_credit_decision.py`
- `backend/devops/tests/models/credits/reads/test_report_credit_query.py`
- `backend/devops/tests/models/credits/reads/test_report_credit_summary.py`

**Done when:** `uv run ruff check backend/devops/tests/models/credits` and `uv run ruff format --check backend/devops/tests/models/credits` pass, and `uv run --package devops pytest backend/devops/tests/models/credits -n 2` fails only with ModuleNotFoundError or ImportError of `erp_devops.models.credits`.

**Brief:**

Write the tests first, before any code exists, for the Pydantic models of the report credit in the closed devops service (package `erp_devops`, uv package `devops`). The models follow the style of `backend/devops/src/erp_devops/models/budgets/` and `models/vulnerabilities/vulnerability_case.py`; read those first. Each field has a `validate_<field>` before-validator that raises its own `SE<Model>Invalid<Field>`, and every model uses `extra="forbid"`. The interface below is fixed: test exactly these names.

Specifications: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) gives the fields, the lifecycle Pending, Granted, Refused, Applied and Withdrawn, and the bill as a month. [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) and [BR-F25-03](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md) give the outcomes confirmed, duplicate and not reproduced. Under [BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), a credit with an advisory is never Granted before its disclosure. Under [BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), the severity is the triage's `Severity`. [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) gives the views, sort columns, KPI strip and the 50-row page. [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md) also apply.

Each model gets the six tests of AGENT.md 'Tests': `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values` (parametrised, with the specific exception, booleans refused where a number is expected, blank strings refused), `test_rejects_unknown_keys` and `test_round_trip`. Add one test per cross-field rule, and a `TestEnums` in `test_enums.py` that checks every member and value. Use one `Test<Subject>` class per file, no `__init__.py`, no mocks, and no `|` in types. Tests that need an aware datetime use `datetime(2026, 12, 1, tzinfo=UTC)`.

Interface (the tests and the code meet on it): Package erp_devops.models.credits (backend/devops/src/erp_devops/models/credits/). Severity is erp_devops.models.triage.enums.Severity (CRITICAL="critical", HIGH="high", NORMAL="normal", LOW="low"), reused, never redefined.

enums.py (StrEnum, @unique, classes sorted by name):
- CreditOutcome: CONFIRMED="confirmed", DUPLICATE="duplicate", NOT_REPRODUCED="not_reproduced"
- ReportCreditEventKind: ADVISORY_DISCLOSED="advisory_disclosed", APPLIED="applied", CREATED="created", GRANTED="granted", REFUSED="refused", WITHDRAWN="withdrawn"
- ReportCreditSortField: AMOUNT="amount", BILL="bill", COMPANY="company", REPORT="report", SEVERITY="severity", STATE="state"
- ReportCreditState: APPLIED="applied", GRANTED="granted", PENDING="pending", REFUSED="refused", WITHDRAWN="withdrawn"
- ReportCreditView: ALL="all", NEEDS_ATTENTION="needs_attention", RECENTLY_CHANGED="recently_changed"

report_credit_event.py: class ReportCreditEvent(BaseModel), model_config = ConfigDict(extra="forbid", frozen=True). Fields:
- kind: ReportCreditEventKind
- actor: str (stripped, not empty)
- at: datetime (timezone-aware, a naive one is refused)
- amount: Optional[Decimal] = None (>= 0)
- severity: Optional[Severity] = None
- bill: Optional[str] = None (YYYY-MM)
- reason: Optional[str] = None (stripped, not empty when given)

report_credit.py: class ReportCredit(BaseModel), model_config = ConfigDict(extra="forbid"). ClassVars: BILL_PATTERN = r"^\d{4}-(0[1-9]|1[0-2])$", CURRENCY_PATTERN = r"^[A-Z]{3}$", REPORT_MIN = 1, AMOUNT_PLACES = Decimal("0.01"). Fields:
- credit_id: str (stripped, not empty)
- report: int (>= REPORT_MIN, bool refused)
- fault: int (>= REPORT_MIN; the issue of the fault, equal to report for a first report)
- company: str (stripped, not empty)
- severity: Severity
- amount: Decimal (>= 0, quantised to AMOUNT_PLACES, bool refused)
- currency: str = "EUR" (CURRENCY_PATTERN)
- reason: str (stripped, not empty)
- bill: Optional[str] = None (BILL_PATTERN)
- state: ReportCreditState = ReportCreditState.PENDING
- owner: str (stripped, not empty; personal data)
- advisory: Optional[str] = None (stripped, not empty when given)
- advisory_disclosed: Optional[date] = None (date or YYYY-MM-DD)
- reported_at: datetime (aware)
- updated_at: datetime (aware)
- events: List[ReportCreditEvent] = []
model_validator(mode="after") rules:
- state APPLIED without bill: SEReportCreditAppliedWithoutBill
- advisory_disclosed set without advisory: SEReportCreditDisclosedWithoutAdvisory
- state GRANTED or APPLIED with an advisory and no advisory_disclosed: SEReportCreditGrantedBeforeDisclosure

report_confirmation.py: class ReportConfirmation(BaseModel), extra="forbid". Fields:
- report: int (>= 1)
- fault: int (>= 1)
- company: str
- owner: str
- severity: Severity
- reported_at: datetime (aware)
- outcome: CreditOutcome = CONFIRMED
- duplicate_of: Optional[int] = None (>= 1)
- missing: Optional[str] = None (what is missing to reproduce)
- advisory: Optional[str] = None
After rules:
- DUPLICATE without duplicate_of: SEReportConfirmationDuplicateWithoutEarlier
- duplicate_of == report: SEReportConfirmationDuplicateOfItself
- NOT_REPRODUCED without missing: SEReportConfirmationNotReproducedWithoutMissing

credit_decision.py: class CreditDecision(BaseModel), extra="forbid", frozen=True. Fields:
- outcome: CreditOutcome
- earned: bool
- credit: Optional[ReportCredit] = None
- reason: str (not empty)
- earlier_report: Optional[int] = None (>= 1)
After rule: earned without a credit, or a credit while not earned: SECreditDecisionEarnedMismatch.

Package erp_devops.models.credits.reads:
- report_credit_query.py: class ReportCreditQuery(BaseModel), extra="forbid". ClassVars: LIMIT_MIN = 1, LIMIT_MAX = 200, LIMIT_DEFAULT = 50. Fields:
  - company: Optional[str] = None
  - severity: Optional[Severity] = None
  - state: Optional[ReportCreditState] = None
  - view: ReportCreditView = ALL
  - sort: ReportCreditSortField = REPORT
  - descending: bool = False
  - cursor: Optional[str] = None (digits only: the offset of the page)
  - limit: int = 50 (in [LIMIT_MIN, LIMIT_MAX], bool refused)
- report_credit_summary.py: class ReportCreditSummary(BaseModel), extra="forbid", frozen=True. Fields:
  - count, pending, granted, applied_this_year, new_this_month: int = 0 (>= 0, bool refused)
  - total_amount: Decimal = Decimal("0.00") (>= 0)
  - currency: str = "EUR"

Exceptions. Each base subclasses Exception and opens its grouped file. Each field has its own SE&lt;Model>Invalid&lt;Field>, with the field in CamelCase: SEReportCreditInvalidCreditId, SEReportCreditInvalidAdvisoryDisclosed, SEReportCreditEventInvalidAt, SEReportConfirmationInvalidDuplicateOf, SECreditDecisionInvalidEarlierReport, SEReportCreditQueryInvalidLimit, SEReportCreditSummaryInvalidTotalAmount and so on.
- erp_devops.models.credits.exceptions:
  - report_credit_exceptions.py: SEInvalidReportCreditException, then SEReportCreditAppliedWithoutBill, SEReportCreditDisclosedWithoutAdvisory, SEReportCreditGrantedBeforeDisclosure and the field exceptions
  - report_credit_event_exceptions.py: SEInvalidReportCreditEventException and its field exceptions
  - report_confirmation_exceptions.py: SEInvalidReportConfirmationException, SEReportConfirmationDuplicateOfItself, SEReportConfirmationDuplicateWithoutEarlier, SEReportConfirmationNotReproducedWithoutMissing and the field exceptions
  - credit_decision_exceptions.py: SEInvalidCreditDecisionException, SECreditDecisionEarnedMismatch and the field exceptions
- erp_devops.models.credits.reads.exceptions:
  - report_credit_query_exceptions.py: SEInvalidReportCreditQueryException and its field exceptions
  - report_credit_summary_exceptions.py: SEInvalidReportCreditSummaryException and its field exceptions
Each exceptions/__init__.py re-exports through a sorted __all__. Tests import from the package, for example `from erp_devops.models.credits.exceptions import SEReportCreditInvalidAmount`.

### <a id="k02"></a>K02: Tests of the credits configuration section

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/config/credits/test_credits_config.py`
- `backend/devops/tests/models/config/test_devops_config_credits.py`
- `backend/devops/tests/models/devops_configs/test_devops_config.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the three files, and `uv run --package devops pytest backend/devops/tests/models/config/credits backend/devops/tests/models/config/test_devops_config_credits.py backend/devops/tests/models/devops_configs/test_devops_config.py -n 2` fails only because `erp_devops.models.config.credits` or the `credits` field does not exist yet.

**Brief:**

Write the tests first for the configuration section of the report credits in the devops service. The section holds the published schedule of amounts by severity, which the maintainers configure: see the Configurable section of [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md). It also holds the currency and the file of the credits. The TICKET.md assumption says the ticket fixes no amount, so the default schedule is empty. Read `backend/devops/src/erp_devops/models/budgets_configs/budgets_config.py` and its tests in `backend/devops/tests/models/config/budgets/` first, and follow them.

- `test_credits_config.py`: one `TestCreditsConfig` class with the six tests of AGENT.md 'Tests'. Bad values include a negative amount, a boolean amount, an amount with three decimals, an unknown severity key, a currency `eur` and a blank path. Also test that `validate_default=True` holds.
- `test_devops_config_credits.py`: one `TestDevopsConfigCredits` class. `DevopsConfig().credits == CreditsConfig()`. A `credits` mapping round-trips. `None` becomes the default. A non-mapping value raises `SEDevopsConfigInvalidCredits`.
- `test_devops_config.py`: this test already exists. Only add `"credits"` to the expected set of sections in `test_the_sections_are_the_intake_and_the_github_app`, and change nothing else.

Other specifications: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) (amount with currency, from the published schedule), [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) (the precondition: the schedule is published), [BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md) (the severities) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). Write no `|` in types and use no mocks.

Interface (the tests and the code meet on it): erp_devops.models.config.credits.credits_config.CreditsConfig(BaseModel), model_config = ConfigDict(extra="forbid", validate_default=True). ClassVars: CURRENCY_PATTERN = r"^[A-Z]{3}$", AMOUNT_PLACES = Decimal("0.01"). Fields:
- path: str = "data/report_credits.jsonl" (stripped, not empty): the append-only file of the credits
- currency: str = "EUR" (CURRENCY_PATTERN)
- schedule: Dict[Severity, Decimal] = {} (keys are erp_devops.models.triage.enums.Severity values; amounts >= 0 with at most two decimals; booleans refused; None becomes {})

Exceptions in erp_devops.models.config.credits.exceptions (credits_config_exceptions.py, re-exported by a sorted __all__): SEInvalidCreditsConfigException(Exception), SECreditsConfigInvalidCurrency, SECreditsConfigInvalidPath, SECreditsConfigInvalidSchedule.

erp_devops.models.config.devops_config.DevopsConfig gains the field `credits: CreditsConfig = Field(default_factory=CreditsConfig, description="The settings of the report credits.")`. Its validator validate_credits (mode="before") turns None into the default and raises SEDevopsConfigInvalidCredits when the value is neither a mapping nor a CreditsConfig. SEDevopsConfigInvalidCredits(SEInvalidDevopsConfigException) is new in erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.

### <a id="k03"></a>K03: Tests of the report credit repository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/credits/test_report_credit_repository.py`
- `backend/devops/tests/storage/credits/test_report_credit_repository_performance.py`
- `backend/devops/tests/storage/credits/helpers.py`
- `backend/devops/tests/storage/credits/conftest.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed files, and `uv run --package devops pytest backend/devops/tests/storage/credits -n 2` fails only with ModuleNotFoundError or ImportError of `erp_devops.storage.credits` or `erp_devops.models.credits`.

**Brief:**

Write the tests first for the storage of the report credits. The repository is a `JsonLinesRepository` (see `backend/devops/src/erp_devops/storage/json_lines/json_lines.py` and `storage/budgets/budget_notice_repository.py`, which is the closest model; read them first). It keeps each version of a credit as one JSON line, and the latest line of a `credit_id` wins.

Tests, on a real file under pytest's `tmp_path`, with no mocks:
- create then read.
- Creating an existing id raises `SECreditRecordExistsError`.
- update appends a version, and read gives the latest.
- Updating an unknown id raises `SECreditRecordNotFoundError`, and an id mismatch raises `SECreditRecordMismatchError`.
- delete raises `SEOperationNotSupportedError`: credits are kept 10 years, as Retention in [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) says.
- list filters by company, severity and state, and None matches all. list returns only the latest version of each credit.
- for_fault and for_advisory return the latest versions only.
- A line that does not validate raises `SECreditRecordUnreadableError`.
- A missing file reads as empty.

`test_report_credit_repository_performance.py`: with 10,000 credits written straight to the file by a helper, `list(ReportCreditQuery())` returns within 1 second. This follows [performance](docs/specs/05-non-functional/performance.md): lists are paged on the server and their first page shows within 1 s. It also follows the non-functional note of [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md): 2 s for 10,000 records.

Put a builder `a_credit(credit_id: str = "c-1", **changes) -> ReportCredit` in `helpers.py`, and the `repository` fixture in `conftest.py`; import them by their full path. The indexes of E-F25-18 are company, severity, state and bill. Other specifications: [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). Use one `Test<Subject>` class per file and no `|` in types.

Interface (the tests and the code meet on it): Models from erp_devops.models.credits: ReportCredit, ReportCreditState, Severity (erp_devops.models.triage.enums), and ReportCreditQuery (erp_devops.models.credits.reads.report_credit_query), as pinned by K01.

erp_devops.storage.credits.report_credit_repository.ReportCreditRepository(JsonLinesRepository[ReportCredit, str, ReportCredit, ReportCredit, ReportCreditQuery]). The constructor is inherited: __init__(self, path: Path, logger: Optional[Logger] = None). Methods, all async:
- create(payload: ReportCredit) -> ReportCredit: appends the credit. Raises SECreditRecordExistsError when its credit_id is stored already.
- read(key: str) -> Optional[ReportCredit]: the latest stored version, or None.
- update(key: str, change: ReportCredit) -> ReportCredit: appends change as the new version. Raises SECreditRecordNotFoundError when key is unknown, and SECreditRecordMismatchError when change.credit_id != key.
- delete(key: str) -> None: always raises SEOperationNotSupportedError (erp_devops.models.exceptions).
- list(query: ReportCreditQuery) -> List[ReportCredit]: the latest version of every credit matching query.company, query.severity and query.state (None matches all), in first-stored order. It ignores view, sort, cursor and limit, because the service sorts and pages.
- for_fault(fault: int) -> List[ReportCredit]: the latest versions of the credits of that fault.
- for_advisory(advisory: str) -> List[ReportCredit]: the latest versions of the credits of that advisory.

Errors in erp_devops.storage.credits.exceptions (credit_storage_errors.py, re-exported by a sorted __all__): SECreditStorageError(Exception), SECreditRecordExistsError, SECreditRecordMismatchError, SECreditRecordNotFoundError, SECreditRecordUnreadableError (a stored line that does not validate). File failures stay SEJsonLinesFileUnreadableError and SEJsonLinesFileUnwritableError of erp_devops.storage.exceptions.

### <a id="k04"></a>K04: Tests of the report credit service: decide, grant, refuse, apply, withdraw, disclosure, list

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/credits/report_credit_service/test_decide.py`
- `backend/devops/tests/service/credits/report_credit_service/test_grant_and_refuse.py`
- `backend/devops/tests/service/credits/report_credit_service/test_apply_withdraw_and_disclosure.py`
- `backend/devops/tests/service/credits/report_credit_service/test_list_and_summary.py`
- `backend/devops/tests/service/credits/report_credit_service/helpers.py`
- `backend/devops/tests/service/credits/report_credit_service/conftest.py`
- `backend/devops/tests/service/credits/test_credit_services.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed files, and `uv run --package devops pytest backend/devops/tests/service/credits -n 2` fails only with ModuleNotFoundError or ImportError of `erp_devops.service.credits` or the credit models and storage.

**Brief:**

Write the tests first for the business rules of the report credits. Use the real `ReportCreditRepository` on a file in `tmp_path`, a `CreditsConfig` whose schedule is `{critical: 100, high: 50, normal: 25, low: 10}` EUR (test values only), a fixed clock returning `datetime(2026, 12, 15, tzinfo=UTC)`, and no mocks. Read `backend/devops/src/erp_devops/service/triage/triage.py`, a `BaseService` with a clock, and `service/budgets/` first.

The ticket's acceptance criteria to cover:
1. A duplicate, a report that cannot be reproduced and a second report of one fault get no credit: each `CreditDecision` has `earned` False and no credit is stored.
2. A vulnerability report (with an advisory) stays Pending: `grant` raises `SECreditAdvisoryNotDisclosedError`, and the stored credit is still Pending.
3. When a maintainer grants a confirmed first report, its amount equals the schedule for its triage severity. Also test that a schedule changed between creation and grant gives the new amount.
4. A duplicate creates no credit, and the decision's `earlier_report` is the `duplicate_of` report.
5. The same company confirming the same fault twice raises `SECreditClaimedTwiceError`.
6. After `record_disclosure`, the grant succeeds.

Also test:
- The rule that the earlier timestamp earns the credit: a later-confirmed report of another company with an earlier `reported_at` takes the credit, and the Pending one is Refused with amount 0.
- Refuse needs a reason (`SECreditReasonMissingError`).
- Every lifecycle transition that [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) does not allow raises `SECreditTransitionError` (parametrised).
- An unknown id raises `SECreditUnknownError`.
- A severity missing from the schedule raises `SECreditScheduleMissingError`.
- Each change appends its event with actor, amount, severity, bill and reason, as Audit in E-F25-18 asks.
- `update` and `delete` raise `SEOperationNotSupportedError`.
- list: the views, every sort field in both directions, the cursor paging, the facets counted on the filtered rows, no `owner` key in the items, and a first page of 10,000 credits within 1 second ([performance](docs/specs/05-non-functional/performance.md)).
- summary: count, pending, granted, applied_this_year, new_this_month and total_amount on the filtered rows.
- `CreditServices` builds its repository on `config.path` and its service.

Do not assert the wording of reasons, only `earned`, `outcome`, `earlier_report`, states and amounts.

Specifications: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) (main flow, 2a, 3a, errors 2e, 2f, 3e; criteria), [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) (examples table), [BR-F25-03](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md), [BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [FL-F25-07](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md) (step 3, error E1), [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) and [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) (views, KPI strip, facets).

Put builders such as `a_confirmation(report, fault, company, **changes)` in `helpers.py` and the fixtures (clock, config, repository, service) in `conftest.py`, imported by their full path. Use one `Test<Subject>` class per file and no `|` in types.

Interface (the tests and the code meet on it): Uses K01's models (erp_devops.models.credits: ReportCredit, ReportCreditEvent, ReportConfirmation, CreditDecision, the enums; erp_devops.models.credits.reads: ReportCreditQuery, ReportCreditSummary), K02's CreditsConfig (erp_devops.models.config.credits.credits_config), and K03's ReportCreditRepository(path: Path, logger=None) (erp_devops.storage.credits.report_credit_repository). ListPage is erp_devops.models.reads.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets: Dict[str, Dict[str, int]]).

erp_devops.service.credits.report_credit_service.ReportCreditService(BaseService[ReportCredit, str, ReportConfirmation, NoPayload, ReportCreditQuery]).
ClassVars:
- ACTOR = "maintainer"
- BILLING_ACTOR = "billing"
- FIRST_REPORT_REASON = "first confirmed report"
__init__(self, repository: ReportCreditRepository, config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None)

Sync public method:
- amount_for(severity: Severity) -> Decimal: the schedule's amount. Raises SECreditScheduleMissingError when the schedule has none for that severity.

Async public methods:
- decide(confirmation: ReportConfirmation) -> CreditDecision
  - DUPLICATE: earned False, earlier_report = duplicate_of, nothing stored.
  - NOT_REPRODUCED: earned False, reason = missing, nothing stored.
  - CONFIRMED: let existing = repository.for_fault(fault).
    - Any credit of the same company: raise SECreditClaimedTwiceError.
    - A holder in GRANTED or APPLIED, or a PENDING holder with reported_at &lt;= confirmation.reported_at: earned False, earlier_report = holder.report.
    - A PENDING holder with a later reported_at: that holder is updated to REFUSED with amount 0.00 and a REFUSED event, then the new credit is created.
    - The new credit: credit_id = uuid4().hex, state PENDING, amount = amount_for(severity), currency = config.currency, reason = FIRST_REPORT_REASON, advisory copied, reported_at from the confirmation, updated_at = now, and one CREATED event (actor ACTOR, amount, severity). The decision has earned True and the credit.
- create(payload: ReportConfirmation) -> ReportCredit: calls decide, and raises SECreditNotEarnedError when no credit was earned.
- get(key: str) -> Optional[ReportCredit]
- update(key: str, change: NoPayload) -> ReportCredit and delete(key: str) -> None: raise SEOperationNotSupportedError.
- list(query: ReportCreditQuery) -> ListPage
  - The rows are repository.list(query). The view NEEDS_ATTENTION keeps PENDING only, and RECENTLY_CHANGED sorts by updated_at descending; otherwise the rows sort by query.sort (ties by credit_id), reversed when descending.
  - The page is offset int(cursor or 0) with query.limit rows. next_cursor is the next offset as a str, or None.
  - items = credit.model_dump(mode="json", exclude={"owner"}). total = all filtered rows. facets = {"company": {...}, "severity": {...}, "state": {...}} counted on all filtered rows.
- summary(query: ReportCreditQuery) -> ReportCreditSummary: on the same filtered rows (after the view):
  - count
  - pending
  - granted
  - applied_this_year: APPLIED with a bill in the clock's year
  - new_this_month: bill equal to the clock's YYYY-MM
  - total_amount: the sum of the GRANTED and APPLIED amounts
  - currency = config.currency
- grant(credit_id: str, reason: str) -> ReportCredit
  - Raises SECreditUnknownError for an unknown id, SECreditReasonMissingError for a blank reason, and SECreditTransitionError unless the credit is PENDING.
  - With an advisory and no advisory_disclosed, it raises SECreditAdvisoryNotDisclosedError and stores nothing.
  - Otherwise: state GRANTED, amount = amount_for(severity), the reason, updated_at = now, and a GRANTED event.
- refuse(credit_id: str, reason: str) -> ReportCredit: PENDING only, reason required, amount 0.00, a REFUSED event.
- apply(credit_id: str, bill: str) -> ReportCredit: GRANTED only, bill YYYY-MM, an APPLIED event with actor BILLING_ACTOR.
- withdraw(credit_id: str, reason: str) -> ReportCredit: GRANTED only, reason required, a WITHDRAWN event.
- record_disclosure(advisory: str, disclosed_on: date) -> List[ReportCredit]: every PENDING credit of the advisory gets advisory_disclosed and an ADVISORY_DISCLOSED event, and those credits are returned. The others are untouched.

Errors in erp_devops.service.credits.exceptions (credit_errors.py, re-exported by a sorted __all__): SECreditError(Exception), SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditReasonMissingError, SECreditScheduleMissingError, SECreditTransitionError, SECreditUnknownError.

erp_devops.service.credits.credit_services.CreditServices(config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None), with these attributes:
- config
- repository: ReportCreditRepository(Path(config.path))
- report_credit_service: ReportCreditService
- logger

### <a id="k05"></a>K05: Tests of the report credits HTTP API, its rights, its wiring and app.yaml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/credits/test_report_credits_router.py`
- `backend/devops/tests/api/v1/credits/test_report_credits_rights.py`
- `backend/devops/tests/api/v1/credits/test_report_credits_wiring.py`
- `backend/devops/tests/api/v1/credits/helpers.py`
- `backend/devops/tests/api/v1/credits/conftest.py`
- `backend/devops/tests/conf/credits/test_credits_conf.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed files, and `uv run --package devops pytest backend/devops/tests/api/v1/credits backend/devops/tests/conf/credits -n 2` fails only because the credits modules, routes or the `credits` section of `conf/app.yaml` do not exist yet.

**Brief:**

Write the tests first for the report credits API of the devops service. Go through `AppFactory(DevopsConfig(...)).build()` and FastAPI's `TestClient`, as `backend/devops/tests/api/v1/costs/helpers.py` and `tests/api/v1/budgets/` do; read them first. `helpers.py` has `build_client(folder, schedule)`, with the store and `credits.path` under `tmp_path`, plus `as_role(role, company=None)` and `is_problem(...)`. Create credits through `POST /v1/report-credits` as a maintainer.

Router tests:
- The list with filters, views, sort, cursor and limit.
- The `summary` block.
- No `owner` key anywhere.
- GET of one credit, and 404 for an unknown one.
- POST answers 201 with an earned decision.
- A duplicate answers earned false with `earlier_report`, and nothing is listed (ticket criteria 1 and 4).
- The second claim of one company answers 409 (criterion 5).
- A grant answers the schedule amount (criterion 3).
- The grant of a credit with an advisory not disclosed answers 409, and the credit stays pending (criteria 2 and 6). After the disclosure endpoint, the grant passes.
- Refuse with a reason answers 200, and a blank one 422.
- A transition that is not allowed answers 409.
- An invalid body answers a 422 problem.

Rights tests:
- Without a role, or with `hosting_engineer`, the API answers 403.
- `administrator` and `owner` read but cannot grant, refuse, create or record a disclosure (403).
- An administrator sees only the company of `X-SimpleERP-Company`, even when another company is asked, and gets 403 without that header. GET of another company's credit answers 404 for them.

Wiring tests:
- `app.state.report_credit_service` exists.
- The OpenAPI document has the tag `Report credits` and the six paths.

`tests/conf/credits/test_credits_conf.py` (`tests/conf` is at 5 of 5 files, hence the sub-folder):
- `conf/app.yaml` writes out `credits: {path: data/report_credits.jsonl, currency: EUR, schedule: {}}`.
- `DevopsConfig` loads it equal to `CreditsConfig()`.

Specifications: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) (permissions: maintainers confirm and grant, the administrator reads their company's credits, the owner of the product reads the totals; API exposure create, read, update, list), [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md) (actions and who), [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) (hidden field owner; each action checked again on the server), [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md), [BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [D544](docs/specs/06-decisions/f25-devops-agents/d544-benchmark-gaps-f25-devops-agents.md) and [DevOps design](docs/technical/operations/devops.md). Use one `Test<Subject>` class per file, no mocks and no `|` in types.

Interface (the tests and the code meet on it): erp_devops.api.role_guard.RoleGuard gains `ADMINISTRATOR: ClassVar[str] = "administrator"` and nothing else changes. Its header stays X-SimpleERP-Role, and a missing or unlisted role answers 403.

erp_devops.api.v1.credits.report_credits_router.ReportCreditsRouter(service: ReportCreditService, logger: Optional[Logger] = None).
ClassVars:
- COMPANY_HEADER = "X-SimpleERP-Company"
- READERS = (RoleGuard.MAINTAINER, RoleGuard.ADMINISTRATOR, RoleGuard.OWNER)
- DECIDERS = (RoleGuard.MAINTAINER,)
The property router -> APIRouter(tags=["Report credits"]) has these routes:
- GET /v1/report-credits (READERS). Query: company, severity, state, view, sort, descending, cursor, limit (1..200, default 50). Answers 200 {"items", "next_cursor", "total", "facets", "summary"}, where summary = ReportCreditSummary in JSON. An administrator is limited to the company of COMPANY_HEADER, whatever company is asked, and gets 403 without it.
- GET /v1/report-credits/{credit_id} (READERS): 200 with the credit, without "owner". 404 problem when unknown, or of another company for an administrator.
- POST /v1/report-credits (DECIDERS). The body is a ReportConfirmation in JSON. Answers 201 {"outcome", "earned", "credit" (or null, without owner), "reason", "earlier_report"}. 409 problem when the company claims the fault twice; 422 problem on an invalid body.
- POST /v1/report-credits/{credit_id}/grant (DECIDERS) with body {"reason": str}: 200 with the credit. 409 when not pending or the advisory is not disclosed, 404 when unknown, 422 for a blank reason.
- POST /v1/report-credits/{credit_id}/refuse (DECIDERS) with body {"reason": str}: 200 with the credit, and 409, 404 or 422 as for grant.
- POST /v1/report-credit-advisories/{advisory}/disclosure (DECIDERS) with body {"disclosed_on": "YYYY-MM-DD"}: 200 {"items": [credits]}.
Problems are application/problem+json with exactly the keys action, code, detail, reference, status, title and type, and the code DEVOPS-REQUEST-01.

Wiring:
- AppFactory.build() builds CreditServices(self.config.credits, logger=self.logger), sets application.state.report_credit_service, and includes ReportCreditsRouter(services.report_credit_service, self.logger).router.
- AppFactory.TAGS gains {"name": "Report credits", "description": "The credits earned by confirmed reports (E-F25-18)."}.
- OperationProblemHandler.ANSWERS gains, all with ProblemHandler.REQUEST_CODE:
  - SECreditUnknownError: 404
  - SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditScheduleMissingError, SECreditTransitionError: 409
  - SECreditReasonMissingError: 422
- INVALID_REQUESTS gains SEInvalidReportConfirmationException and SEInvalidReportCreditQueryException (422).
- backend/devops/conf/app.yaml gains:
credits:
  path: data/report_credits.jsonl
  currency: EUR
  schedule: {}
- backend/devops/tests/api/openapi_before.json is written again from AppFactory(DevopsConfig()).build().openapi(), with sorted keys and a two-space indent.

Service, models and config as pinned by K01, K02 and K04.

### <a id="k06"></a>K06: Playwright tests of S-F25-27 Report credits and S-F25-L18 Report credits list

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12), [K13](#k13), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/credits/report-credits.e2e.ts`
- `frontend/devops/e2e/credits/report-credits-list.e2e.ts`
- `frontend/devops/e2e/fixtures/reportCreditsApi.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the new files, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list credits` lists every test of both files.

**Brief:**

Write the Playwright tests first for the two screens of the ticket (TKT-21), in `frontend/devops/e2e/credits/`, with the `test` of `e2e/fixtures/test.ts`, which also checks accessibility. Read `e2e/lists/triages.e2e.ts` and `e2e/fixtures/triageListApi.ts` first: the devops API is stood in with `page.route`, including `GET /v1/me` for the roles. Put the stand-in in `e2e/fixtures/reportCreditsApi.ts`: seed credits, record the POSTs, and answer problems in the D122 shape. Do not import from `src/`.

`report-credits.e2e.ts` ([S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md)) needs one test per state of the screen page and of its mock-ups:
- normal, as the maintainer: report, company, severity (Medium for `normal`), amount with currency, reason, bill, state and the KPI strip; Grant and Refuse with reason are offered on Pending rows.
- Grant sends the reason and shows the Granted row.
- Refuse with reason needs a reason, and keeps what was typed when the server fails.
- normal, as the administrator: the values shown, no Grant or Refuse.
- empty: no credit yet, with a link to report a bug.
- loading: placeholders and aria-busy, while the route is held.
- error: the D122 pattern with Retry. A refused credit shows the earlier report of a duplicate, or what is missing to reproduce.
- read-only: a final state (Refused, Applied, Withdrawn) shows no action.
- offline: `context.setOffline(true)` shows that the app is offline, and the screen reloads when the network is back.

The mock-ups are [empty](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-empty-desktop.html), [loading](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-loading-desktop.html), [read-only](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-read-only-desktop.html) and [offline](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-offline-desktop.html).

`report-credits-list.e2e.ts` ([S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md)) needs one test per state:
- loading.
- listed: the first 50 rows, the KPI strip (count, needs attention, new this month) and the facet counts.
- filtered: chips and the result count.
- no result, with Clear filters.
- empty.
- error, with Retry.
- Open › goes to the S-F25-27 route with `?credit=<id>`.
- The owner never shows.

Also check the 2-second answer of [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) for the first page and the [performance](docs/specs/05-non-functional/performance.md) budget. Use the data-testids and routes of the interface.

Interface (the tests and the code meet on it): Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):
- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.
- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=&lt;credit_id> scrolls to that row and focuses it.
Both views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).

API used, stood in by e2e/fixtures/reportCreditsApi.ts:
- GET /v1/me
- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}
- POST /v1/report-credits/{id}/grant {reason}
- POST /v1/report-credits/{id}/refuse {reason}
- Problems as application/problem+json {type, title, status, detail, code, reference, action}.
Credit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.

S-F25-27 (ReportCreditsView) data-testids:
- 'credits-kpis': Pending, Granted, Applied this year, Total.
- 'credits-table', with rows 'credit-row-&lt;credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.
- Row buttons:
  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.
  - 'credit-open-report': maintainer and administrator.
- Dialogs:
  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.
  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.
- States:
  - 'credits-loading': aria-busy="true", placeholders for the headings and the table.
  - 'credits-empty': no credit yet, with a link to /report-a-bug.
  - 'credits-error': role="alert", the D122 title, why, action and reference, and a Retry button 'credits-retry'.
  - 'credits-offline': role="status". The screen reloads when the network is back.
  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.
- A refused credit's reason cell shows the earlier report or what is missing.

S-F25-L18 (ReportCreditsListView) data-testids:
- 'credits-list-kpis': count, needs attention = pending, new this month.
- 'credits-list-facets': company, severity and state, with counts.
- 'credits-list-views': All, Needs attention, Recently changed.
- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-&lt;credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=&lt;id>.
- 'credits-list-count': "n of N results", aria-live="polite".
- 'credits-list-chips': each chip has its remove button.
- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').
- 'credits-list-more': the next page.

Severity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).

### <a id="k07"></a>K07: Vitest tests of the report credits client and store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/api/credits/reportCreditsClient.test.ts`
- `frontend/devops/tests/api/credits/standInCredits.ts`
- `frontend/devops/tests/stores/reportCredits.test.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the new files, and `pnpm --filter ./frontend/devops exec vitest run tests/api/credits tests/stores/reportCredits.test.ts` fails only because `src/api/credits/*` and `src/stores/reportCredits.ts` do not exist yet.

**Brief:**

Write the Vitest tests first for the front-end client and the Pinia store of the report credits in `frontend/devops`. Read `tests/api/triagesClient.test.ts`, `tests/api/standInDevops.ts` and `tests/stores/triageList.test.ts` first, and follow them: a real stand-in server or a stand-in client, never a mocking library.

Client tests:
- `list` builds the query string from the defined fields only.
- GETs are retried once on a network failure or a 5xx, after which the error follows the error pattern, as BR-F3-32 (retry before an error) asks in [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md).
- POSTs are never retried.
- A non-2xx answer gives a `ReportCreditsError` with kind 'problem' and the parsed problem+json, and a rejected fetch gives kind 'network'.
- `grant` and `refuse` send `{reason}` to their paths.

Store tests:
- `load` goes from loading to ready or error.
- `loadMore` appends the next page.
- `grant` and `refuse` replace the row, and keep the error on failure.
- `canDecideCredits`, `canGrant` and `isFinalCreditState` follow the actions table of [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md): Grant and Refuse with reason are for the maintainer only, on Pending rows. Refused, Applied and Withdrawn are final under [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md).

Also: [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) (paged on the server, first 50).

Interface (the tests and the code meet on it): frontend/devops/src/api/credits/reportCreditsTypes.ts exports these types:
- CreditSeverity = 'critical' | 'high' | 'normal' | 'low'
- CreditState = 'pending' | 'granted' | 'refused' | 'applied' | 'withdrawn'
- CreditView = 'all' | 'needs_attention' | 'recently_changed'
- CreditSort = 'amount' | 'bill' | 'company' | 'report' | 'severity' | 'state'
- ReportCreditEvent { kind: string; actor: string; at: string; amount: string | null; severity: CreditSeverity | null; bill: string | null; reason: string | null }
- ReportCredit { credit_id: string; report: number; fault: number; company: string; severity: CreditSeverity; amount: string; currency: string; reason: string; bill: string | null; state: CreditState; advisory: string | null; advisory_disclosed: string | null; reported_at: string; updated_at: string; events: ReportCreditEvent[] }
- ReportCreditSummary { count: number; pending: number; granted: number; applied_this_year: number; new_this_month: number; total_amount: string; currency: string }
- ReportCreditPage { items: ReportCredit[]; next_cursor: string | null; total: number; facets: Record&lt;string, Record&lt;string, number>>; summary: ReportCreditSummary }
- ReportCreditQuery { company?: string; severity?: CreditSeverity; state?: CreditState; view?: CreditView; sort?: CreditSort; descending?: boolean; cursor?: string; limit?: number }
- ReportCreditsProblem { type: string; title: string; status: number; detail: string; code: string; reference: string; action: string }
- ReportCreditsClientOptions { baseUrl?: string; fetch?: typeof fetch }

frontend/devops/src/api/credits/reportCreditsClient.ts exports:
- class ReportCreditsError extends Error { readonly kind: 'network' | 'problem'; readonly status: number | null; readonly problem: ReportCreditsProblem | null }
- interface ReportCreditsClient {
  list(query?: ReportCreditQuery): Promise&lt;ReportCreditPage>
  get(creditId: string): Promise&lt;ReportCredit>
  grant(creditId: string, reason: string): Promise&lt;ReportCredit>
  refuse(creditId: string, reason: string): Promise&lt;ReportCredit>
  }
- function createReportCreditsClient(options?: ReportCreditsClientOptions): ReportCreditsClient
The base URL defaults to window.location.origin, without a trailing slash. Paths:
- GET /v1/report-credits?&lt;defined fields; descending as 'true' or 'false'>
- GET /v1/report-credits/{id}
- POST /v1/report-credits/{id}/grant {reason}
- POST /v1/report-credits/{id}/refuse {reason}
GETs are retried once on a fetch rejection or a status >= 500; POSTs are never retried. A non-2xx answer throws ReportCreditsError('problem'), and a rejection throws ReportCreditsError('network').

frontend/devops/src/stores/reportCredits.ts exports:
- type ReportCreditsStatus = 'idle' | 'loading' | 'ready' | 'error'
- useReportCreditsStore = defineStore('reportCredits', ...) with:
  - state: { status: ReportCreditsStatus; credits: ReportCredit[]; summary: ReportCreditSummary | null; facets: Record&lt;string, Record&lt;string, number>>; total: number; nextCursor: string | null; query: ReportCreditQuery; error: ReportCreditsError | null }
  - actions:
    - setClient(client: ReportCreditsClient): void (the default is createReportCreditsClient())
    - load(query?: ReportCreditQuery): Promise&lt;void>: replaces the rows, and keeps the query on error
    - loadMore(): Promise&lt;void>: appends the next page while nextCursor is set
    - grant(creditId: string, reason: string): Promise&lt;ReportCredit>
    - refuse(creditId: string, reason: string): Promise&lt;ReportCredit>
    grant and refuse replace the row, and on failure set error and throw it again.
- function canDecideCredits(roles: string[]): boolean: true only with 'maintainer'
- function isFinalCreditState(state: CreditState): boolean: refused, applied and withdrawn
- function canGrant(credit: ReportCredit, roles: string[]): boolean: maintainer, and the credit is pending

### <a id="k08"></a>K08: Report credit models, enums and exceptions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K11](#k11), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/credits/__init__.py`
- `backend/devops/src/erp_devops/models/credits/enums.py`
- `backend/devops/src/erp_devops/models/credits/report_credit.py`
- `backend/devops/src/erp_devops/models/credits/report_credit_event.py`
- `backend/devops/src/erp_devops/models/credits/report_confirmation.py`
- `backend/devops/src/erp_devops/models/credits/credit_decision.py`
- `backend/devops/src/erp_devops/models/credits/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/credits/exceptions/report_credit_exceptions.py`
- `backend/devops/src/erp_devops/models/credits/exceptions/report_credit_event_exceptions.py`
- `backend/devops/src/erp_devops/models/credits/exceptions/report_confirmation_exceptions.py`
- `backend/devops/src/erp_devops/models/credits/exceptions/credit_decision_exceptions.py`
- `backend/devops/src/erp_devops/models/credits/reads/__init__.py`
- `backend/devops/src/erp_devops/models/credits/reads/report_credit_query.py`
- `backend/devops/src/erp_devops/models/credits/reads/report_credit_summary.py`
- `backend/devops/src/erp_devops/models/credits/reads/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/credits/reads/exceptions/report_credit_query_exceptions.py`
- `backend/devops/src/erp_devops/models/credits/reads/exceptions/report_credit_summary_exceptions.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/credits -n 2` passes, `uv run mypy backend/devops/src` and `uv run ruff check backend/devops/src/erp_devops/models/credits` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the models of the report credit in the closed devops service, so that K01's tests in `backend/devops/tests/models/credits/` pass. Follow `backend/devops/src/erp_devops/models/vulnerabilities/vulnerability_case.py` and `models/budgets/` exactly:
- one class per file
- every field with `Field(description=...)` and a `validate_<field>` before-validator that raises its own exception, with `None` becoming the default
- booleans refused where a number is expected, strings stripped and refused when empty
- `extra="forbid"`, and `frozen=True` where pinned
- the exception bases first in their grouped files, re-exported by sorted `__all__`
- Google docstrings, and no logging in models

`models/credits/` holds the enums and 4 model files (5 of 5), so the query and the summary go in `models/credits/reads/`. Severity is `erp_devops.models.triage.enums.Severity`: do not redefine it.

Specifications: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md), [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md), [BR-F25-03](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md), [BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md), [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). Messages follow the `exception-and-log-messages` skill. Write no `|` in types.

Interface (the tests and the code meet on it): Package erp_devops.models.credits (backend/devops/src/erp_devops/models/credits/). Severity is erp_devops.models.triage.enums.Severity (CRITICAL="critical", HIGH="high", NORMAL="normal", LOW="low"), reused, never redefined.

enums.py (StrEnum, @unique, classes sorted by name):
- CreditOutcome: CONFIRMED="confirmed", DUPLICATE="duplicate", NOT_REPRODUCED="not_reproduced"
- ReportCreditEventKind: ADVISORY_DISCLOSED="advisory_disclosed", APPLIED="applied", CREATED="created", GRANTED="granted", REFUSED="refused", WITHDRAWN="withdrawn"
- ReportCreditSortField: AMOUNT="amount", BILL="bill", COMPANY="company", REPORT="report", SEVERITY="severity", STATE="state"
- ReportCreditState: APPLIED="applied", GRANTED="granted", PENDING="pending", REFUSED="refused", WITHDRAWN="withdrawn"
- ReportCreditView: ALL="all", NEEDS_ATTENTION="needs_attention", RECENTLY_CHANGED="recently_changed"

report_credit_event.py: class ReportCreditEvent(BaseModel), model_config = ConfigDict(extra="forbid", frozen=True). Fields:
- kind: ReportCreditEventKind
- actor: str (stripped, not empty)
- at: datetime (timezone-aware, a naive one is refused)
- amount: Optional[Decimal] = None (>= 0)
- severity: Optional[Severity] = None
- bill: Optional[str] = None (YYYY-MM)
- reason: Optional[str] = None (stripped, not empty when given)

report_credit.py: class ReportCredit(BaseModel), model_config = ConfigDict(extra="forbid"). ClassVars: BILL_PATTERN = r"^\d{4}-(0[1-9]|1[0-2])$", CURRENCY_PATTERN = r"^[A-Z]{3}$", REPORT_MIN = 1, AMOUNT_PLACES = Decimal("0.01"). Fields:
- credit_id: str (stripped, not empty)
- report: int (>= REPORT_MIN, bool refused)
- fault: int (>= REPORT_MIN; the issue of the fault, equal to report for a first report)
- company: str (stripped, not empty)
- severity: Severity
- amount: Decimal (>= 0, quantised to AMOUNT_PLACES, bool refused)
- currency: str = "EUR" (CURRENCY_PATTERN)
- reason: str (stripped, not empty)
- bill: Optional[str] = None (BILL_PATTERN)
- state: ReportCreditState = ReportCreditState.PENDING
- owner: str (stripped, not empty; personal data)
- advisory: Optional[str] = None (stripped, not empty when given)
- advisory_disclosed: Optional[date] = None (date or YYYY-MM-DD)
- reported_at: datetime (aware)
- updated_at: datetime (aware)
- events: List[ReportCreditEvent] = []
model_validator(mode="after") rules:
- state APPLIED without bill: SEReportCreditAppliedWithoutBill
- advisory_disclosed set without advisory: SEReportCreditDisclosedWithoutAdvisory
- state GRANTED or APPLIED with an advisory and no advisory_disclosed: SEReportCreditGrantedBeforeDisclosure

report_confirmation.py: class ReportConfirmation(BaseModel), extra="forbid". Fields:
- report: int (>= 1)
- fault: int (>= 1)
- company: str
- owner: str
- severity: Severity
- reported_at: datetime (aware)
- outcome: CreditOutcome = CONFIRMED
- duplicate_of: Optional[int] = None (>= 1)
- missing: Optional[str] = None (what is missing to reproduce)
- advisory: Optional[str] = None
After rules:
- DUPLICATE without duplicate_of: SEReportConfirmationDuplicateWithoutEarlier
- duplicate_of == report: SEReportConfirmationDuplicateOfItself
- NOT_REPRODUCED without missing: SEReportConfirmationNotReproducedWithoutMissing

credit_decision.py: class CreditDecision(BaseModel), extra="forbid", frozen=True. Fields:
- outcome: CreditOutcome
- earned: bool
- credit: Optional[ReportCredit] = None
- reason: str (not empty)
- earlier_report: Optional[int] = None (>= 1)
After rule: earned without a credit, or a credit while not earned: SECreditDecisionEarnedMismatch.

Package erp_devops.models.credits.reads:
- report_credit_query.py: class ReportCreditQuery(BaseModel), extra="forbid". ClassVars: LIMIT_MIN = 1, LIMIT_MAX = 200, LIMIT_DEFAULT = 50. Fields:
  - company: Optional[str] = None
  - severity: Optional[Severity] = None
  - state: Optional[ReportCreditState] = None
  - view: ReportCreditView = ALL
  - sort: ReportCreditSortField = REPORT
  - descending: bool = False
  - cursor: Optional[str] = None (digits only: the offset of the page)
  - limit: int = 50 (in [LIMIT_MIN, LIMIT_MAX], bool refused)
- report_credit_summary.py: class ReportCreditSummary(BaseModel), extra="forbid", frozen=True. Fields:
  - count, pending, granted, applied_this_year, new_this_month: int = 0 (>= 0, bool refused)
  - total_amount: Decimal = Decimal("0.00") (>= 0)
  - currency: str = "EUR"

Exceptions. Each base subclasses Exception and opens its grouped file. Each field has its own SE&lt;Model>Invalid&lt;Field>, with the field in CamelCase: SEReportCreditInvalidCreditId, SEReportCreditInvalidAdvisoryDisclosed, SEReportCreditEventInvalidAt, SEReportConfirmationInvalidDuplicateOf, SECreditDecisionInvalidEarlierReport, SEReportCreditQueryInvalidLimit, SEReportCreditSummaryInvalidTotalAmount and so on.
- erp_devops.models.credits.exceptions:
  - report_credit_exceptions.py: SEInvalidReportCreditException, then SEReportCreditAppliedWithoutBill, SEReportCreditDisclosedWithoutAdvisory, SEReportCreditGrantedBeforeDisclosure and the field exceptions
  - report_credit_event_exceptions.py: SEInvalidReportCreditEventException and its field exceptions
  - report_confirmation_exceptions.py: SEInvalidReportConfirmationException, SEReportConfirmationDuplicateOfItself, SEReportConfirmationDuplicateWithoutEarlier, SEReportConfirmationNotReproducedWithoutMissing and the field exceptions
  - credit_decision_exceptions.py: SEInvalidCreditDecisionException, SECreditDecisionEarnedMismatch and the field exceptions
- erp_devops.models.credits.reads.exceptions:
  - report_credit_query_exceptions.py: SEInvalidReportCreditQueryException and its field exceptions
  - report_credit_summary_exceptions.py: SEInvalidReportCreditSummaryException and its field exceptions
Each exceptions/__init__.py re-exports through a sorted __all__. Tests import from the package, for example `from erp_devops.models.credits.exceptions import SEReportCreditInvalidAmount`.

### <a id="k09"></a>K09: Credits configuration section and the DevopsConfig field

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K14](#k14), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/config/credits/__init__.py`
- `backend/devops/src/erp_devops/models/config/credits/credits_config.py`
- `backend/devops/src/erp_devops/models/config/credits/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/config/credits/exceptions/credits_config_exceptions.py`
- `backend/devops/src/erp_devops/models/devops_configs/devops_config.py`
- `backend/devops/src/erp_devops/models/devops_configs/exceptions/devops_config_exceptions.py`
- `backend/devops/src/erp_devops/models/config/exceptions/__init__.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/config -n 2` passes, `uv run mypy backend/devops/src` and `uv run ruff check backend/devops/src/erp_devops/models/config` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `CreditsConfig`, the configuration section of the report credits, and add it to `DevopsConfig`, so that K02's tests pass. Follow `models/config/budgets/budgets_config.py` and `models/config/devops_config.py`: its `validate_store` is the model for `validate_credits`.

The schedule is the maintainers' published schedule of amounts by severity (Configurable in [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md)). Per the TICKET.md assumption it defaults to empty: no amount is invented. Keys are the triage severities of [BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md).

Also: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md), [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). Do not touch `conf/app.yaml`: K17 owns it.

Interface (the tests and the code meet on it): erp_devops.models.config.credits.credits_config.CreditsConfig(BaseModel), model_config = ConfigDict(extra="forbid", validate_default=True). ClassVars: CURRENCY_PATTERN = r"^[A-Z]{3}$", AMOUNT_PLACES = Decimal("0.01"). Fields:
- path: str = "data/report_credits.jsonl" (stripped, not empty): the append-only file of the credits
- currency: str = "EUR" (CURRENCY_PATTERN)
- schedule: Dict[Severity, Decimal] = {} (keys are erp_devops.models.triage.enums.Severity values; amounts >= 0 with at most two decimals; booleans refused; None becomes {})

Exceptions in erp_devops.models.config.credits.exceptions (credits_config_exceptions.py, re-exported by a sorted __all__): SEInvalidCreditsConfigException(Exception), SECreditsConfigInvalidCurrency, SECreditsConfigInvalidPath, SECreditsConfigInvalidSchedule.

erp_devops.models.config.devops_config.DevopsConfig gains the field `credits: CreditsConfig = Field(default_factory=CreditsConfig, description="The settings of the report credits.")`. Its validator validate_credits (mode="before") turns None into the default and raises SEDevopsConfigInvalidCredits when the value is neither a mapping nor a CreditsConfig. SEDevopsConfigInvalidCredits(SEInvalidDevopsConfigException) is new in erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.

### <a id="k10"></a>K10: Front end: report credits API client and Pinia store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K07](#k07) | [K12](#k12), [K13](#k13) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/credits/reportCreditsClient.ts`
- `frontend/devops/src/api/credits/reportCreditsTypes.ts`
- `frontend/devops/src/stores/reportCredits.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec vitest run tests/api/credits tests/stores/reportCredits.test.ts` passes.

**Brief:**

Write the API client and the Pinia store of the report credits in `frontend/devops`, so that K07's Vitest tests pass. Follow `src/api/triagesClient.ts`, `src/api/types/triages.ts` and `src/stores/triageList.ts`.

- The client calls the devops API on the page's own origin.
- It retries a GET once before reporting an error (BR-F3-32, cited by [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md)), and parses D122 problems.
- The store keeps the page, the summary and the facets, which [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) pages on the server, and it offers grant and refuse.
- The role helpers follow the Actions table of [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md) and the final states of [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md).

The client and store do not touch files of T1.32 (`src/api/work/`, `routes.ts`, `items.ts`).

Interface (the tests and the code meet on it): frontend/devops/src/api/credits/reportCreditsTypes.ts exports these types:
- CreditSeverity = 'critical' | 'high' | 'normal' | 'low'
- CreditState = 'pending' | 'granted' | 'refused' | 'applied' | 'withdrawn'
- CreditView = 'all' | 'needs_attention' | 'recently_changed'
- CreditSort = 'amount' | 'bill' | 'company' | 'report' | 'severity' | 'state'
- ReportCreditEvent { kind: string; actor: string; at: string; amount: string | null; severity: CreditSeverity | null; bill: string | null; reason: string | null }
- ReportCredit { credit_id: string; report: number; fault: number; company: string; severity: CreditSeverity; amount: string; currency: string; reason: string; bill: string | null; state: CreditState; advisory: string | null; advisory_disclosed: string | null; reported_at: string; updated_at: string; events: ReportCreditEvent[] }
- ReportCreditSummary { count: number; pending: number; granted: number; applied_this_year: number; new_this_month: number; total_amount: string; currency: string }
- ReportCreditPage { items: ReportCredit[]; next_cursor: string | null; total: number; facets: Record&lt;string, Record&lt;string, number>>; summary: ReportCreditSummary }
- ReportCreditQuery { company?: string; severity?: CreditSeverity; state?: CreditState; view?: CreditView; sort?: CreditSort; descending?: boolean; cursor?: string; limit?: number }
- ReportCreditsProblem { type: string; title: string; status: number; detail: string; code: string; reference: string; action: string }
- ReportCreditsClientOptions { baseUrl?: string; fetch?: typeof fetch }

frontend/devops/src/api/credits/reportCreditsClient.ts exports:
- class ReportCreditsError extends Error { readonly kind: 'network' | 'problem'; readonly status: number | null; readonly problem: ReportCreditsProblem | null }
- interface ReportCreditsClient {
  list(query?: ReportCreditQuery): Promise&lt;ReportCreditPage>
  get(creditId: string): Promise&lt;ReportCredit>
  grant(creditId: string, reason: string): Promise&lt;ReportCredit>
  refuse(creditId: string, reason: string): Promise&lt;ReportCredit>
  }
- function createReportCreditsClient(options?: ReportCreditsClientOptions): ReportCreditsClient
The base URL defaults to window.location.origin, without a trailing slash. Paths:
- GET /v1/report-credits?&lt;defined fields; descending as 'true' or 'false'>
- GET /v1/report-credits/{id}
- POST /v1/report-credits/{id}/grant {reason}
- POST /v1/report-credits/{id}/refuse {reason}
GETs are retried once on a fetch rejection or a status >= 500; POSTs are never retried. A non-2xx answer throws ReportCreditsError('problem'), and a rejection throws ReportCreditsError('network').

frontend/devops/src/stores/reportCredits.ts exports:
- type ReportCreditsStatus = 'idle' | 'loading' | 'ready' | 'error'
- useReportCreditsStore = defineStore('reportCredits', ...) with:
  - state: { status: ReportCreditsStatus; credits: ReportCredit[]; summary: ReportCreditSummary | null; facets: Record&lt;string, Record&lt;string, number>>; total: number; nextCursor: string | null; query: ReportCreditQuery; error: ReportCreditsError | null }
  - actions:
    - setClient(client: ReportCreditsClient): void (the default is createReportCreditsClient())
    - load(query?: ReportCreditQuery): Promise&lt;void>: replaces the rows, and keeps the query on error
    - loadMore(): Promise&lt;void>: appends the next page while nextCursor is set
    - grant(creditId: string, reason: string): Promise&lt;ReportCredit>
    - refuse(creditId: string, reason: string): Promise&lt;ReportCredit>
    grant and refuse replace the row, and on failure set error and throw it again.
- function canDecideCredits(roles: string[]): boolean: true only with 'maintainer'
- function isFinalCreditState(state: CreditState): boolean: refused, applied and withdrawn
- function canGrant(credit: ReportCredit, roles: string[]): boolean: maintainer, and the credit is pending

### <a id="k11"></a>K11: Report credit repository on JSON lines

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K08](#k08) | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/credits/__init__.py`
- `backend/devops/src/erp_devops/storage/credits/report_credit_repository.py`
- `backend/devops/src/erp_devops/storage/credits/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/credits/exceptions/credit_storage_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/credits -n 2` passes, `uv run mypy backend/devops/src` and `uv run ruff check backend/devops/src/erp_devops/storage/credits` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `ReportCreditRepository`, so that K03's tests in `backend/devops/tests/storage/credits/` pass, including the 1-second list of 10,000 credits. Follow `storage/budgets/budget_notice_repository.py`:
- the blocking file work goes through `asyncio.to_thread` with the inherited `_append` and `_read_lines`
- a line that does not validate raises `SECreditRecordUnreadableError`, logged at ERROR with only `type(error).__name__`
- `delete` raises through `self._unsupported("delete")`

Each version is appended, and the latest line of a credit id wins, so the history stays, as Audit and Retention (10 years) of [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) ask. Storage only reads and writes: no rule of [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) goes here. Log counts and ids, never a line's content or the owner.

Also: [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md), [performance](docs/specs/05-non-functional/performance.md) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).

Interface (the tests and the code meet on it): Models from erp_devops.models.credits: ReportCredit, ReportCreditState, Severity (erp_devops.models.triage.enums), and ReportCreditQuery (erp_devops.models.credits.reads.report_credit_query), as pinned by K01.

erp_devops.storage.credits.report_credit_repository.ReportCreditRepository(JsonLinesRepository[ReportCredit, str, ReportCredit, ReportCredit, ReportCreditQuery]). The constructor is inherited: __init__(self, path: Path, logger: Optional[Logger] = None). Methods, all async:
- create(payload: ReportCredit) -> ReportCredit: appends the credit. Raises SECreditRecordExistsError when its credit_id is stored already.
- read(key: str) -> Optional[ReportCredit]: the latest stored version, or None.
- update(key: str, change: ReportCredit) -> ReportCredit: appends change as the new version. Raises SECreditRecordNotFoundError when key is unknown, and SECreditRecordMismatchError when change.credit_id != key.
- delete(key: str) -> None: always raises SEOperationNotSupportedError (erp_devops.models.exceptions).
- list(query: ReportCreditQuery) -> List[ReportCredit]: the latest version of every credit matching query.company, query.severity and query.state (None matches all), in first-stored order. It ignores view, sort, cursor and limit, because the service sorts and pages.
- for_fault(fault: int) -> List[ReportCredit]: the latest versions of the credits of that fault.
- for_advisory(advisory: str) -> List[ReportCredit]: the latest versions of the credits of that advisory.

Errors in erp_devops.storage.credits.exceptions (credit_storage_errors.py, re-exported by a sorted __all__): SECreditStorageError(Exception), SECreditRecordExistsError, SECreditRecordMismatchError, SECreditRecordNotFoundError, SECreditRecordUnreadableError (a stored line that does not validate). File failures stay SEJsonLinesFileUnreadableError and SEJsonLinesFileUnwritableError of erp_devops.storage.exceptions.

### <a id="k12"></a>K12: Front end: S-F25-27 Report credits screen

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K06](#k06), [K10](#k10) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/credits/ReportCreditsView.vue`
- `frontend/devops/src/locales/en/credits.json`
- `frontend/devops/src/locales/fr/credits.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec vitest run tests/locales` passes.

**Brief:**

Build the screen [S-F25-27 Report credits](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md) in `frontend/devops/src/views/credits/ReportCreditsView.vue`, with its English and French texts in `src/locales/{en,fr}/credits.json` (keys under `credits.`). The i18n loader globs `locales/*/*.json`, and `tests/locales/catalogues.test.ts` must still pass.

What the screen shows:
- The KPI header: Pending, Granted, Applied this year, Total.
- The table: report, company, severity, amount with currency, reason, bill, state.
- Grant and Refuse with reason, with their dialogs and reason fields, for the maintainer on Pending rows only.
- Open report for the maintainer and the administrator.
- No action on a final state (Refused, Applied, Withdrawn: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md)), nor for a user who is no maintainer.

Its states: normal, empty, loading, error (D122, with Retry; what the user typed stays), read-only and offline. Offline means it is not available offline: it shows so and reloads when the network is back, reusing `src/composables/useConnection.ts` or `src/network/` if they fit. It focuses the row of `?credit=<id>`.

Read the mock-ups first: [empty](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-empty-desktop.html), [loading](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-loading-desktop.html), [read-only](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-read-only-desktop.html) and [offline](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-offline-desktop.html). Accessibility: every control is reachable by keyboard, states are announced, and nothing relies on colour alone. Use the design tokens of `src/styles/tokens.css`.

Related pages: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) (2 s for 10,000 records), [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) and [FL-F25-07](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md).

Do not touch `src/router/routes.ts`, `src/navigation/items.ts` or `src/shell/AppShell.vue`: they belong to T1.32. K15 adds the route.

Interface (the tests and the code meet on it): Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):
- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.
- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=&lt;credit_id> scrolls to that row and focuses it.
Both views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).

API used, stood in by e2e/fixtures/reportCreditsApi.ts:
- GET /v1/me
- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}
- POST /v1/report-credits/{id}/grant {reason}
- POST /v1/report-credits/{id}/refuse {reason}
- Problems as application/problem+json {type, title, status, detail, code, reference, action}.
Credit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.

S-F25-27 (ReportCreditsView) data-testids:
- 'credits-kpis': Pending, Granted, Applied this year, Total.
- 'credits-table', with rows 'credit-row-&lt;credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.
- Row buttons:
  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.
  - 'credit-open-report': maintainer and administrator.
- Dialogs:
  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.
  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.
- States:
  - 'credits-loading': aria-busy="true", placeholders for the headings and the table.
  - 'credits-empty': no credit yet, with a link to /report-a-bug.
  - 'credits-error': role="alert", the D122 title, why, action and reference, and a Retry button 'credits-retry'.
  - 'credits-offline': role="status". The screen reloads when the network is back.
  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.
- A refused credit's reason cell shows the earlier report or what is missing.

S-F25-L18 (ReportCreditsListView) data-testids:
- 'credits-list-kpis': count, needs attention = pending, new this month.
- 'credits-list-facets': company, severity and state, with counts.
- 'credits-list-views': All, Needs attention, Recently changed.
- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-&lt;credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=&lt;id>.
- 'credits-list-count': "n of N results", aria-live="polite".
- 'credits-list-chips': each chip has its remove button.
- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').
- 'credits-list-more': the next page.

Severity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).

### <a id="k13"></a>K13: Front end: S-F25-L18 Report credits list

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K06](#k06), [K10](#k10) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/credits/ReportCreditsListView.vue`
- `frontend/devops/src/locales/en/creditsList.json`
- `frontend/devops/src/locales/fr/creditsList.json`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec vitest run tests/locales` passes.

**Brief:**

Build the aggregated list [S-F25-L18 Report credits](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) in `frontend/devops/src/views/credits/ReportCreditsListView.vue`, with its texts in `src/locales/{en,fr}/creditsList.json` (keys under `creditsList.`). Reuse `src/views/lists/AggregatedList.vue` and `src/lists/usePagedList.ts` where they fit, without changing them.

Build:
- The KPI strip: count, needs attention (Pending), new this month by bill.
- The facets company, severity and state, counted on the visible rows.
- The saved views All, Needs attention and Recently changed.
- Sortable columns Report, Company, Severity, Amount, Bill and State.
- Filter chips, the result count announced, and server paging with the first 50.
- Open ›, which goes to S-F25-27 `?credit=<id>`.
- The states loading, listed, filtered, no result, empty and error with Retry.

The owner is never shown (Hidden fields). The bulk bar, Tag, Delete, New, Export, Ask about this list and chart pinning are not built: see the plan's assumptions.

Also: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md), [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) and [performance](docs/specs/05-non-functional/performance.md) (first page within 1 s). Do not touch the files of T1.32 (`routes.ts`, `items.ts`, `AppShell.vue`, `src/work/`).

Interface (the tests and the code meet on it): Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):
- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.
- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=&lt;credit_id> scrolls to that row and focuses it.
Both views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).

API used, stood in by e2e/fixtures/reportCreditsApi.ts:
- GET /v1/me
- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}
- POST /v1/report-credits/{id}/grant {reason}
- POST /v1/report-credits/{id}/refuse {reason}
- Problems as application/problem+json {type, title, status, detail, code, reference, action}.
Credit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.

S-F25-27 (ReportCreditsView) data-testids:
- 'credits-kpis': Pending, Granted, Applied this year, Total.
- 'credits-table', with rows 'credit-row-&lt;credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.
- Row buttons:
  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.
  - 'credit-open-report': maintainer and administrator.
- Dialogs:
  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.
  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.
- States:
  - 'credits-loading': aria-busy="true", placeholders for the headings and the table.
  - 'credits-empty': no credit yet, with a link to /report-a-bug.
  - 'credits-error': role="alert", the D122 title, why, action and reference, and a Retry button 'credits-retry'.
  - 'credits-offline': role="status". The screen reloads when the network is back.
  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.
- A refused credit's reason cell shows the earlier report or what is missing.

S-F25-L18 (ReportCreditsListView) data-testids:
- 'credits-list-kpis': count, needs attention = pending, new this month.
- 'credits-list-facets': company, severity and state, with counts.
- 'credits-list-views': All, Needs attention, Recently changed.
- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-&lt;credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=&lt;id>.
- 'credits-list-count': "n of N results", aria-live="polite".
- 'credits-list-chips': each chip has its remove button.
- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').
- 'credits-list-more': the next page.

Severity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).

### <a id="k14"></a>K14: Report credit service, its errors and its assembly

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K04](#k04), [K08](#k08), [K09](#k09), [K11](#k11) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/credits/__init__.py`
- `backend/devops/src/erp_devops/service/credits/report_credit_service.py`
- `backend/devops/src/erp_devops/service/credits/credit_services.py`
- `backend/devops/src/erp_devops/service/credits/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/credits/exceptions/credit_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/credits -n 2` passes, `uv run mypy backend/devops/src` and `uv run ruff check backend/devops/src/erp_devops/service/credits` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `ReportCreditService` on `BaseService` (D576; see `service/triage/triage_service.py` for the clock and `_unsupported`) and `CreditServices`, which assembles the repository and the service so that `api` never imports `storage` (as `service/budgets/budget_services.py` does). K04's tests in `backend/devops/tests/service/credits/` must pass.

Rules:
- Only a confirmed first report of a fault earns a credit: duplicates, reports that cannot be reproduced and second reports earn none, and the earlier timestamp wins ([BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) examples, [BR-F25-03](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md)).
- The same company claiming a fault twice is refused (UC-F25-27 3e).
- The amount is the published schedule for the triage severity ([BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md)), at creation and again at the grant (ticket criterion 3).
- A vulnerability report is never granted before its advisory is disclosed, and stays Pending ([BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [FL-F25-07](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md) E1).
- `record_disclosure` is the hook that T1.28 or a maintainer calls.
- The lifecycle and audit events follow [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md), and the list, summary and views follow [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md).

Log each decision at INFO with ids and counts, and log a refusal at WARNING or ERROR just before raising. Never log the owner. Use `match`/`case` on the enums.

Also: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md), [D544](docs/specs/06-decisions/f25-devops-agents/d544-benchmark-gaps-f25-devops-agents.md) and [DevOps design](docs/technical/operations/devops.md).

Interface (the tests and the code meet on it): Uses K01's models (erp_devops.models.credits: ReportCredit, ReportCreditEvent, ReportConfirmation, CreditDecision, the enums; erp_devops.models.credits.reads: ReportCreditQuery, ReportCreditSummary), K02's CreditsConfig (erp_devops.models.config.credits.credits_config), and K03's ReportCreditRepository(path: Path, logger=None) (erp_devops.storage.credits.report_credit_repository). ListPage is erp_devops.models.reads.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets: Dict[str, Dict[str, int]]).

erp_devops.service.credits.report_credit_service.ReportCreditService(BaseService[ReportCredit, str, ReportConfirmation, NoPayload, ReportCreditQuery]).
ClassVars:
- ACTOR = "maintainer"
- BILLING_ACTOR = "billing"
- FIRST_REPORT_REASON = "first confirmed report"
__init__(self, repository: ReportCreditRepository, config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None)

Sync public method:
- amount_for(severity: Severity) -> Decimal: the schedule's amount. Raises SECreditScheduleMissingError when the schedule has none for that severity.

Async public methods:
- decide(confirmation: ReportConfirmation) -> CreditDecision
  - DUPLICATE: earned False, earlier_report = duplicate_of, nothing stored.
  - NOT_REPRODUCED: earned False, reason = missing, nothing stored.
  - CONFIRMED: let existing = repository.for_fault(fault).
    - Any credit of the same company: raise SECreditClaimedTwiceError.
    - A holder in GRANTED or APPLIED, or a PENDING holder with reported_at &lt;= confirmation.reported_at: earned False, earlier_report = holder.report.
    - A PENDING holder with a later reported_at: that holder is updated to REFUSED with amount 0.00 and a REFUSED event, then the new credit is created.
    - The new credit: credit_id = uuid4().hex, state PENDING, amount = amount_for(severity), currency = config.currency, reason = FIRST_REPORT_REASON, advisory copied, reported_at from the confirmation, updated_at = now, and one CREATED event (actor ACTOR, amount, severity). The decision has earned True and the credit.
- create(payload: ReportConfirmation) -> ReportCredit: calls decide, and raises SECreditNotEarnedError when no credit was earned.
- get(key: str) -> Optional[ReportCredit]
- update(key: str, change: NoPayload) -> ReportCredit and delete(key: str) -> None: raise SEOperationNotSupportedError.
- list(query: ReportCreditQuery) -> ListPage
  - The rows are repository.list(query). The view NEEDS_ATTENTION keeps PENDING only, and RECENTLY_CHANGED sorts by updated_at descending; otherwise the rows sort by query.sort (ties by credit_id), reversed when descending.
  - The page is offset int(cursor or 0) with query.limit rows. next_cursor is the next offset as a str, or None.
  - items = credit.model_dump(mode="json", exclude={"owner"}). total = all filtered rows. facets = {"company": {...}, "severity": {...}, "state": {...}} counted on all filtered rows.
- summary(query: ReportCreditQuery) -> ReportCreditSummary: on the same filtered rows (after the view):
  - count
  - pending
  - granted
  - applied_this_year: APPLIED with a bill in the clock's year
  - new_this_month: bill equal to the clock's YYYY-MM
  - total_amount: the sum of the GRANTED and APPLIED amounts
  - currency = config.currency
- grant(credit_id: str, reason: str) -> ReportCredit
  - Raises SECreditUnknownError for an unknown id, SECreditReasonMissingError for a blank reason, and SECreditTransitionError unless the credit is PENDING.
  - With an advisory and no advisory_disclosed, it raises SECreditAdvisoryNotDisclosedError and stores nothing.
  - Otherwise: state GRANTED, amount = amount_for(severity), the reason, updated_at = now, and a GRANTED event.
- refuse(credit_id: str, reason: str) -> ReportCredit: PENDING only, reason required, amount 0.00, a REFUSED event.
- apply(credit_id: str, bill: str) -> ReportCredit: GRANTED only, bill YYYY-MM, an APPLIED event with actor BILLING_ACTOR.
- withdraw(credit_id: str, reason: str) -> ReportCredit: GRANTED only, reason required, a WITHDRAWN event.
- record_disclosure(advisory: str, disclosed_on: date) -> List[ReportCredit]: every PENDING credit of the advisory gets advisory_disclosed and an ADVISORY_DISCLOSED event, and those credits are returned. The others are untouched.

Errors in erp_devops.service.credits.exceptions (credit_errors.py, re-exported by a sorted __all__): SECreditError(Exception), SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditReasonMissingError, SECreditScheduleMissingError, SECreditTransitionError, SECreditUnknownError.

erp_devops.service.credits.credit_services.CreditServices(config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None), with these attributes:
- config
- repository: ReportCreditRepository(Path(config.path))
- report_credit_service: ReportCreditService
- logger

### <a id="k15"></a>K15: Front end: report credits routes

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K06](#k06), [K12](#k12), [K13](#k13) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/credits/creditRoutes.ts`
- `frontend/devops/src/router/createDevopsRouter.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts credits` passes.

**Brief:**

Register the two screens of the ticket, [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md) and [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md), as the interface pins:
- `creditRoutes.ts` lazy-loads both views, with the meta roles the guard `src/router/requireRole.ts` reads.
- `createDevopsRouter.ts` appends `creditRoutes` after `routes`.

`src/router/routes.ts`, `src/navigation/items.ts` and `src/shell/AppShell.vue` are held by the open ticket T1.32 and must not be touched. So the menu entry 'DevOps agents › Report credits' is left as a follow-up (plan assumption), and the screens are reached by their URLs and by Open ›.

Then run the Playwright tests of K06 against the images of `compose.e2e.yaml` and make them pass. Fix only the files of this task. If a view must change, report it in `blocked_by` for K12 or K13 (TKT-19).

Also: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md).

Interface (the tests and the code meet on it): Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):
- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.
- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=&lt;credit_id> scrolls to that row and focuses it.
Both views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).

API used, stood in by e2e/fixtures/reportCreditsApi.ts:
- GET /v1/me
- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}
- POST /v1/report-credits/{id}/grant {reason}
- POST /v1/report-credits/{id}/refuse {reason}
- Problems as application/problem+json {type, title, status, detail, code, reference, action}.
Credit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.

S-F25-27 (ReportCreditsView) data-testids:
- 'credits-kpis': Pending, Granted, Applied this year, Total.
- 'credits-table', with rows 'credit-row-&lt;credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.
- Row buttons:
  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.
  - 'credit-open-report': maintainer and administrator.
- Dialogs:
  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.
  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.
- States:
  - 'credits-loading': aria-busy="true", placeholders for the headings and the table.
  - 'credits-empty': no credit yet, with a link to /report-a-bug.
  - 'credits-error': role="alert", the D122 title, why, action and reference, and a Retry button 'credits-retry'.
  - 'credits-offline': role="status". The screen reloads when the network is back.
  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.
- A refused credit's reason cell shows the earlier report or what is missing.

S-F25-L18 (ReportCreditsListView) data-testids:
- 'credits-list-kpis': count, needs attention = pending, new this month.
- 'credits-list-facets': company, severity and state, with counts.
- 'credits-list-views': All, Needs attention, Recently changed.
- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-&lt;credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=&lt;id>.
- 'credits-list-count': "n of N results", aria-live="polite".
- 'credits-list-chips': each chip has its remove button.
- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').
- 'credits-list-more': the next page.

Severity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).

### <a id="k16"></a>K16: Report credits router and the administrator role

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K05](#k05), [K14](#k14) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/credits/__init__.py`
- `backend/devops/src/erp_devops/api/v1/credits/report_credits_router.py`
- `backend/devops/src/erp_devops/api/role_guard.py`

**Done when:** `uv run mypy backend/devops/src` and `uv run ruff check backend/devops/src/erp_devops/api` pass, the existing `uv run --package devops pytest backend/devops/tests/api/v1/budgets backend/devops/tests/api/v1/costs -n 2` still pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write `ReportCreditsRouter` in `api/v1/credits/`, a class with a `router` property, as `api/v1/budgets/budgets_router.py` is, and add `ADMINISTRATOR` to `RoleGuard`.

- The router holds no business rule. It reads the query and body, calls `ReportCreditService`, and answers JSON without the owner (Hidden fields of [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md)).
- It limits an administrator to the company of `X-SimpleERP-Company`, because the administrator reads their company's credits ([UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) Permissions).
- Grant, refuse, create and record a disclosure are for the maintainer only (actions of [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md)).
- The domain errors propagate to the problem handler, which K17 wires.

The router and rights tests of K05 (`tests/api/v1/credits/test_report_credits_router.py` and `test_report_credits_rights.py`) pass once K17 has wired the router. In this task, check them by building a small FastAPI application in a scratch session, never in a committed file.

Also: [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md), [BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) and [DevOps design](docs/technical/operations/devops.md). `api/` holds 4 of 5 Python files: add none there, only in `api/v1/credits/`.

Interface (the tests and the code meet on it): erp_devops.api.role_guard.RoleGuard gains `ADMINISTRATOR: ClassVar[str] = "administrator"` and nothing else changes. Its header stays X-SimpleERP-Role, and a missing or unlisted role answers 403.

erp_devops.api.v1.credits.report_credits_router.ReportCreditsRouter(service: ReportCreditService, logger: Optional[Logger] = None).
ClassVars:
- COMPANY_HEADER = "X-SimpleERP-Company"
- READERS = (RoleGuard.MAINTAINER, RoleGuard.ADMINISTRATOR, RoleGuard.OWNER)
- DECIDERS = (RoleGuard.MAINTAINER,)
The property router -> APIRouter(tags=["Report credits"]) has these routes:
- GET /v1/report-credits (READERS). Query: company, severity, state, view, sort, descending, cursor, limit (1..200, default 50). Answers 200 {"items", "next_cursor", "total", "facets", "summary"}, where summary = ReportCreditSummary in JSON. An administrator is limited to the company of COMPANY_HEADER, whatever company is asked, and gets 403 without it.
- GET /v1/report-credits/{credit_id} (READERS): 200 with the credit, without "owner". 404 problem when unknown, or of another company for an administrator.
- POST /v1/report-credits (DECIDERS). The body is a ReportConfirmation in JSON. Answers 201 {"outcome", "earned", "credit" (or null, without owner), "reason", "earlier_report"}. 409 problem when the company claims the fault twice; 422 problem on an invalid body.
- POST /v1/report-credits/{credit_id}/grant (DECIDERS) with body {"reason": str}: 200 with the credit. 409 when not pending or the advisory is not disclosed, 404 when unknown, 422 for a blank reason.
- POST /v1/report-credits/{credit_id}/refuse (DECIDERS) with body {"reason": str}: 200 with the credit, and 409, 404 or 422 as for grant.
- POST /v1/report-credit-advisories/{advisory}/disclosure (DECIDERS) with body {"disclosed_on": "YYYY-MM-DD"}: 200 {"items": [credits]}.
Problems are application/problem+json with exactly the keys action, code, detail, reference, status, title and type, and the code DEVOPS-REQUEST-01.

Wiring:
- AppFactory.build() builds CreditServices(self.config.credits, logger=self.logger), sets application.state.report_credit_service, and includes ReportCreditsRouter(services.report_credit_service, self.logger).router.
- AppFactory.TAGS gains {"name": "Report credits", "description": "The credits earned by confirmed reports (E-F25-18)."}.
- OperationProblemHandler.ANSWERS gains, all with ProblemHandler.REQUEST_CODE:
  - SECreditUnknownError: 404
  - SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditScheduleMissingError, SECreditTransitionError: 409
  - SECreditReasonMissingError: 422
- INVALID_REQUESTS gains SEInvalidReportConfirmationException and SEInvalidReportCreditQueryException (422).
- backend/devops/conf/app.yaml gains:
credits:
  path: data/report_credits.jsonl
  currency: EUR
  schedule: {}
- backend/devops/tests/api/openapi_before.json is written again from AppFactory(DevopsConfig()).build().openapi(), with sorted keys and a two-space indent.

Service, models and config as pinned by K01, K02 and K04.

### <a id="k17"></a>K17: Wiring: app factory, problem codes, conf/app.yaml and the OpenAPI snapshot

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K05](#k05), [K09](#k09), [K16](#k16) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py`
- `backend/devops/conf/app.yaml`
- `backend/devops/tests/api/openapi_before.json`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes (credits, conf, openapi and every existing test), `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Wire the report credits into the devops application as the interface pins:
- `AppFactory.build()` builds `CreditServices` from `self.config.credits`, sets `application.state.report_credit_service`, and includes the router of `ReportCreditsRouter`. Add the tag `Report credits` to `TAGS`, and update the router count in the INFO log.
- Add the credit errors to `OperationProblemHandler.ANSWERS`, and the two model bases to `INVALID_REQUESTS`.
- Write out the `credits` section with every default in `backend/devops/conf/app.yaml`, keeping the schedule empty: the TICKET.md assumption says the maintainers publish the amounts and the ticket fixes none ([BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) Configurable).
- Write `backend/devops/tests/api/openapi_before.json` again from the built application (sorted keys, two-space indent), so that `tests/api/test_openapi.py` passes.

All of K05's tests must pass: `tests/api/v1/credits/` and `tests/conf/credits/`.

Also: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md), [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md), [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md) and [DevOps design](docs/technical/operations/devops.md).

Interface (the tests and the code meet on it): erp_devops.api.role_guard.RoleGuard gains `ADMINISTRATOR: ClassVar[str] = "administrator"` and nothing else changes. Its header stays X-SimpleERP-Role, and a missing or unlisted role answers 403.

erp_devops.api.v1.credits.report_credits_router.ReportCreditsRouter(service: ReportCreditService, logger: Optional[Logger] = None).
ClassVars:
- COMPANY_HEADER = "X-SimpleERP-Company"
- READERS = (RoleGuard.MAINTAINER, RoleGuard.ADMINISTRATOR, RoleGuard.OWNER)
- DECIDERS = (RoleGuard.MAINTAINER,)
The property router -> APIRouter(tags=["Report credits"]) has these routes:
- GET /v1/report-credits (READERS). Query: company, severity, state, view, sort, descending, cursor, limit (1..200, default 50). Answers 200 {"items", "next_cursor", "total", "facets", "summary"}, where summary = ReportCreditSummary in JSON. An administrator is limited to the company of COMPANY_HEADER, whatever company is asked, and gets 403 without it.
- GET /v1/report-credits/{credit_id} (READERS): 200 with the credit, without "owner". 404 problem when unknown, or of another company for an administrator.
- POST /v1/report-credits (DECIDERS). The body is a ReportConfirmation in JSON. Answers 201 {"outcome", "earned", "credit" (or null, without owner), "reason", "earlier_report"}. 409 problem when the company claims the fault twice; 422 problem on an invalid body.
- POST /v1/report-credits/{credit_id}/grant (DECIDERS) with body {"reason": str}: 200 with the credit. 409 when not pending or the advisory is not disclosed, 404 when unknown, 422 for a blank reason.
- POST /v1/report-credits/{credit_id}/refuse (DECIDERS) with body {"reason": str}: 200 with the credit, and 409, 404 or 422 as for grant.
- POST /v1/report-credit-advisories/{advisory}/disclosure (DECIDERS) with body {"disclosed_on": "YYYY-MM-DD"}: 200 {"items": [credits]}.
Problems are application/problem+json with exactly the keys action, code, detail, reference, status, title and type, and the code DEVOPS-REQUEST-01.

Wiring:
- AppFactory.build() builds CreditServices(self.config.credits, logger=self.logger), sets application.state.report_credit_service, and includes ReportCreditsRouter(services.report_credit_service, self.logger).router.
- AppFactory.TAGS gains {"name": "Report credits", "description": "The credits earned by confirmed reports (E-F25-18)."}.
- OperationProblemHandler.ANSWERS gains, all with ProblemHandler.REQUEST_CODE:
  - SECreditUnknownError: 404
  - SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditScheduleMissingError, SECreditTransitionError: 409
  - SECreditReasonMissingError: 422
- INVALID_REQUESTS gains SEInvalidReportConfirmationException and SEInvalidReportCreditQueryException (422).
- backend/devops/conf/app.yaml gains:
credits:
  path: data/report_credits.jsonl
  currency: EUR
  schedule: {}
- backend/devops/tests/api/openapi_before.json is written again from AppFactory(DevopsConfig()).build().openapi(), with sorted keys and a two-space indent.

Service, models and config as pinned by K01, K02 and K04.

### <a id="k18"></a>K18: README of the devops service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 7 | [K17](#k17) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

Update `backend/devops/README.md` with the report credits (TKT-29, the `readme` skill), keeping the shape of the root README.
- Business logic: credits only for confirmed first reports of a fault, none for duplicates, reports that cannot be reproduced or second claims, and the earlier timestamp wins ([BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md), [BR-F25-03](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md)). The amount comes from the published schedule by triage severity ([BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md)). A vulnerability report waits for its advisory's disclosure ([BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md)). Say why a company needs this ([UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md), [D544](docs/specs/06-decisions/f25-devops-agents/d544-benchmark-gaps-f25-devops-agents.md)).
- How it works: link each step to its file (models/credits, storage/credits, service/credits, api/v1/credits, the `credits` section of conf/app.yaml), and extend the Mermaid diagram with the credit lifecycle of [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md).
- Configuration: the `credits` section.
- Structure: the tree.
- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.

Do not touch `backend/README.md` (a container redrawn by `ticket_tree.py integrate`) or `frontend/devops/README.md` (held by T1.32). Also: [D438](docs/specs/06-decisions/technical/d438-repository-layout.md) and [repository layout](docs/technical/architecture/repository-layout.md).

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the report credit models and enums",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/credits/test_enums.py",
      "backend/devops/tests/models/credits/test_report_credit.py",
      "backend/devops/tests/models/credits/test_report_credit_event.py",
      "backend/devops/tests/models/credits/test_report_confirmation.py",
      "backend/devops/tests/models/credits/test_credit_decision.py",
      "backend/devops/tests/models/credits/reads/test_report_credit_query.py",
      "backend/devops/tests/models/credits/reads/test_report_credit_summary.py"
    ],
    "brief": "Write the tests first, before any code exists, for the Pydantic models of the report credit in the closed devops service (package `erp_devops`, uv package `devops`). The models follow the style of `backend/devops/src/erp_devops/models/budgets/` and `models/vulnerabilities/vulnerability_case.py`; read those first. Each field has a `validate_<field>` before-validator that raises its own `SE<Model>Invalid<Field>`, and every model uses `extra=\"forbid\"`. The interface below is fixed: test exactly these names.\n\nSpecifications: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) gives the fields, the lifecycle Pending, Granted, Refused, Applied and Withdrawn, and the bill as a month. [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) and [BR-F25-03](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md) give the outcomes confirmed, duplicate and not reproduced. Under [BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), a credit with an advisory is never Granted before its disclosure. Under [BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), the severity is the triage's `Severity`. [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) gives the views, sort columns, KPI strip and the 50-row page. [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md) also apply.\n\nEach model gets the six tests of AGENT.md 'Tests': `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values` (parametrised, with the specific exception, booleans refused where a number is expected, blank strings refused), `test_rejects_unknown_keys` and `test_round_trip`. Add one test per cross-field rule, and a `TestEnums` in `test_enums.py` that checks every member and value. Use one `Test<Subject>` class per file, no `__init__.py`, no mocks, and no `|` in types. Tests that need an aware datetime use `datetime(2026, 12, 1, tzinfo=UTC)`.\n\nInterface (the tests and the code meet on it): Package erp_devops.models.credits (backend/devops/src/erp_devops/models/credits/). Severity is erp_devops.models.triage.enums.Severity (CRITICAL=\"critical\", HIGH=\"high\", NORMAL=\"normal\", LOW=\"low\"), reused, never redefined.\n\nenums.py (StrEnum, @unique, classes sorted by name):\n- CreditOutcome: CONFIRMED=\"confirmed\", DUPLICATE=\"duplicate\", NOT_REPRODUCED=\"not_reproduced\"\n- ReportCreditEventKind: ADVISORY_DISCLOSED=\"advisory_disclosed\", APPLIED=\"applied\", CREATED=\"created\", GRANTED=\"granted\", REFUSED=\"refused\", WITHDRAWN=\"withdrawn\"\n- ReportCreditSortField: AMOUNT=\"amount\", BILL=\"bill\", COMPANY=\"company\", REPORT=\"report\", SEVERITY=\"severity\", STATE=\"state\"\n- ReportCreditState: APPLIED=\"applied\", GRANTED=\"granted\", PENDING=\"pending\", REFUSED=\"refused\", WITHDRAWN=\"withdrawn\"\n- ReportCreditView: ALL=\"all\", NEEDS_ATTENTION=\"needs_attention\", RECENTLY_CHANGED=\"recently_changed\"\n\nreport_credit_event.py: class ReportCreditEvent(BaseModel), model_config = ConfigDict(extra=\"forbid\", frozen=True). Fields:\n- kind: ReportCreditEventKind\n- actor: str (stripped, not empty)\n- at: datetime (timezone-aware, a naive one is refused)\n- amount: Optional[Decimal] = None (>= 0)\n- severity: Optional[Severity] = None\n- bill: Optional[str] = None (YYYY-MM)\n- reason: Optional[str] = None (stripped, not empty when given)\n\nreport_credit.py: class ReportCredit(BaseModel), model_config = ConfigDict(extra=\"forbid\"). ClassVars: BILL_PATTERN = r\"^\\d{4}-(0[1-9]|1[0-2])$\", CURRENCY_PATTERN = r\"^[A-Z]{3}$\", REPORT_MIN = 1, AMOUNT_PLACES = Decimal(\"0.01\"). Fields:\n- credit_id: str (stripped, not empty)\n- report: int (>= REPORT_MIN, bool refused)\n- fault: int (>= REPORT_MIN; the issue of the fault, equal to report for a first report)\n- company: str (stripped, not empty)\n- severity: Severity\n- amount: Decimal (>= 0, quantised to AMOUNT_PLACES, bool refused)\n- currency: str = \"EUR\" (CURRENCY_PATTERN)\n- reason: str (stripped, not empty)\n- bill: Optional[str] = None (BILL_PATTERN)\n- state: ReportCreditState = ReportCreditState.PENDING\n- owner: str (stripped, not empty; personal data)\n- advisory: Optional[str] = None (stripped, not empty when given)\n- advisory_disclosed: Optional[date] = None (date or YYYY-MM-DD)\n- reported_at: datetime (aware)\n- updated_at: datetime (aware)\n- events: List[ReportCreditEvent] = []\nmodel_validator(mode=\"after\") rules:\n- state APPLIED without bill: SEReportCreditAppliedWithoutBill\n- advisory_disclosed set without advisory: SEReportCreditDisclosedWithoutAdvisory\n- state GRANTED or APPLIED with an advisory and no advisory_disclosed: SEReportCreditGrantedBeforeDisclosure\n\nreport_confirmation.py: class ReportConfirmation(BaseModel), extra=\"forbid\". Fields:\n- report: int (>= 1)\n- fault: int (>= 1)\n- company: str\n- owner: str\n- severity: Severity\n- reported_at: datetime (aware)\n- outcome: CreditOutcome = CONFIRMED\n- duplicate_of: Optional[int] = None (>= 1)\n- missing: Optional[str] = None (what is missing to reproduce)\n- advisory: Optional[str] = None\nAfter rules:\n- DUPLICATE without duplicate_of: SEReportConfirmationDuplicateWithoutEarlier\n- duplicate_of == report: SEReportConfirmationDuplicateOfItself\n- NOT_REPRODUCED without missing: SEReportConfirmationNotReproducedWithoutMissing\n\ncredit_decision.py: class CreditDecision(BaseModel), extra=\"forbid\", frozen=True. Fields:\n- outcome: CreditOutcome\n- earned: bool\n- credit: Optional[ReportCredit] = None\n- reason: str (not empty)\n- earlier_report: Optional[int] = None (>= 1)\nAfter rule: earned without a credit, or a credit while not earned: SECreditDecisionEarnedMismatch.\n\nPackage erp_devops.models.credits.reads:\n- report_credit_query.py: class ReportCreditQuery(BaseModel), extra=\"forbid\". ClassVars: LIMIT_MIN = 1, LIMIT_MAX = 200, LIMIT_DEFAULT = 50. Fields:\n  - company: Optional[str] = None\n  - severity: Optional[Severity] = None\n  - state: Optional[ReportCreditState] = None\n  - view: ReportCreditView = ALL\n  - sort: ReportCreditSortField = REPORT\n  - descending: bool = False\n  - cursor: Optional[str] = None (digits only: the offset of the page)\n  - limit: int = 50 (in [LIMIT_MIN, LIMIT_MAX], bool refused)\n- report_credit_summary.py: class ReportCreditSummary(BaseModel), extra=\"forbid\", frozen=True. Fields:\n  - count, pending, granted, applied_this_year, new_this_month: int = 0 (>= 0, bool refused)\n  - total_amount: Decimal = Decimal(\"0.00\") (>= 0)\n  - currency: str = \"EUR\"\n\nExceptions. Each base subclasses Exception and opens its grouped file. Each field has its own SE<Model>Invalid<Field>, with the field in CamelCase: SEReportCreditInvalidCreditId, SEReportCreditInvalidAdvisoryDisclosed, SEReportCreditEventInvalidAt, SEReportConfirmationInvalidDuplicateOf, SECreditDecisionInvalidEarlierReport, SEReportCreditQueryInvalidLimit, SEReportCreditSummaryInvalidTotalAmount and so on.\n- erp_devops.models.credits.exceptions:\n  - report_credit_exceptions.py: SEInvalidReportCreditException, then SEReportCreditAppliedWithoutBill, SEReportCreditDisclosedWithoutAdvisory, SEReportCreditGrantedBeforeDisclosure and the field exceptions\n  - report_credit_event_exceptions.py: SEInvalidReportCreditEventException and its field exceptions\n  - report_confirmation_exceptions.py: SEInvalidReportConfirmationException, SEReportConfirmationDuplicateOfItself, SEReportConfirmationDuplicateWithoutEarlier, SEReportConfirmationNotReproducedWithoutMissing and the field exceptions\n  - credit_decision_exceptions.py: SEInvalidCreditDecisionException, SECreditDecisionEarnedMismatch and the field exceptions\n- erp_devops.models.credits.reads.exceptions:\n  - report_credit_query_exceptions.py: SEInvalidReportCreditQueryException and its field exceptions\n  - report_credit_summary_exceptions.py: SEInvalidReportCreditSummaryException and its field exceptions\nEach exceptions/__init__.py re-exports through a sorted __all__. Tests import from the package, for example `from erp_devops.models.credits.exceptions import SEReportCreditInvalidAmount`.",
    "done_when": "`uv run ruff check backend/devops/tests/models/credits` and `uv run ruff format --check backend/devops/tests/models/credits` pass, and `uv run --package devops pytest backend/devops/tests/models/credits -n 2` fails only with ModuleNotFoundError or ImportError of `erp_devops.models.credits`.",
    "interface": "Package erp_devops.models.credits (backend/devops/src/erp_devops/models/credits/). Severity is erp_devops.models.triage.enums.Severity (CRITICAL=\"critical\", HIGH=\"high\", NORMAL=\"normal\", LOW=\"low\"), reused, never redefined.\n\nenums.py (StrEnum, @unique, classes sorted by name):\n- CreditOutcome: CONFIRMED=\"confirmed\", DUPLICATE=\"duplicate\", NOT_REPRODUCED=\"not_reproduced\"\n- ReportCreditEventKind: ADVISORY_DISCLOSED=\"advisory_disclosed\", APPLIED=\"applied\", CREATED=\"created\", GRANTED=\"granted\", REFUSED=\"refused\", WITHDRAWN=\"withdrawn\"\n- ReportCreditSortField: AMOUNT=\"amount\", BILL=\"bill\", COMPANY=\"company\", REPORT=\"report\", SEVERITY=\"severity\", STATE=\"state\"\n- ReportCreditState: APPLIED=\"applied\", GRANTED=\"granted\", PENDING=\"pending\", REFUSED=\"refused\", WITHDRAWN=\"withdrawn\"\n- ReportCreditView: ALL=\"all\", NEEDS_ATTENTION=\"needs_attention\", RECENTLY_CHANGED=\"recently_changed\"\n\nreport_credit_event.py: class ReportCreditEvent(BaseModel), model_config = ConfigDict(extra=\"forbid\", frozen=True). Fields:\n- kind: ReportCreditEventKind\n- actor: str (stripped, not empty)\n- at: datetime (timezone-aware, a naive one is refused)\n- amount: Optional[Decimal] = None (>= 0)\n- severity: Optional[Severity] = None\n- bill: Optional[str] = None (YYYY-MM)\n- reason: Optional[str] = None (stripped, not empty when given)\n\nreport_credit.py: class ReportCredit(BaseModel), model_config = ConfigDict(extra=\"forbid\"). ClassVars: BILL_PATTERN = r\"^\\d{4}-(0[1-9]|1[0-2])$\", CURRENCY_PATTERN = r\"^[A-Z]{3}$\", REPORT_MIN = 1, AMOUNT_PLACES = Decimal(\"0.01\"). Fields:\n- credit_id: str (stripped, not empty)\n- report: int (>= REPORT_MIN, bool refused)\n- fault: int (>= REPORT_MIN; the issue of the fault, equal to report for a first report)\n- company: str (stripped, not empty)\n- severity: Severity\n- amount: Decimal (>= 0, quantised to AMOUNT_PLACES, bool refused)\n- currency: str = \"EUR\" (CURRENCY_PATTERN)\n- reason: str (stripped, not empty)\n- bill: Optional[str] = None (BILL_PATTERN)\n- state: ReportCreditState = ReportCreditState.PENDING\n- owner: str (stripped, not empty; personal data)\n- advisory: Optional[str] = None (stripped, not empty when given)\n- advisory_disclosed: Optional[date] = None (date or YYYY-MM-DD)\n- reported_at: datetime (aware)\n- updated_at: datetime (aware)\n- events: List[ReportCreditEvent] = []\nmodel_validator(mode=\"after\") rules:\n- state APPLIED without bill: SEReportCreditAppliedWithoutBill\n- advisory_disclosed set without advisory: SEReportCreditDisclosedWithoutAdvisory\n- state GRANTED or APPLIED with an advisory and no advisory_disclosed: SEReportCreditGrantedBeforeDisclosure\n\nreport_confirmation.py: class ReportConfirmation(BaseModel), extra=\"forbid\". Fields:\n- report: int (>= 1)\n- fault: int (>= 1)\n- company: str\n- owner: str\n- severity: Severity\n- reported_at: datetime (aware)\n- outcome: CreditOutcome = CONFIRMED\n- duplicate_of: Optional[int] = None (>= 1)\n- missing: Optional[str] = None (what is missing to reproduce)\n- advisory: Optional[str] = None\nAfter rules:\n- DUPLICATE without duplicate_of: SEReportConfirmationDuplicateWithoutEarlier\n- duplicate_of == report: SEReportConfirmationDuplicateOfItself\n- NOT_REPRODUCED without missing: SEReportConfirmationNotReproducedWithoutMissing\n\ncredit_decision.py: class CreditDecision(BaseModel), extra=\"forbid\", frozen=True. Fields:\n- outcome: CreditOutcome\n- earned: bool\n- credit: Optional[ReportCredit] = None\n- reason: str (not empty)\n- earlier_report: Optional[int] = None (>= 1)\nAfter rule: earned without a credit, or a credit while not earned: SECreditDecisionEarnedMismatch.\n\nPackage erp_devops.models.credits.reads:\n- report_credit_query.py: class ReportCreditQuery(BaseModel), extra=\"forbid\". ClassVars: LIMIT_MIN = 1, LIMIT_MAX = 200, LIMIT_DEFAULT = 50. Fields:\n  - company: Optional[str] = None\n  - severity: Optional[Severity] = None\n  - state: Optional[ReportCreditState] = None\n  - view: ReportCreditView = ALL\n  - sort: ReportCreditSortField = REPORT\n  - descending: bool = False\n  - cursor: Optional[str] = None (digits only: the offset of the page)\n  - limit: int = 50 (in [LIMIT_MIN, LIMIT_MAX], bool refused)\n- report_credit_summary.py: class ReportCreditSummary(BaseModel), extra=\"forbid\", frozen=True. Fields:\n  - count, pending, granted, applied_this_year, new_this_month: int = 0 (>= 0, bool refused)\n  - total_amount: Decimal = Decimal(\"0.00\") (>= 0)\n  - currency: str = \"EUR\"\n\nExceptions. Each base subclasses Exception and opens its grouped file. Each field has its own SE<Model>Invalid<Field>, with the field in CamelCase: SEReportCreditInvalidCreditId, SEReportCreditInvalidAdvisoryDisclosed, SEReportCreditEventInvalidAt, SEReportConfirmationInvalidDuplicateOf, SECreditDecisionInvalidEarlierReport, SEReportCreditQueryInvalidLimit, SEReportCreditSummaryInvalidTotalAmount and so on.\n- erp_devops.models.credits.exceptions:\n  - report_credit_exceptions.py: SEInvalidReportCreditException, then SEReportCreditAppliedWithoutBill, SEReportCreditDisclosedWithoutAdvisory, SEReportCreditGrantedBeforeDisclosure and the field exceptions\n  - report_credit_event_exceptions.py: SEInvalidReportCreditEventException and its field exceptions\n  - report_confirmation_exceptions.py: SEInvalidReportConfirmationException, SEReportConfirmationDuplicateOfItself, SEReportConfirmationDuplicateWithoutEarlier, SEReportConfirmationNotReproducedWithoutMissing and the field exceptions\n  - credit_decision_exceptions.py: SEInvalidCreditDecisionException, SECreditDecisionEarnedMismatch and the field exceptions\n- erp_devops.models.credits.reads.exceptions:\n  - report_credit_query_exceptions.py: SEInvalidReportCreditQueryException and its field exceptions\n  - report_credit_summary_exceptions.py: SEInvalidReportCreditSummaryException and its field exceptions\nEach exceptions/__init__.py re-exports through a sorted __all__. Tests import from the package, for example `from erp_devops.models.credits.exceptions import SEReportCreditInvalidAmount`.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the credits configuration section",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/config/credits/test_credits_config.py",
      "backend/devops/tests/models/config/test_devops_config_credits.py",
      "backend/devops/tests/models/devops_configs/test_devops_config.py"
    ],
    "brief": "Write the tests first for the configuration section of the report credits in the devops service. The section holds the published schedule of amounts by severity, which the maintainers configure: see the Configurable section of [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md). It also holds the currency and the file of the credits. The TICKET.md assumption says the ticket fixes no amount, so the default schedule is empty. Read `backend/devops/src/erp_devops/models/budgets_configs/budgets_config.py` and its tests in `backend/devops/tests/models/config/budgets/` first, and follow them.\n\n- `test_credits_config.py`: one `TestCreditsConfig` class with the six tests of AGENT.md 'Tests'. Bad values include a negative amount, a boolean amount, an amount with three decimals, an unknown severity key, a currency `eur` and a blank path. Also test that `validate_default=True` holds.\n- `test_devops_config_credits.py`: one `TestDevopsConfigCredits` class. `DevopsConfig().credits == CreditsConfig()`. A `credits` mapping round-trips. `None` becomes the default. A non-mapping value raises `SEDevopsConfigInvalidCredits`.\n- `test_devops_config.py`: this test already exists. Only add `\"credits\"` to the expected set of sections in `test_the_sections_are_the_intake_and_the_github_app`, and change nothing else.\n\nOther specifications: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) (amount with currency, from the published schedule), [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) (the precondition: the schedule is published), [BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md) (the severities) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). Write no `|` in types and use no mocks.\n\nInterface (the tests and the code meet on it): erp_devops.models.config.credits.credits_config.CreditsConfig(BaseModel), model_config = ConfigDict(extra=\"forbid\", validate_default=True). ClassVars: CURRENCY_PATTERN = r\"^[A-Z]{3}$\", AMOUNT_PLACES = Decimal(\"0.01\"). Fields:\n- path: str = \"data/report_credits.jsonl\" (stripped, not empty): the append-only file of the credits\n- currency: str = \"EUR\" (CURRENCY_PATTERN)\n- schedule: Dict[Severity, Decimal] = {} (keys are erp_devops.models.triage.enums.Severity values; amounts >= 0 with at most two decimals; booleans refused; None becomes {})\n\nExceptions in erp_devops.models.config.credits.exceptions (credits_config_exceptions.py, re-exported by a sorted __all__): SEInvalidCreditsConfigException(Exception), SECreditsConfigInvalidCurrency, SECreditsConfigInvalidPath, SECreditsConfigInvalidSchedule.\n\nerp_devops.models.config.devops_config.DevopsConfig gains the field `credits: CreditsConfig = Field(default_factory=CreditsConfig, description=\"The settings of the report credits.\")`. Its validator validate_credits (mode=\"before\") turns None into the default and raises SEDevopsConfigInvalidCredits when the value is neither a mapping nor a CreditsConfig. SEDevopsConfigInvalidCredits(SEInvalidDevopsConfigException) is new in erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the three files, and `uv run --package devops pytest backend/devops/tests/models/config/credits backend/devops/tests/models/config/test_devops_config_credits.py backend/devops/tests/models/devops_configs/test_devops_config.py -n 2` fails only because `erp_devops.models.config.credits` or the `credits` field does not exist yet.",
    "interface": "erp_devops.models.config.credits.credits_config.CreditsConfig(BaseModel), model_config = ConfigDict(extra=\"forbid\", validate_default=True). ClassVars: CURRENCY_PATTERN = r\"^[A-Z]{3}$\", AMOUNT_PLACES = Decimal(\"0.01\"). Fields:\n- path: str = \"data/report_credits.jsonl\" (stripped, not empty): the append-only file of the credits\n- currency: str = \"EUR\" (CURRENCY_PATTERN)\n- schedule: Dict[Severity, Decimal] = {} (keys are erp_devops.models.triage.enums.Severity values; amounts >= 0 with at most two decimals; booleans refused; None becomes {})\n\nExceptions in erp_devops.models.config.credits.exceptions (credits_config_exceptions.py, re-exported by a sorted __all__): SEInvalidCreditsConfigException(Exception), SECreditsConfigInvalidCurrency, SECreditsConfigInvalidPath, SECreditsConfigInvalidSchedule.\n\nerp_devops.models.config.devops_config.DevopsConfig gains the field `credits: CreditsConfig = Field(default_factory=CreditsConfig, description=\"The settings of the report credits.\")`. Its validator validate_credits (mode=\"before\") turns None into the default and raises SEDevopsConfigInvalidCredits when the value is neither a mapping nor a CreditsConfig. SEDevopsConfigInvalidCredits(SEInvalidDevopsConfigException) is new in erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the report credit repository",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/credits/test_report_credit_repository.py",
      "backend/devops/tests/storage/credits/test_report_credit_repository_performance.py",
      "backend/devops/tests/storage/credits/helpers.py",
      "backend/devops/tests/storage/credits/conftest.py"
    ],
    "brief": "Write the tests first for the storage of the report credits. The repository is a `JsonLinesRepository` (see `backend/devops/src/erp_devops/storage/json_lines/json_lines.py` and `storage/budgets/budget_notice_repository.py`, which is the closest model; read them first). It keeps each version of a credit as one JSON line, and the latest line of a `credit_id` wins.\n\nTests, on a real file under pytest's `tmp_path`, with no mocks:\n- create then read.\n- Creating an existing id raises `SECreditRecordExistsError`.\n- update appends a version, and read gives the latest.\n- Updating an unknown id raises `SECreditRecordNotFoundError`, and an id mismatch raises `SECreditRecordMismatchError`.\n- delete raises `SEOperationNotSupportedError`: credits are kept 10 years, as Retention in [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) says.\n- list filters by company, severity and state, and None matches all. list returns only the latest version of each credit.\n- for_fault and for_advisory return the latest versions only.\n- A line that does not validate raises `SECreditRecordUnreadableError`.\n- A missing file reads as empty.\n\n`test_report_credit_repository_performance.py`: with 10,000 credits written straight to the file by a helper, `list(ReportCreditQuery())` returns within 1 second. This follows [performance](docs/specs/05-non-functional/performance.md): lists are paged on the server and their first page shows within 1 s. It also follows the non-functional note of [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md): 2 s for 10,000 records.\n\nPut a builder `a_credit(credit_id: str = \"c-1\", **changes) -> ReportCredit` in `helpers.py`, and the `repository` fixture in `conftest.py`; import them by their full path. The indexes of E-F25-18 are company, severity, state and bill. Other specifications: [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). Use one `Test<Subject>` class per file and no `|` in types.\n\nInterface (the tests and the code meet on it): Models from erp_devops.models.credits: ReportCredit, ReportCreditState, Severity (erp_devops.models.triage.enums), and ReportCreditQuery (erp_devops.models.credits.reads.report_credit_query), as pinned by K01.\n\nerp_devops.storage.credits.report_credit_repository.ReportCreditRepository(JsonLinesRepository[ReportCredit, str, ReportCredit, ReportCredit, ReportCreditQuery]). The constructor is inherited: __init__(self, path: Path, logger: Optional[Logger] = None). Methods, all async:\n- create(payload: ReportCredit) -> ReportCredit: appends the credit. Raises SECreditRecordExistsError when its credit_id is stored already.\n- read(key: str) -> Optional[ReportCredit]: the latest stored version, or None.\n- update(key: str, change: ReportCredit) -> ReportCredit: appends change as the new version. Raises SECreditRecordNotFoundError when key is unknown, and SECreditRecordMismatchError when change.credit_id != key.\n- delete(key: str) -> None: always raises SEOperationNotSupportedError (erp_devops.models.exceptions).\n- list(query: ReportCreditQuery) -> List[ReportCredit]: the latest version of every credit matching query.company, query.severity and query.state (None matches all), in first-stored order. It ignores view, sort, cursor and limit, because the service sorts and pages.\n- for_fault(fault: int) -> List[ReportCredit]: the latest versions of the credits of that fault.\n- for_advisory(advisory: str) -> List[ReportCredit]: the latest versions of the credits of that advisory.\n\nErrors in erp_devops.storage.credits.exceptions (credit_storage_errors.py, re-exported by a sorted __all__): SECreditStorageError(Exception), SECreditRecordExistsError, SECreditRecordMismatchError, SECreditRecordNotFoundError, SECreditRecordUnreadableError (a stored line that does not validate). File failures stay SEJsonLinesFileUnreadableError and SEJsonLinesFileUnwritableError of erp_devops.storage.exceptions.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed files, and `uv run --package devops pytest backend/devops/tests/storage/credits -n 2` fails only with ModuleNotFoundError or ImportError of `erp_devops.storage.credits` or `erp_devops.models.credits`.",
    "interface": "Models from erp_devops.models.credits: ReportCredit, ReportCreditState, Severity (erp_devops.models.triage.enums), and ReportCreditQuery (erp_devops.models.credits.reads.report_credit_query), as pinned by K01.\n\nerp_devops.storage.credits.report_credit_repository.ReportCreditRepository(JsonLinesRepository[ReportCredit, str, ReportCredit, ReportCredit, ReportCreditQuery]). The constructor is inherited: __init__(self, path: Path, logger: Optional[Logger] = None). Methods, all async:\n- create(payload: ReportCredit) -> ReportCredit: appends the credit. Raises SECreditRecordExistsError when its credit_id is stored already.\n- read(key: str) -> Optional[ReportCredit]: the latest stored version, or None.\n- update(key: str, change: ReportCredit) -> ReportCredit: appends change as the new version. Raises SECreditRecordNotFoundError when key is unknown, and SECreditRecordMismatchError when change.credit_id != key.\n- delete(key: str) -> None: always raises SEOperationNotSupportedError (erp_devops.models.exceptions).\n- list(query: ReportCreditQuery) -> List[ReportCredit]: the latest version of every credit matching query.company, query.severity and query.state (None matches all), in first-stored order. It ignores view, sort, cursor and limit, because the service sorts and pages.\n- for_fault(fault: int) -> List[ReportCredit]: the latest versions of the credits of that fault.\n- for_advisory(advisory: str) -> List[ReportCredit]: the latest versions of the credits of that advisory.\n\nErrors in erp_devops.storage.credits.exceptions (credit_storage_errors.py, re-exported by a sorted __all__): SECreditStorageError(Exception), SECreditRecordExistsError, SECreditRecordMismatchError, SECreditRecordNotFoundError, SECreditRecordUnreadableError (a stored line that does not validate). File failures stay SEJsonLinesFileUnreadableError and SEJsonLinesFileUnwritableError of erp_devops.storage.exceptions.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the report credit service: decide, grant, refuse, apply, withdraw, disclosure, list",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/credits/report_credit_service/test_decide.py",
      "backend/devops/tests/service/credits/report_credit_service/test_grant_and_refuse.py",
      "backend/devops/tests/service/credits/report_credit_service/test_apply_withdraw_and_disclosure.py",
      "backend/devops/tests/service/credits/report_credit_service/test_list_and_summary.py",
      "backend/devops/tests/service/credits/report_credit_service/helpers.py",
      "backend/devops/tests/service/credits/report_credit_service/conftest.py",
      "backend/devops/tests/service/credits/test_credit_services.py"
    ],
    "brief": "Write the tests first for the business rules of the report credits. Use the real `ReportCreditRepository` on a file in `tmp_path`, a `CreditsConfig` whose schedule is `{critical: 100, high: 50, normal: 25, low: 10}` EUR (test values only), a fixed clock returning `datetime(2026, 12, 15, tzinfo=UTC)`, and no mocks. Read `backend/devops/src/erp_devops/service/triage/triage.py`, a `BaseService` with a clock, and `service/budgets/` first.\n\nThe ticket's acceptance criteria to cover:\n1. A duplicate, a report that cannot be reproduced and a second report of one fault get no credit: each `CreditDecision` has `earned` False and no credit is stored.\n2. A vulnerability report (with an advisory) stays Pending: `grant` raises `SECreditAdvisoryNotDisclosedError`, and the stored credit is still Pending.\n3. When a maintainer grants a confirmed first report, its amount equals the schedule for its triage severity. Also test that a schedule changed between creation and grant gives the new amount.\n4. A duplicate creates no credit, and the decision's `earlier_report` is the `duplicate_of` report.\n5. The same company confirming the same fault twice raises `SECreditClaimedTwiceError`.\n6. After `record_disclosure`, the grant succeeds.\n\nAlso test:\n- The rule that the earlier timestamp earns the credit: a later-confirmed report of another company with an earlier `reported_at` takes the credit, and the Pending one is Refused with amount 0.\n- Refuse needs a reason (`SECreditReasonMissingError`).\n- Every lifecycle transition that [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) does not allow raises `SECreditTransitionError` (parametrised).\n- An unknown id raises `SECreditUnknownError`.\n- A severity missing from the schedule raises `SECreditScheduleMissingError`.\n- Each change appends its event with actor, amount, severity, bill and reason, as Audit in E-F25-18 asks.\n- `update` and `delete` raise `SEOperationNotSupportedError`.\n- list: the views, every sort field in both directions, the cursor paging, the facets counted on the filtered rows, no `owner` key in the items, and a first page of 10,000 credits within 1 second ([performance](docs/specs/05-non-functional/performance.md)).\n- summary: count, pending, granted, applied_this_year, new_this_month and total_amount on the filtered rows.\n- `CreditServices` builds its repository on `config.path` and its service.\n\nDo not assert the wording of reasons, only `earned`, `outcome`, `earlier_report`, states and amounts.\n\nSpecifications: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) (main flow, 2a, 3a, errors 2e, 2f, 3e; criteria), [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) (examples table), [BR-F25-03](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md), [BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [FL-F25-07](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md) (step 3, error E1), [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) and [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) (views, KPI strip, facets).\n\nPut builders such as `a_confirmation(report, fault, company, **changes)` in `helpers.py` and the fixtures (clock, config, repository, service) in `conftest.py`, imported by their full path. Use one `Test<Subject>` class per file and no `|` in types.\n\nInterface (the tests and the code meet on it): Uses K01's models (erp_devops.models.credits: ReportCredit, ReportCreditEvent, ReportConfirmation, CreditDecision, the enums; erp_devops.models.credits.reads: ReportCreditQuery, ReportCreditSummary), K02's CreditsConfig (erp_devops.models.config.credits.credits_config), and K03's ReportCreditRepository(path: Path, logger=None) (erp_devops.storage.credits.report_credit_repository). ListPage is erp_devops.models.reads.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets: Dict[str, Dict[str, int]]).\n\nerp_devops.service.credits.report_credit_service.ReportCreditService(BaseService[ReportCredit, str, ReportConfirmation, NoPayload, ReportCreditQuery]).\nClassVars:\n- ACTOR = \"maintainer\"\n- BILLING_ACTOR = \"billing\"\n- FIRST_REPORT_REASON = \"first confirmed report\"\n__init__(self, repository: ReportCreditRepository, config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None)\n\nSync public method:\n- amount_for(severity: Severity) -> Decimal: the schedule's amount. Raises SECreditScheduleMissingError when the schedule has none for that severity.\n\nAsync public methods:\n- decide(confirmation: ReportConfirmation) -> CreditDecision\n  - DUPLICATE: earned False, earlier_report = duplicate_of, nothing stored.\n  - NOT_REPRODUCED: earned False, reason = missing, nothing stored.\n  - CONFIRMED: let existing = repository.for_fault(fault).\n    - Any credit of the same company: raise SECreditClaimedTwiceError.\n    - A holder in GRANTED or APPLIED, or a PENDING holder with reported_at <= confirmation.reported_at: earned False, earlier_report = holder.report.\n    - A PENDING holder with a later reported_at: that holder is updated to REFUSED with amount 0.00 and a REFUSED event, then the new credit is created.\n    - The new credit: credit_id = uuid4().hex, state PENDING, amount = amount_for(severity), currency = config.currency, reason = FIRST_REPORT_REASON, advisory copied, reported_at from the confirmation, updated_at = now, and one CREATED event (actor ACTOR, amount, severity). The decision has earned True and the credit.\n- create(payload: ReportConfirmation) -> ReportCredit: calls decide, and raises SECreditNotEarnedError when no credit was earned.\n- get(key: str) -> Optional[ReportCredit]\n- update(key: str, change: NoPayload) -> ReportCredit and delete(key: str) -> None: raise SEOperationNotSupportedError.\n- list(query: ReportCreditQuery) -> ListPage\n  - The rows are repository.list(query). The view NEEDS_ATTENTION keeps PENDING only, and RECENTLY_CHANGED sorts by updated_at descending; otherwise the rows sort by query.sort (ties by credit_id), reversed when descending.\n  - The page is offset int(cursor or 0) with query.limit rows. next_cursor is the next offset as a str, or None.\n  - items = credit.model_dump(mode=\"json\", exclude={\"owner\"}). total = all filtered rows. facets = {\"company\": {...}, \"severity\": {...}, \"state\": {...}} counted on all filtered rows.\n- summary(query: ReportCreditQuery) -> ReportCreditSummary: on the same filtered rows (after the view):\n  - count\n  - pending\n  - granted\n  - applied_this_year: APPLIED with a bill in the clock's year\n  - new_this_month: bill equal to the clock's YYYY-MM\n  - total_amount: the sum of the GRANTED and APPLIED amounts\n  - currency = config.currency\n- grant(credit_id: str, reason: str) -> ReportCredit\n  - Raises SECreditUnknownError for an unknown id, SECreditReasonMissingError for a blank reason, and SECreditTransitionError unless the credit is PENDING.\n  - With an advisory and no advisory_disclosed, it raises SECreditAdvisoryNotDisclosedError and stores nothing.\n  - Otherwise: state GRANTED, amount = amount_for(severity), the reason, updated_at = now, and a GRANTED event.\n- refuse(credit_id: str, reason: str) -> ReportCredit: PENDING only, reason required, amount 0.00, a REFUSED event.\n- apply(credit_id: str, bill: str) -> ReportCredit: GRANTED only, bill YYYY-MM, an APPLIED event with actor BILLING_ACTOR.\n- withdraw(credit_id: str, reason: str) -> ReportCredit: GRANTED only, reason required, a WITHDRAWN event.\n- record_disclosure(advisory: str, disclosed_on: date) -> List[ReportCredit]: every PENDING credit of the advisory gets advisory_disclosed and an ADVISORY_DISCLOSED event, and those credits are returned. The others are untouched.\n\nErrors in erp_devops.service.credits.exceptions (credit_errors.py, re-exported by a sorted __all__): SECreditError(Exception), SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditReasonMissingError, SECreditScheduleMissingError, SECreditTransitionError, SECreditUnknownError.\n\nerp_devops.service.credits.credit_services.CreditServices(config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None), with these attributes:\n- config\n- repository: ReportCreditRepository(Path(config.path))\n- report_credit_service: ReportCreditService\n- logger",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed files, and `uv run --package devops pytest backend/devops/tests/service/credits -n 2` fails only with ModuleNotFoundError or ImportError of `erp_devops.service.credits` or the credit models and storage.",
    "interface": "Uses K01's models (erp_devops.models.credits: ReportCredit, ReportCreditEvent, ReportConfirmation, CreditDecision, the enums; erp_devops.models.credits.reads: ReportCreditQuery, ReportCreditSummary), K02's CreditsConfig (erp_devops.models.config.credits.credits_config), and K03's ReportCreditRepository(path: Path, logger=None) (erp_devops.storage.credits.report_credit_repository). ListPage is erp_devops.models.reads.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets: Dict[str, Dict[str, int]]).\n\nerp_devops.service.credits.report_credit_service.ReportCreditService(BaseService[ReportCredit, str, ReportConfirmation, NoPayload, ReportCreditQuery]).\nClassVars:\n- ACTOR = \"maintainer\"\n- BILLING_ACTOR = \"billing\"\n- FIRST_REPORT_REASON = \"first confirmed report\"\n__init__(self, repository: ReportCreditRepository, config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None)\n\nSync public method:\n- amount_for(severity: Severity) -> Decimal: the schedule's amount. Raises SECreditScheduleMissingError when the schedule has none for that severity.\n\nAsync public methods:\n- decide(confirmation: ReportConfirmation) -> CreditDecision\n  - DUPLICATE: earned False, earlier_report = duplicate_of, nothing stored.\n  - NOT_REPRODUCED: earned False, reason = missing, nothing stored.\n  - CONFIRMED: let existing = repository.for_fault(fault).\n    - Any credit of the same company: raise SECreditClaimedTwiceError.\n    - A holder in GRANTED or APPLIED, or a PENDING holder with reported_at <= confirmation.reported_at: earned False, earlier_report = holder.report.\n    - A PENDING holder with a later reported_at: that holder is updated to REFUSED with amount 0.00 and a REFUSED event, then the new credit is created.\n    - The new credit: credit_id = uuid4().hex, state PENDING, amount = amount_for(severity), currency = config.currency, reason = FIRST_REPORT_REASON, advisory copied, reported_at from the confirmation, updated_at = now, and one CREATED event (actor ACTOR, amount, severity). The decision has earned True and the credit.\n- create(payload: ReportConfirmation) -> ReportCredit: calls decide, and raises SECreditNotEarnedError when no credit was earned.\n- get(key: str) -> Optional[ReportCredit]\n- update(key: str, change: NoPayload) -> ReportCredit and delete(key: str) -> None: raise SEOperationNotSupportedError.\n- list(query: ReportCreditQuery) -> ListPage\n  - The rows are repository.list(query). The view NEEDS_ATTENTION keeps PENDING only, and RECENTLY_CHANGED sorts by updated_at descending; otherwise the rows sort by query.sort (ties by credit_id), reversed when descending.\n  - The page is offset int(cursor or 0) with query.limit rows. next_cursor is the next offset as a str, or None.\n  - items = credit.model_dump(mode=\"json\", exclude={\"owner\"}). total = all filtered rows. facets = {\"company\": {...}, \"severity\": {...}, \"state\": {...}} counted on all filtered rows.\n- summary(query: ReportCreditQuery) -> ReportCreditSummary: on the same filtered rows (after the view):\n  - count\n  - pending\n  - granted\n  - applied_this_year: APPLIED with a bill in the clock's year\n  - new_this_month: bill equal to the clock's YYYY-MM\n  - total_amount: the sum of the GRANTED and APPLIED amounts\n  - currency = config.currency\n- grant(credit_id: str, reason: str) -> ReportCredit\n  - Raises SECreditUnknownError for an unknown id, SECreditReasonMissingError for a blank reason, and SECreditTransitionError unless the credit is PENDING.\n  - With an advisory and no advisory_disclosed, it raises SECreditAdvisoryNotDisclosedError and stores nothing.\n  - Otherwise: state GRANTED, amount = amount_for(severity), the reason, updated_at = now, and a GRANTED event.\n- refuse(credit_id: str, reason: str) -> ReportCredit: PENDING only, reason required, amount 0.00, a REFUSED event.\n- apply(credit_id: str, bill: str) -> ReportCredit: GRANTED only, bill YYYY-MM, an APPLIED event with actor BILLING_ACTOR.\n- withdraw(credit_id: str, reason: str) -> ReportCredit: GRANTED only, reason required, a WITHDRAWN event.\n- record_disclosure(advisory: str, disclosed_on: date) -> List[ReportCredit]: every PENDING credit of the advisory gets advisory_disclosed and an ADVISORY_DISCLOSED event, and those credits are returned. The others are untouched.\n\nErrors in erp_devops.service.credits.exceptions (credit_errors.py, re-exported by a sorted __all__): SECreditError(Exception), SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditReasonMissingError, SECreditScheduleMissingError, SECreditTransitionError, SECreditUnknownError.\n\nerp_devops.service.credits.credit_services.CreditServices(config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None), with these attributes:\n- config\n- repository: ReportCreditRepository(Path(config.path))\n- report_credit_service: ReportCreditService\n- logger",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of the report credits HTTP API, its rights, its wiring and app.yaml",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/credits/test_report_credits_router.py",
      "backend/devops/tests/api/v1/credits/test_report_credits_rights.py",
      "backend/devops/tests/api/v1/credits/test_report_credits_wiring.py",
      "backend/devops/tests/api/v1/credits/helpers.py",
      "backend/devops/tests/api/v1/credits/conftest.py",
      "backend/devops/tests/conf/credits/test_credits_conf.py"
    ],
    "brief": "Write the tests first for the report credits API of the devops service. Go through `AppFactory(DevopsConfig(...)).build()` and FastAPI's `TestClient`, as `backend/devops/tests/api/v1/costs/helpers.py` and `tests/api/v1/budgets/` do; read them first. `helpers.py` has `build_client(folder, schedule)`, with the store and `credits.path` under `tmp_path`, plus `as_role(role, company=None)` and `is_problem(...)`. Create credits through `POST /v1/report-credits` as a maintainer.\n\nRouter tests:\n- The list with filters, views, sort, cursor and limit.\n- The `summary` block.\n- No `owner` key anywhere.\n- GET of one credit, and 404 for an unknown one.\n- POST answers 201 with an earned decision.\n- A duplicate answers earned false with `earlier_report`, and nothing is listed (ticket criteria 1 and 4).\n- The second claim of one company answers 409 (criterion 5).\n- A grant answers the schedule amount (criterion 3).\n- The grant of a credit with an advisory not disclosed answers 409, and the credit stays pending (criteria 2 and 6). After the disclosure endpoint, the grant passes.\n- Refuse with a reason answers 200, and a blank one 422.\n- A transition that is not allowed answers 409.\n- An invalid body answers a 422 problem.\n\nRights tests:\n- Without a role, or with `hosting_engineer`, the API answers 403.\n- `administrator` and `owner` read but cannot grant, refuse, create or record a disclosure (403).\n- An administrator sees only the company of `X-SimpleERP-Company`, even when another company is asked, and gets 403 without that header. GET of another company's credit answers 404 for them.\n\nWiring tests:\n- `app.state.report_credit_service` exists.\n- The OpenAPI document has the tag `Report credits` and the six paths.\n\n`tests/conf/credits/test_credits_conf.py` (`tests/conf` is at 5 of 5 files, hence the sub-folder):\n- `conf/app.yaml` writes out `credits: {path: data/report_credits.jsonl, currency: EUR, schedule: {}}`.\n- `DevopsConfig` loads it equal to `CreditsConfig()`.\n\nSpecifications: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) (permissions: maintainers confirm and grant, the administrator reads their company's credits, the owner of the product reads the totals; API exposure create, read, update, list), [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md) (actions and who), [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) (hidden field owner; each action checked again on the server), [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md), [BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [D544](docs/specs/06-decisions/f25-devops-agents/d544-benchmark-gaps-f25-devops-agents.md) and [DevOps design](docs/technical/operations/devops.md). Use one `Test<Subject>` class per file, no mocks and no `|` in types.\n\nInterface (the tests and the code meet on it): erp_devops.api.role_guard.RoleGuard gains `ADMINISTRATOR: ClassVar[str] = \"administrator\"` and nothing else changes. Its header stays X-SimpleERP-Role, and a missing or unlisted role answers 403.\n\nerp_devops.api.v1.credits.report_credits_router.ReportCreditsRouter(service: ReportCreditService, logger: Optional[Logger] = None).\nClassVars:\n- COMPANY_HEADER = \"X-SimpleERP-Company\"\n- READERS = (RoleGuard.MAINTAINER, RoleGuard.ADMINISTRATOR, RoleGuard.OWNER)\n- DECIDERS = (RoleGuard.MAINTAINER,)\nThe property router -> APIRouter(tags=[\"Report credits\"]) has these routes:\n- GET /v1/report-credits (READERS). Query: company, severity, state, view, sort, descending, cursor, limit (1..200, default 50). Answers 200 {\"items\", \"next_cursor\", \"total\", \"facets\", \"summary\"}, where summary = ReportCreditSummary in JSON. An administrator is limited to the company of COMPANY_HEADER, whatever company is asked, and gets 403 without it.\n- GET /v1/report-credits/{credit_id} (READERS): 200 with the credit, without \"owner\". 404 problem when unknown, or of another company for an administrator.\n- POST /v1/report-credits (DECIDERS). The body is a ReportConfirmation in JSON. Answers 201 {\"outcome\", \"earned\", \"credit\" (or null, without owner), \"reason\", \"earlier_report\"}. 409 problem when the company claims the fault twice; 422 problem on an invalid body.\n- POST /v1/report-credits/{credit_id}/grant (DECIDERS) with body {\"reason\": str}: 200 with the credit. 409 when not pending or the advisory is not disclosed, 404 when unknown, 422 for a blank reason.\n- POST /v1/report-credits/{credit_id}/refuse (DECIDERS) with body {\"reason\": str}: 200 with the credit, and 409, 404 or 422 as for grant.\n- POST /v1/report-credit-advisories/{advisory}/disclosure (DECIDERS) with body {\"disclosed_on\": \"YYYY-MM-DD\"}: 200 {\"items\": [credits]}.\nProblems are application/problem+json with exactly the keys action, code, detail, reference, status, title and type, and the code DEVOPS-REQUEST-01.\n\nWiring:\n- AppFactory.build() builds CreditServices(self.config.credits, logger=self.logger), sets application.state.report_credit_service, and includes ReportCreditsRouter(services.report_credit_service, self.logger).router.\n- AppFactory.TAGS gains {\"name\": \"Report credits\", \"description\": \"The credits earned by confirmed reports (E-F25-18).\"}.\n- OperationProblemHandler.ANSWERS gains, all with ProblemHandler.REQUEST_CODE:\n  - SECreditUnknownError: 404\n  - SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditScheduleMissingError, SECreditTransitionError: 409\n  - SECreditReasonMissingError: 422\n- INVALID_REQUESTS gains SEInvalidReportConfirmationException and SEInvalidReportCreditQueryException (422).\n- backend/devops/conf/app.yaml gains:\ncredits:\n  path: data/report_credits.jsonl\n  currency: EUR\n  schedule: {}\n- backend/devops/tests/api/openapi_before.json is written again from AppFactory(DevopsConfig()).build().openapi(), with sorted keys and a two-space indent.\n\nService, models and config as pinned by K01, K02 and K04.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed files, and `uv run --package devops pytest backend/devops/tests/api/v1/credits backend/devops/tests/conf/credits -n 2` fails only because the credits modules, routes or the `credits` section of `conf/app.yaml` do not exist yet.",
    "interface": "erp_devops.api.role_guard.RoleGuard gains `ADMINISTRATOR: ClassVar[str] = \"administrator\"` and nothing else changes. Its header stays X-SimpleERP-Role, and a missing or unlisted role answers 403.\n\nerp_devops.api.v1.credits.report_credits_router.ReportCreditsRouter(service: ReportCreditService, logger: Optional[Logger] = None).\nClassVars:\n- COMPANY_HEADER = \"X-SimpleERP-Company\"\n- READERS = (RoleGuard.MAINTAINER, RoleGuard.ADMINISTRATOR, RoleGuard.OWNER)\n- DECIDERS = (RoleGuard.MAINTAINER,)\nThe property router -> APIRouter(tags=[\"Report credits\"]) has these routes:\n- GET /v1/report-credits (READERS). Query: company, severity, state, view, sort, descending, cursor, limit (1..200, default 50). Answers 200 {\"items\", \"next_cursor\", \"total\", \"facets\", \"summary\"}, where summary = ReportCreditSummary in JSON. An administrator is limited to the company of COMPANY_HEADER, whatever company is asked, and gets 403 without it.\n- GET /v1/report-credits/{credit_id} (READERS): 200 with the credit, without \"owner\". 404 problem when unknown, or of another company for an administrator.\n- POST /v1/report-credits (DECIDERS). The body is a ReportConfirmation in JSON. Answers 201 {\"outcome\", \"earned\", \"credit\" (or null, without owner), \"reason\", \"earlier_report\"}. 409 problem when the company claims the fault twice; 422 problem on an invalid body.\n- POST /v1/report-credits/{credit_id}/grant (DECIDERS) with body {\"reason\": str}: 200 with the credit. 409 when not pending or the advisory is not disclosed, 404 when unknown, 422 for a blank reason.\n- POST /v1/report-credits/{credit_id}/refuse (DECIDERS) with body {\"reason\": str}: 200 with the credit, and 409, 404 or 422 as for grant.\n- POST /v1/report-credit-advisories/{advisory}/disclosure (DECIDERS) with body {\"disclosed_on\": \"YYYY-MM-DD\"}: 200 {\"items\": [credits]}.\nProblems are application/problem+json with exactly the keys action, code, detail, reference, status, title and type, and the code DEVOPS-REQUEST-01.\n\nWiring:\n- AppFactory.build() builds CreditServices(self.config.credits, logger=self.logger), sets application.state.report_credit_service, and includes ReportCreditsRouter(services.report_credit_service, self.logger).router.\n- AppFactory.TAGS gains {\"name\": \"Report credits\", \"description\": \"The credits earned by confirmed reports (E-F25-18).\"}.\n- OperationProblemHandler.ANSWERS gains, all with ProblemHandler.REQUEST_CODE:\n  - SECreditUnknownError: 404\n  - SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditScheduleMissingError, SECreditTransitionError: 409\n  - SECreditReasonMissingError: 422\n- INVALID_REQUESTS gains SEInvalidReportConfirmationException and SEInvalidReportCreditQueryException (422).\n- backend/devops/conf/app.yaml gains:\ncredits:\n  path: data/report_credits.jsonl\n  currency: EUR\n  schedule: {}\n- backend/devops/tests/api/openapi_before.json is written again from AppFactory(DevopsConfig()).build().openapi(), with sorted keys and a two-space indent.\n\nService, models and config as pinned by K01, K02 and K04.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Playwright tests of S-F25-27 Report credits and S-F25-L18 Report credits list",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/credits/report-credits.e2e.ts",
      "frontend/devops/e2e/credits/report-credits-list.e2e.ts",
      "frontend/devops/e2e/fixtures/reportCreditsApi.ts"
    ],
    "brief": "Write the Playwright tests first for the two screens of the ticket (TKT-21), in `frontend/devops/e2e/credits/`, with the `test` of `e2e/fixtures/test.ts`, which also checks accessibility. Read `e2e/lists/triages.e2e.ts` and `e2e/fixtures/triageListApi.ts` first: the devops API is stood in with `page.route`, including `GET /v1/me` for the roles. Put the stand-in in `e2e/fixtures/reportCreditsApi.ts`: seed credits, record the POSTs, and answer problems in the D122 shape. Do not import from `src/`.\n\n`report-credits.e2e.ts` ([S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md)) needs one test per state of the screen page and of its mock-ups:\n- normal, as the maintainer: report, company, severity (Medium for `normal`), amount with currency, reason, bill, state and the KPI strip; Grant and Refuse with reason are offered on Pending rows.\n- Grant sends the reason and shows the Granted row.\n- Refuse with reason needs a reason, and keeps what was typed when the server fails.\n- normal, as the administrator: the values shown, no Grant or Refuse.\n- empty: no credit yet, with a link to report a bug.\n- loading: placeholders and aria-busy, while the route is held.\n- error: the D122 pattern with Retry. A refused credit shows the earlier report of a duplicate, or what is missing to reproduce.\n- read-only: a final state (Refused, Applied, Withdrawn) shows no action.\n- offline: `context.setOffline(true)` shows that the app is offline, and the screen reloads when the network is back.\n\nThe mock-ups are [empty](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-empty-desktop.html), [loading](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-loading-desktop.html), [read-only](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-read-only-desktop.html) and [offline](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-offline-desktop.html).\n\n`report-credits-list.e2e.ts` ([S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md)) needs one test per state:\n- loading.\n- listed: the first 50 rows, the KPI strip (count, needs attention, new this month) and the facet counts.\n- filtered: chips and the result count.\n- no result, with Clear filters.\n- empty.\n- error, with Retry.\n- Open › goes to the S-F25-27 route with `?credit=<id>`.\n- The owner never shows.\n\nAlso check the 2-second answer of [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) for the first page and the [performance](docs/specs/05-non-functional/performance.md) budget. Use the data-testids and routes of the interface.\n\nInterface (the tests and the code meet on it): Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):\n- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.\n- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=<credit_id> scrolls to that row and focuses it.\nBoth views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).\n\nAPI used, stood in by e2e/fixtures/reportCreditsApi.ts:\n- GET /v1/me\n- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\n- Problems as application/problem+json {type, title, status, detail, code, reference, action}.\nCredit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.\n\nS-F25-27 (ReportCreditsView) data-testids:\n- 'credits-kpis': Pending, Granted, Applied this year, Total.\n- 'credits-table', with rows 'credit-row-<credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.\n- Row buttons:\n  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.\n  - 'credit-open-report': maintainer and administrator.\n- Dialogs:\n  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.\n  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.\n- States:\n  - 'credits-loading': aria-busy=\"true\", placeholders for the headings and the table.\n  - 'credits-empty': no credit yet, with a link to /report-a-bug.\n  - 'credits-error': role=\"alert\", the D122 title, why, action and reference, and a Retry button 'credits-retry'.\n  - 'credits-offline': role=\"status\". The screen reloads when the network is back.\n  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.\n- A refused credit's reason cell shows the earlier report or what is missing.\n\nS-F25-L18 (ReportCreditsListView) data-testids:\n- 'credits-list-kpis': count, needs attention = pending, new this month.\n- 'credits-list-facets': company, severity and state, with counts.\n- 'credits-list-views': All, Needs attention, Recently changed.\n- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-<credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=<id>.\n- 'credits-list-count': \"n of N results\", aria-live=\"polite\".\n- 'credits-list-chips': each chip has its remove button.\n- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').\n- 'credits-list-more': the next page.\n\nSeverity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the new files, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list credits` lists every test of both files.",
    "interface": "Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):\n- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.\n- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=<credit_id> scrolls to that row and focuses it.\nBoth views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).\n\nAPI used, stood in by e2e/fixtures/reportCreditsApi.ts:\n- GET /v1/me\n- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\n- Problems as application/problem+json {type, title, status, detail, code, reference, action}.\nCredit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.\n\nS-F25-27 (ReportCreditsView) data-testids:\n- 'credits-kpis': Pending, Granted, Applied this year, Total.\n- 'credits-table', with rows 'credit-row-<credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.\n- Row buttons:\n  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.\n  - 'credit-open-report': maintainer and administrator.\n- Dialogs:\n  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.\n  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.\n- States:\n  - 'credits-loading': aria-busy=\"true\", placeholders for the headings and the table.\n  - 'credits-empty': no credit yet, with a link to /report-a-bug.\n  - 'credits-error': role=\"alert\", the D122 title, why, action and reference, and a Retry button 'credits-retry'.\n  - 'credits-offline': role=\"status\". The screen reloads when the network is back.\n  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.\n- A refused credit's reason cell shows the earlier report or what is missing.\n\nS-F25-L18 (ReportCreditsListView) data-testids:\n- 'credits-list-kpis': count, needs attention = pending, new this month.\n- 'credits-list-facets': company, severity and state, with counts.\n- 'credits-list-views': All, Needs attention, Recently changed.\n- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-<credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=<id>.\n- 'credits-list-count': \"n of N results\", aria-live=\"polite\".\n- 'credits-list-chips': each chip has its remove button.\n- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').\n- 'credits-list-more': the next page.\n\nSeverity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Vitest tests of the report credits client and store",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/api/credits/reportCreditsClient.test.ts",
      "frontend/devops/tests/api/credits/standInCredits.ts",
      "frontend/devops/tests/stores/reportCredits.test.ts"
    ],
    "brief": "Write the Vitest tests first for the front-end client and the Pinia store of the report credits in `frontend/devops`. Read `tests/api/triagesClient.test.ts`, `tests/api/standInDevops.ts` and `tests/stores/triageList.test.ts` first, and follow them: a real stand-in server or a stand-in client, never a mocking library.\n\nClient tests:\n- `list` builds the query string from the defined fields only.\n- GETs are retried once on a network failure or a 5xx, after which the error follows the error pattern, as BR-F3-32 (retry before an error) asks in [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md).\n- POSTs are never retried.\n- A non-2xx answer gives a `ReportCreditsError` with kind 'problem' and the parsed problem+json, and a rejected fetch gives kind 'network'.\n- `grant` and `refuse` send `{reason}` to their paths.\n\nStore tests:\n- `load` goes from loading to ready or error.\n- `loadMore` appends the next page.\n- `grant` and `refuse` replace the row, and keep the error on failure.\n- `canDecideCredits`, `canGrant` and `isFinalCreditState` follow the actions table of [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md): Grant and Refuse with reason are for the maintainer only, on Pending rows. Refused, Applied and Withdrawn are final under [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md).\n\nAlso: [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) (paged on the server, first 50).\n\nInterface (the tests and the code meet on it): frontend/devops/src/api/credits/reportCreditsTypes.ts exports these types:\n- CreditSeverity = 'critical' | 'high' | 'normal' | 'low'\n- CreditState = 'pending' | 'granted' | 'refused' | 'applied' | 'withdrawn'\n- CreditView = 'all' | 'needs_attention' | 'recently_changed'\n- CreditSort = 'amount' | 'bill' | 'company' | 'report' | 'severity' | 'state'\n- ReportCreditEvent { kind: string; actor: string; at: string; amount: string | null; severity: CreditSeverity | null; bill: string | null; reason: string | null }\n- ReportCredit { credit_id: string; report: number; fault: number; company: string; severity: CreditSeverity; amount: string; currency: string; reason: string; bill: string | null; state: CreditState; advisory: string | null; advisory_disclosed: string | null; reported_at: string; updated_at: string; events: ReportCreditEvent[] }\n- ReportCreditSummary { count: number; pending: number; granted: number; applied_this_year: number; new_this_month: number; total_amount: string; currency: string }\n- ReportCreditPage { items: ReportCredit[]; next_cursor: string | null; total: number; facets: Record<string, Record<string, number>>; summary: ReportCreditSummary }\n- ReportCreditQuery { company?: string; severity?: CreditSeverity; state?: CreditState; view?: CreditView; sort?: CreditSort; descending?: boolean; cursor?: string; limit?: number }\n- ReportCreditsProblem { type: string; title: string; status: number; detail: string; code: string; reference: string; action: string }\n- ReportCreditsClientOptions { baseUrl?: string; fetch?: typeof fetch }\n\nfrontend/devops/src/api/credits/reportCreditsClient.ts exports:\n- class ReportCreditsError extends Error { readonly kind: 'network' | 'problem'; readonly status: number | null; readonly problem: ReportCreditsProblem | null }\n- interface ReportCreditsClient {\n  list(query?: ReportCreditQuery): Promise<ReportCreditPage>\n  get(creditId: string): Promise<ReportCredit>\n  grant(creditId: string, reason: string): Promise<ReportCredit>\n  refuse(creditId: string, reason: string): Promise<ReportCredit>\n  }\n- function createReportCreditsClient(options?: ReportCreditsClientOptions): ReportCreditsClient\nThe base URL defaults to window.location.origin, without a trailing slash. Paths:\n- GET /v1/report-credits?<defined fields; descending as 'true' or 'false'>\n- GET /v1/report-credits/{id}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\nGETs are retried once on a fetch rejection or a status >= 500; POSTs are never retried. A non-2xx answer throws ReportCreditsError('problem'), and a rejection throws ReportCreditsError('network').\n\nfrontend/devops/src/stores/reportCredits.ts exports:\n- type ReportCreditsStatus = 'idle' | 'loading' | 'ready' | 'error'\n- useReportCreditsStore = defineStore('reportCredits', ...) with:\n  - state: { status: ReportCreditsStatus; credits: ReportCredit[]; summary: ReportCreditSummary | null; facets: Record<string, Record<string, number>>; total: number; nextCursor: string | null; query: ReportCreditQuery; error: ReportCreditsError | null }\n  - actions:\n    - setClient(client: ReportCreditsClient): void (the default is createReportCreditsClient())\n    - load(query?: ReportCreditQuery): Promise<void>: replaces the rows, and keeps the query on error\n    - loadMore(): Promise<void>: appends the next page while nextCursor is set\n    - grant(creditId: string, reason: string): Promise<ReportCredit>\n    - refuse(creditId: string, reason: string): Promise<ReportCredit>\n    grant and refuse replace the row, and on failure set error and throw it again.\n- function canDecideCredits(roles: string[]): boolean: true only with 'maintainer'\n- function isFinalCreditState(state: CreditState): boolean: refused, applied and withdrawn\n- function canGrant(credit: ReportCredit, roles: string[]): boolean: maintainer, and the credit is pending",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the new files, and `pnpm --filter ./frontend/devops exec vitest run tests/api/credits tests/stores/reportCredits.test.ts` fails only because `src/api/credits/*` and `src/stores/reportCredits.ts` do not exist yet.",
    "interface": "frontend/devops/src/api/credits/reportCreditsTypes.ts exports these types:\n- CreditSeverity = 'critical' | 'high' | 'normal' | 'low'\n- CreditState = 'pending' | 'granted' | 'refused' | 'applied' | 'withdrawn'\n- CreditView = 'all' | 'needs_attention' | 'recently_changed'\n- CreditSort = 'amount' | 'bill' | 'company' | 'report' | 'severity' | 'state'\n- ReportCreditEvent { kind: string; actor: string; at: string; amount: string | null; severity: CreditSeverity | null; bill: string | null; reason: string | null }\n- ReportCredit { credit_id: string; report: number; fault: number; company: string; severity: CreditSeverity; amount: string; currency: string; reason: string; bill: string | null; state: CreditState; advisory: string | null; advisory_disclosed: string | null; reported_at: string; updated_at: string; events: ReportCreditEvent[] }\n- ReportCreditSummary { count: number; pending: number; granted: number; applied_this_year: number; new_this_month: number; total_amount: string; currency: string }\n- ReportCreditPage { items: ReportCredit[]; next_cursor: string | null; total: number; facets: Record<string, Record<string, number>>; summary: ReportCreditSummary }\n- ReportCreditQuery { company?: string; severity?: CreditSeverity; state?: CreditState; view?: CreditView; sort?: CreditSort; descending?: boolean; cursor?: string; limit?: number }\n- ReportCreditsProblem { type: string; title: string; status: number; detail: string; code: string; reference: string; action: string }\n- ReportCreditsClientOptions { baseUrl?: string; fetch?: typeof fetch }\n\nfrontend/devops/src/api/credits/reportCreditsClient.ts exports:\n- class ReportCreditsError extends Error { readonly kind: 'network' | 'problem'; readonly status: number | null; readonly problem: ReportCreditsProblem | null }\n- interface ReportCreditsClient {\n  list(query?: ReportCreditQuery): Promise<ReportCreditPage>\n  get(creditId: string): Promise<ReportCredit>\n  grant(creditId: string, reason: string): Promise<ReportCredit>\n  refuse(creditId: string, reason: string): Promise<ReportCredit>\n  }\n- function createReportCreditsClient(options?: ReportCreditsClientOptions): ReportCreditsClient\nThe base URL defaults to window.location.origin, without a trailing slash. Paths:\n- GET /v1/report-credits?<defined fields; descending as 'true' or 'false'>\n- GET /v1/report-credits/{id}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\nGETs are retried once on a fetch rejection or a status >= 500; POSTs are never retried. A non-2xx answer throws ReportCreditsError('problem'), and a rejection throws ReportCreditsError('network').\n\nfrontend/devops/src/stores/reportCredits.ts exports:\n- type ReportCreditsStatus = 'idle' | 'loading' | 'ready' | 'error'\n- useReportCreditsStore = defineStore('reportCredits', ...) with:\n  - state: { status: ReportCreditsStatus; credits: ReportCredit[]; summary: ReportCreditSummary | null; facets: Record<string, Record<string, number>>; total: number; nextCursor: string | null; query: ReportCreditQuery; error: ReportCreditsError | null }\n  - actions:\n    - setClient(client: ReportCreditsClient): void (the default is createReportCreditsClient())\n    - load(query?: ReportCreditQuery): Promise<void>: replaces the rows, and keeps the query on error\n    - loadMore(): Promise<void>: appends the next page while nextCursor is set\n    - grant(creditId: string, reason: string): Promise<ReportCredit>\n    - refuse(creditId: string, reason: string): Promise<ReportCredit>\n    grant and refuse replace the row, and on failure set error and throw it again.\n- function canDecideCredits(roles: string[]): boolean: true only with 'maintainer'\n- function isFinalCreditState(state: CreditState): boolean: refused, applied and withdrawn\n- function canGrant(credit: ReportCredit, roles: string[]): boolean: maintainer, and the credit is pending",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Report credit models, enums and exceptions",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/credits/__init__.py",
      "backend/devops/src/erp_devops/models/credits/enums.py",
      "backend/devops/src/erp_devops/models/credits/report_credit.py",
      "backend/devops/src/erp_devops/models/credits/report_credit_event.py",
      "backend/devops/src/erp_devops/models/credits/report_confirmation.py",
      "backend/devops/src/erp_devops/models/credits/credit_decision.py",
      "backend/devops/src/erp_devops/models/credits/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/credits/exceptions/report_credit_exceptions.py",
      "backend/devops/src/erp_devops/models/credits/exceptions/report_credit_event_exceptions.py",
      "backend/devops/src/erp_devops/models/credits/exceptions/report_confirmation_exceptions.py",
      "backend/devops/src/erp_devops/models/credits/exceptions/credit_decision_exceptions.py",
      "backend/devops/src/erp_devops/models/credits/reads/__init__.py",
      "backend/devops/src/erp_devops/models/credits/reads/report_credit_query.py",
      "backend/devops/src/erp_devops/models/credits/reads/report_credit_summary.py",
      "backend/devops/src/erp_devops/models/credits/reads/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/credits/reads/exceptions/report_credit_query_exceptions.py",
      "backend/devops/src/erp_devops/models/credits/reads/exceptions/report_credit_summary_exceptions.py"
    ],
    "brief": "Write the models of the report credit in the closed devops service, so that K01's tests in `backend/devops/tests/models/credits/` pass. Follow `backend/devops/src/erp_devops/models/vulnerabilities/vulnerability_case.py` and `models/budgets/` exactly:\n- one class per file\n- every field with `Field(description=...)` and a `validate_<field>` before-validator that raises its own exception, with `None` becoming the default\n- booleans refused where a number is expected, strings stripped and refused when empty\n- `extra=\"forbid\"`, and `frozen=True` where pinned\n- the exception bases first in their grouped files, re-exported by sorted `__all__`\n- Google docstrings, and no logging in models\n\n`models/credits/` holds the enums and 4 model files (5 of 5), so the query and the summary go in `models/credits/reads/`. Severity is `erp_devops.models.triage.enums.Severity`: do not redefine it.\n\nSpecifications: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md), [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md), [BR-F25-03](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md), [BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md), [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). Messages follow the `exception-and-log-messages` skill. Write no `|` in types.\n\nInterface (the tests and the code meet on it): Package erp_devops.models.credits (backend/devops/src/erp_devops/models/credits/). Severity is erp_devops.models.triage.enums.Severity (CRITICAL=\"critical\", HIGH=\"high\", NORMAL=\"normal\", LOW=\"low\"), reused, never redefined.\n\nenums.py (StrEnum, @unique, classes sorted by name):\n- CreditOutcome: CONFIRMED=\"confirmed\", DUPLICATE=\"duplicate\", NOT_REPRODUCED=\"not_reproduced\"\n- ReportCreditEventKind: ADVISORY_DISCLOSED=\"advisory_disclosed\", APPLIED=\"applied\", CREATED=\"created\", GRANTED=\"granted\", REFUSED=\"refused\", WITHDRAWN=\"withdrawn\"\n- ReportCreditSortField: AMOUNT=\"amount\", BILL=\"bill\", COMPANY=\"company\", REPORT=\"report\", SEVERITY=\"severity\", STATE=\"state\"\n- ReportCreditState: APPLIED=\"applied\", GRANTED=\"granted\", PENDING=\"pending\", REFUSED=\"refused\", WITHDRAWN=\"withdrawn\"\n- ReportCreditView: ALL=\"all\", NEEDS_ATTENTION=\"needs_attention\", RECENTLY_CHANGED=\"recently_changed\"\n\nreport_credit_event.py: class ReportCreditEvent(BaseModel), model_config = ConfigDict(extra=\"forbid\", frozen=True). Fields:\n- kind: ReportCreditEventKind\n- actor: str (stripped, not empty)\n- at: datetime (timezone-aware, a naive one is refused)\n- amount: Optional[Decimal] = None (>= 0)\n- severity: Optional[Severity] = None\n- bill: Optional[str] = None (YYYY-MM)\n- reason: Optional[str] = None (stripped, not empty when given)\n\nreport_credit.py: class ReportCredit(BaseModel), model_config = ConfigDict(extra=\"forbid\"). ClassVars: BILL_PATTERN = r\"^\\d{4}-(0[1-9]|1[0-2])$\", CURRENCY_PATTERN = r\"^[A-Z]{3}$\", REPORT_MIN = 1, AMOUNT_PLACES = Decimal(\"0.01\"). Fields:\n- credit_id: str (stripped, not empty)\n- report: int (>= REPORT_MIN, bool refused)\n- fault: int (>= REPORT_MIN; the issue of the fault, equal to report for a first report)\n- company: str (stripped, not empty)\n- severity: Severity\n- amount: Decimal (>= 0, quantised to AMOUNT_PLACES, bool refused)\n- currency: str = \"EUR\" (CURRENCY_PATTERN)\n- reason: str (stripped, not empty)\n- bill: Optional[str] = None (BILL_PATTERN)\n- state: ReportCreditState = ReportCreditState.PENDING\n- owner: str (stripped, not empty; personal data)\n- advisory: Optional[str] = None (stripped, not empty when given)\n- advisory_disclosed: Optional[date] = None (date or YYYY-MM-DD)\n- reported_at: datetime (aware)\n- updated_at: datetime (aware)\n- events: List[ReportCreditEvent] = []\nmodel_validator(mode=\"after\") rules:\n- state APPLIED without bill: SEReportCreditAppliedWithoutBill\n- advisory_disclosed set without advisory: SEReportCreditDisclosedWithoutAdvisory\n- state GRANTED or APPLIED with an advisory and no advisory_disclosed: SEReportCreditGrantedBeforeDisclosure\n\nreport_confirmation.py: class ReportConfirmation(BaseModel), extra=\"forbid\". Fields:\n- report: int (>= 1)\n- fault: int (>= 1)\n- company: str\n- owner: str\n- severity: Severity\n- reported_at: datetime (aware)\n- outcome: CreditOutcome = CONFIRMED\n- duplicate_of: Optional[int] = None (>= 1)\n- missing: Optional[str] = None (what is missing to reproduce)\n- advisory: Optional[str] = None\nAfter rules:\n- DUPLICATE without duplicate_of: SEReportConfirmationDuplicateWithoutEarlier\n- duplicate_of == report: SEReportConfirmationDuplicateOfItself\n- NOT_REPRODUCED without missing: SEReportConfirmationNotReproducedWithoutMissing\n\ncredit_decision.py: class CreditDecision(BaseModel), extra=\"forbid\", frozen=True. Fields:\n- outcome: CreditOutcome\n- earned: bool\n- credit: Optional[ReportCredit] = None\n- reason: str (not empty)\n- earlier_report: Optional[int] = None (>= 1)\nAfter rule: earned without a credit, or a credit while not earned: SECreditDecisionEarnedMismatch.\n\nPackage erp_devops.models.credits.reads:\n- report_credit_query.py: class ReportCreditQuery(BaseModel), extra=\"forbid\". ClassVars: LIMIT_MIN = 1, LIMIT_MAX = 200, LIMIT_DEFAULT = 50. Fields:\n  - company: Optional[str] = None\n  - severity: Optional[Severity] = None\n  - state: Optional[ReportCreditState] = None\n  - view: ReportCreditView = ALL\n  - sort: ReportCreditSortField = REPORT\n  - descending: bool = False\n  - cursor: Optional[str] = None (digits only: the offset of the page)\n  - limit: int = 50 (in [LIMIT_MIN, LIMIT_MAX], bool refused)\n- report_credit_summary.py: class ReportCreditSummary(BaseModel), extra=\"forbid\", frozen=True. Fields:\n  - count, pending, granted, applied_this_year, new_this_month: int = 0 (>= 0, bool refused)\n  - total_amount: Decimal = Decimal(\"0.00\") (>= 0)\n  - currency: str = \"EUR\"\n\nExceptions. Each base subclasses Exception and opens its grouped file. Each field has its own SE<Model>Invalid<Field>, with the field in CamelCase: SEReportCreditInvalidCreditId, SEReportCreditInvalidAdvisoryDisclosed, SEReportCreditEventInvalidAt, SEReportConfirmationInvalidDuplicateOf, SECreditDecisionInvalidEarlierReport, SEReportCreditQueryInvalidLimit, SEReportCreditSummaryInvalidTotalAmount and so on.\n- erp_devops.models.credits.exceptions:\n  - report_credit_exceptions.py: SEInvalidReportCreditException, then SEReportCreditAppliedWithoutBill, SEReportCreditDisclosedWithoutAdvisory, SEReportCreditGrantedBeforeDisclosure and the field exceptions\n  - report_credit_event_exceptions.py: SEInvalidReportCreditEventException and its field exceptions\n  - report_confirmation_exceptions.py: SEInvalidReportConfirmationException, SEReportConfirmationDuplicateOfItself, SEReportConfirmationDuplicateWithoutEarlier, SEReportConfirmationNotReproducedWithoutMissing and the field exceptions\n  - credit_decision_exceptions.py: SEInvalidCreditDecisionException, SECreditDecisionEarnedMismatch and the field exceptions\n- erp_devops.models.credits.reads.exceptions:\n  - report_credit_query_exceptions.py: SEInvalidReportCreditQueryException and its field exceptions\n  - report_credit_summary_exceptions.py: SEInvalidReportCreditSummaryException and its field exceptions\nEach exceptions/__init__.py re-exports through a sorted __all__. Tests import from the package, for example `from erp_devops.models.credits.exceptions import SEReportCreditInvalidAmount`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/credits -n 2` passes, `uv run mypy backend/devops/src` and `uv run ruff check backend/devops/src/erp_devops/models/credits` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "Package erp_devops.models.credits (backend/devops/src/erp_devops/models/credits/). Severity is erp_devops.models.triage.enums.Severity (CRITICAL=\"critical\", HIGH=\"high\", NORMAL=\"normal\", LOW=\"low\"), reused, never redefined.\n\nenums.py (StrEnum, @unique, classes sorted by name):\n- CreditOutcome: CONFIRMED=\"confirmed\", DUPLICATE=\"duplicate\", NOT_REPRODUCED=\"not_reproduced\"\n- ReportCreditEventKind: ADVISORY_DISCLOSED=\"advisory_disclosed\", APPLIED=\"applied\", CREATED=\"created\", GRANTED=\"granted\", REFUSED=\"refused\", WITHDRAWN=\"withdrawn\"\n- ReportCreditSortField: AMOUNT=\"amount\", BILL=\"bill\", COMPANY=\"company\", REPORT=\"report\", SEVERITY=\"severity\", STATE=\"state\"\n- ReportCreditState: APPLIED=\"applied\", GRANTED=\"granted\", PENDING=\"pending\", REFUSED=\"refused\", WITHDRAWN=\"withdrawn\"\n- ReportCreditView: ALL=\"all\", NEEDS_ATTENTION=\"needs_attention\", RECENTLY_CHANGED=\"recently_changed\"\n\nreport_credit_event.py: class ReportCreditEvent(BaseModel), model_config = ConfigDict(extra=\"forbid\", frozen=True). Fields:\n- kind: ReportCreditEventKind\n- actor: str (stripped, not empty)\n- at: datetime (timezone-aware, a naive one is refused)\n- amount: Optional[Decimal] = None (>= 0)\n- severity: Optional[Severity] = None\n- bill: Optional[str] = None (YYYY-MM)\n- reason: Optional[str] = None (stripped, not empty when given)\n\nreport_credit.py: class ReportCredit(BaseModel), model_config = ConfigDict(extra=\"forbid\"). ClassVars: BILL_PATTERN = r\"^\\d{4}-(0[1-9]|1[0-2])$\", CURRENCY_PATTERN = r\"^[A-Z]{3}$\", REPORT_MIN = 1, AMOUNT_PLACES = Decimal(\"0.01\"). Fields:\n- credit_id: str (stripped, not empty)\n- report: int (>= REPORT_MIN, bool refused)\n- fault: int (>= REPORT_MIN; the issue of the fault, equal to report for a first report)\n- company: str (stripped, not empty)\n- severity: Severity\n- amount: Decimal (>= 0, quantised to AMOUNT_PLACES, bool refused)\n- currency: str = \"EUR\" (CURRENCY_PATTERN)\n- reason: str (stripped, not empty)\n- bill: Optional[str] = None (BILL_PATTERN)\n- state: ReportCreditState = ReportCreditState.PENDING\n- owner: str (stripped, not empty; personal data)\n- advisory: Optional[str] = None (stripped, not empty when given)\n- advisory_disclosed: Optional[date] = None (date or YYYY-MM-DD)\n- reported_at: datetime (aware)\n- updated_at: datetime (aware)\n- events: List[ReportCreditEvent] = []\nmodel_validator(mode=\"after\") rules:\n- state APPLIED without bill: SEReportCreditAppliedWithoutBill\n- advisory_disclosed set without advisory: SEReportCreditDisclosedWithoutAdvisory\n- state GRANTED or APPLIED with an advisory and no advisory_disclosed: SEReportCreditGrantedBeforeDisclosure\n\nreport_confirmation.py: class ReportConfirmation(BaseModel), extra=\"forbid\". Fields:\n- report: int (>= 1)\n- fault: int (>= 1)\n- company: str\n- owner: str\n- severity: Severity\n- reported_at: datetime (aware)\n- outcome: CreditOutcome = CONFIRMED\n- duplicate_of: Optional[int] = None (>= 1)\n- missing: Optional[str] = None (what is missing to reproduce)\n- advisory: Optional[str] = None\nAfter rules:\n- DUPLICATE without duplicate_of: SEReportConfirmationDuplicateWithoutEarlier\n- duplicate_of == report: SEReportConfirmationDuplicateOfItself\n- NOT_REPRODUCED without missing: SEReportConfirmationNotReproducedWithoutMissing\n\ncredit_decision.py: class CreditDecision(BaseModel), extra=\"forbid\", frozen=True. Fields:\n- outcome: CreditOutcome\n- earned: bool\n- credit: Optional[ReportCredit] = None\n- reason: str (not empty)\n- earlier_report: Optional[int] = None (>= 1)\nAfter rule: earned without a credit, or a credit while not earned: SECreditDecisionEarnedMismatch.\n\nPackage erp_devops.models.credits.reads:\n- report_credit_query.py: class ReportCreditQuery(BaseModel), extra=\"forbid\". ClassVars: LIMIT_MIN = 1, LIMIT_MAX = 200, LIMIT_DEFAULT = 50. Fields:\n  - company: Optional[str] = None\n  - severity: Optional[Severity] = None\n  - state: Optional[ReportCreditState] = None\n  - view: ReportCreditView = ALL\n  - sort: ReportCreditSortField = REPORT\n  - descending: bool = False\n  - cursor: Optional[str] = None (digits only: the offset of the page)\n  - limit: int = 50 (in [LIMIT_MIN, LIMIT_MAX], bool refused)\n- report_credit_summary.py: class ReportCreditSummary(BaseModel), extra=\"forbid\", frozen=True. Fields:\n  - count, pending, granted, applied_this_year, new_this_month: int = 0 (>= 0, bool refused)\n  - total_amount: Decimal = Decimal(\"0.00\") (>= 0)\n  - currency: str = \"EUR\"\n\nExceptions. Each base subclasses Exception and opens its grouped file. Each field has its own SE<Model>Invalid<Field>, with the field in CamelCase: SEReportCreditInvalidCreditId, SEReportCreditInvalidAdvisoryDisclosed, SEReportCreditEventInvalidAt, SEReportConfirmationInvalidDuplicateOf, SECreditDecisionInvalidEarlierReport, SEReportCreditQueryInvalidLimit, SEReportCreditSummaryInvalidTotalAmount and so on.\n- erp_devops.models.credits.exceptions:\n  - report_credit_exceptions.py: SEInvalidReportCreditException, then SEReportCreditAppliedWithoutBill, SEReportCreditDisclosedWithoutAdvisory, SEReportCreditGrantedBeforeDisclosure and the field exceptions\n  - report_credit_event_exceptions.py: SEInvalidReportCreditEventException and its field exceptions\n  - report_confirmation_exceptions.py: SEInvalidReportConfirmationException, SEReportConfirmationDuplicateOfItself, SEReportConfirmationDuplicateWithoutEarlier, SEReportConfirmationNotReproducedWithoutMissing and the field exceptions\n  - credit_decision_exceptions.py: SEInvalidCreditDecisionException, SECreditDecisionEarnedMismatch and the field exceptions\n- erp_devops.models.credits.reads.exceptions:\n  - report_credit_query_exceptions.py: SEInvalidReportCreditQueryException and its field exceptions\n  - report_credit_summary_exceptions.py: SEInvalidReportCreditSummaryException and its field exceptions\nEach exceptions/__init__.py re-exports through a sorted __all__. Tests import from the package, for example `from erp_devops.models.credits.exceptions import SEReportCreditInvalidAmount`.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "Credits configuration section and the DevopsConfig field",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/config/credits/__init__.py",
      "backend/devops/src/erp_devops/models/config/credits/credits_config.py",
      "backend/devops/src/erp_devops/models/config/credits/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/config/credits/exceptions/credits_config_exceptions.py",
      "backend/devops/src/erp_devops/models/devops_configs/devops_config.py",
      "backend/devops/src/erp_devops/models/devops_configs/exceptions/devops_config_exceptions.py",
      "backend/devops/src/erp_devops/models/config/exceptions/__init__.py"
    ],
    "brief": "Write `CreditsConfig`, the configuration section of the report credits, and add it to `DevopsConfig`, so that K02's tests pass. Follow `models/config/budgets/budgets_config.py` and `models/config/devops_config.py`: its `validate_store` is the model for `validate_credits`.\n\nThe schedule is the maintainers' published schedule of amounts by severity (Configurable in [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md)). Per the TICKET.md assumption it defaults to empty: no amount is invented. Keys are the triage severities of [BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md).\n\nAlso: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md), [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md). Do not touch `conf/app.yaml`: K17 owns it.\n\nInterface (the tests and the code meet on it): erp_devops.models.config.credits.credits_config.CreditsConfig(BaseModel), model_config = ConfigDict(extra=\"forbid\", validate_default=True). ClassVars: CURRENCY_PATTERN = r\"^[A-Z]{3}$\", AMOUNT_PLACES = Decimal(\"0.01\"). Fields:\n- path: str = \"data/report_credits.jsonl\" (stripped, not empty): the append-only file of the credits\n- currency: str = \"EUR\" (CURRENCY_PATTERN)\n- schedule: Dict[Severity, Decimal] = {} (keys are erp_devops.models.triage.enums.Severity values; amounts >= 0 with at most two decimals; booleans refused; None becomes {})\n\nExceptions in erp_devops.models.config.credits.exceptions (credits_config_exceptions.py, re-exported by a sorted __all__): SEInvalidCreditsConfigException(Exception), SECreditsConfigInvalidCurrency, SECreditsConfigInvalidPath, SECreditsConfigInvalidSchedule.\n\nerp_devops.models.config.devops_config.DevopsConfig gains the field `credits: CreditsConfig = Field(default_factory=CreditsConfig, description=\"The settings of the report credits.\")`. Its validator validate_credits (mode=\"before\") turns None into the default and raises SEDevopsConfigInvalidCredits when the value is neither a mapping nor a CreditsConfig. SEDevopsConfigInvalidCredits(SEInvalidDevopsConfigException) is new in erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/config -n 2` passes, `uv run mypy backend/devops/src` and `uv run ruff check backend/devops/src/erp_devops/models/config` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "erp_devops.models.config.credits.credits_config.CreditsConfig(BaseModel), model_config = ConfigDict(extra=\"forbid\", validate_default=True). ClassVars: CURRENCY_PATTERN = r\"^[A-Z]{3}$\", AMOUNT_PLACES = Decimal(\"0.01\"). Fields:\n- path: str = \"data/report_credits.jsonl\" (stripped, not empty): the append-only file of the credits\n- currency: str = \"EUR\" (CURRENCY_PATTERN)\n- schedule: Dict[Severity, Decimal] = {} (keys are erp_devops.models.triage.enums.Severity values; amounts >= 0 with at most two decimals; booleans refused; None becomes {})\n\nExceptions in erp_devops.models.config.credits.exceptions (credits_config_exceptions.py, re-exported by a sorted __all__): SEInvalidCreditsConfigException(Exception), SECreditsConfigInvalidCurrency, SECreditsConfigInvalidPath, SECreditsConfigInvalidSchedule.\n\nerp_devops.models.config.devops_config.DevopsConfig gains the field `credits: CreditsConfig = Field(default_factory=CreditsConfig, description=\"The settings of the report credits.\")`. Its validator validate_credits (mode=\"before\") turns None into the default and raises SEDevopsConfigInvalidCredits when the value is neither a mapping nor a CreditsConfig. SEDevopsConfigInvalidCredits(SEInvalidDevopsConfigException) is new in erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Front end: report credits API client and Pinia store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K07"
    ],
    "files": [
      "frontend/devops/src/api/credits/reportCreditsClient.ts",
      "frontend/devops/src/api/credits/reportCreditsTypes.ts",
      "frontend/devops/src/stores/reportCredits.ts"
    ],
    "brief": "Write the API client and the Pinia store of the report credits in `frontend/devops`, so that K07's Vitest tests pass. Follow `src/api/triagesClient.ts`, `src/api/types/triages.ts` and `src/stores/triageList.ts`.\n\n- The client calls the devops API on the page's own origin.\n- It retries a GET once before reporting an error (BR-F3-32, cited by [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md)), and parses D122 problems.\n- The store keeps the page, the summary and the facets, which [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) pages on the server, and it offers grant and refuse.\n- The role helpers follow the Actions table of [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md) and the final states of [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md).\n\nThe client and store do not touch files of T1.32 (`src/api/work/`, `routes.ts`, `items.ts`).\n\nInterface (the tests and the code meet on it): frontend/devops/src/api/credits/reportCreditsTypes.ts exports these types:\n- CreditSeverity = 'critical' | 'high' | 'normal' | 'low'\n- CreditState = 'pending' | 'granted' | 'refused' | 'applied' | 'withdrawn'\n- CreditView = 'all' | 'needs_attention' | 'recently_changed'\n- CreditSort = 'amount' | 'bill' | 'company' | 'report' | 'severity' | 'state'\n- ReportCreditEvent { kind: string; actor: string; at: string; amount: string | null; severity: CreditSeverity | null; bill: string | null; reason: string | null }\n- ReportCredit { credit_id: string; report: number; fault: number; company: string; severity: CreditSeverity; amount: string; currency: string; reason: string; bill: string | null; state: CreditState; advisory: string | null; advisory_disclosed: string | null; reported_at: string; updated_at: string; events: ReportCreditEvent[] }\n- ReportCreditSummary { count: number; pending: number; granted: number; applied_this_year: number; new_this_month: number; total_amount: string; currency: string }\n- ReportCreditPage { items: ReportCredit[]; next_cursor: string | null; total: number; facets: Record<string, Record<string, number>>; summary: ReportCreditSummary }\n- ReportCreditQuery { company?: string; severity?: CreditSeverity; state?: CreditState; view?: CreditView; sort?: CreditSort; descending?: boolean; cursor?: string; limit?: number }\n- ReportCreditsProblem { type: string; title: string; status: number; detail: string; code: string; reference: string; action: string }\n- ReportCreditsClientOptions { baseUrl?: string; fetch?: typeof fetch }\n\nfrontend/devops/src/api/credits/reportCreditsClient.ts exports:\n- class ReportCreditsError extends Error { readonly kind: 'network' | 'problem'; readonly status: number | null; readonly problem: ReportCreditsProblem | null }\n- interface ReportCreditsClient {\n  list(query?: ReportCreditQuery): Promise<ReportCreditPage>\n  get(creditId: string): Promise<ReportCredit>\n  grant(creditId: string, reason: string): Promise<ReportCredit>\n  refuse(creditId: string, reason: string): Promise<ReportCredit>\n  }\n- function createReportCreditsClient(options?: ReportCreditsClientOptions): ReportCreditsClient\nThe base URL defaults to window.location.origin, without a trailing slash. Paths:\n- GET /v1/report-credits?<defined fields; descending as 'true' or 'false'>\n- GET /v1/report-credits/{id}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\nGETs are retried once on a fetch rejection or a status >= 500; POSTs are never retried. A non-2xx answer throws ReportCreditsError('problem'), and a rejection throws ReportCreditsError('network').\n\nfrontend/devops/src/stores/reportCredits.ts exports:\n- type ReportCreditsStatus = 'idle' | 'loading' | 'ready' | 'error'\n- useReportCreditsStore = defineStore('reportCredits', ...) with:\n  - state: { status: ReportCreditsStatus; credits: ReportCredit[]; summary: ReportCreditSummary | null; facets: Record<string, Record<string, number>>; total: number; nextCursor: string | null; query: ReportCreditQuery; error: ReportCreditsError | null }\n  - actions:\n    - setClient(client: ReportCreditsClient): void (the default is createReportCreditsClient())\n    - load(query?: ReportCreditQuery): Promise<void>: replaces the rows, and keeps the query on error\n    - loadMore(): Promise<void>: appends the next page while nextCursor is set\n    - grant(creditId: string, reason: string): Promise<ReportCredit>\n    - refuse(creditId: string, reason: string): Promise<ReportCredit>\n    grant and refuse replace the row, and on failure set error and throw it again.\n- function canDecideCredits(roles: string[]): boolean: true only with 'maintainer'\n- function isFinalCreditState(state: CreditState): boolean: refused, applied and withdrawn\n- function canGrant(credit: ReportCredit, roles: string[]): boolean: maintainer, and the credit is pending",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec vitest run tests/api/credits tests/stores/reportCredits.test.ts` passes.",
    "interface": "frontend/devops/src/api/credits/reportCreditsTypes.ts exports these types:\n- CreditSeverity = 'critical' | 'high' | 'normal' | 'low'\n- CreditState = 'pending' | 'granted' | 'refused' | 'applied' | 'withdrawn'\n- CreditView = 'all' | 'needs_attention' | 'recently_changed'\n- CreditSort = 'amount' | 'bill' | 'company' | 'report' | 'severity' | 'state'\n- ReportCreditEvent { kind: string; actor: string; at: string; amount: string | null; severity: CreditSeverity | null; bill: string | null; reason: string | null }\n- ReportCredit { credit_id: string; report: number; fault: number; company: string; severity: CreditSeverity; amount: string; currency: string; reason: string; bill: string | null; state: CreditState; advisory: string | null; advisory_disclosed: string | null; reported_at: string; updated_at: string; events: ReportCreditEvent[] }\n- ReportCreditSummary { count: number; pending: number; granted: number; applied_this_year: number; new_this_month: number; total_amount: string; currency: string }\n- ReportCreditPage { items: ReportCredit[]; next_cursor: string | null; total: number; facets: Record<string, Record<string, number>>; summary: ReportCreditSummary }\n- ReportCreditQuery { company?: string; severity?: CreditSeverity; state?: CreditState; view?: CreditView; sort?: CreditSort; descending?: boolean; cursor?: string; limit?: number }\n- ReportCreditsProblem { type: string; title: string; status: number; detail: string; code: string; reference: string; action: string }\n- ReportCreditsClientOptions { baseUrl?: string; fetch?: typeof fetch }\n\nfrontend/devops/src/api/credits/reportCreditsClient.ts exports:\n- class ReportCreditsError extends Error { readonly kind: 'network' | 'problem'; readonly status: number | null; readonly problem: ReportCreditsProblem | null }\n- interface ReportCreditsClient {\n  list(query?: ReportCreditQuery): Promise<ReportCreditPage>\n  get(creditId: string): Promise<ReportCredit>\n  grant(creditId: string, reason: string): Promise<ReportCredit>\n  refuse(creditId: string, reason: string): Promise<ReportCredit>\n  }\n- function createReportCreditsClient(options?: ReportCreditsClientOptions): ReportCreditsClient\nThe base URL defaults to window.location.origin, without a trailing slash. Paths:\n- GET /v1/report-credits?<defined fields; descending as 'true' or 'false'>\n- GET /v1/report-credits/{id}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\nGETs are retried once on a fetch rejection or a status >= 500; POSTs are never retried. A non-2xx answer throws ReportCreditsError('problem'), and a rejection throws ReportCreditsError('network').\n\nfrontend/devops/src/stores/reportCredits.ts exports:\n- type ReportCreditsStatus = 'idle' | 'loading' | 'ready' | 'error'\n- useReportCreditsStore = defineStore('reportCredits', ...) with:\n  - state: { status: ReportCreditsStatus; credits: ReportCredit[]; summary: ReportCreditSummary | null; facets: Record<string, Record<string, number>>; total: number; nextCursor: string | null; query: ReportCreditQuery; error: ReportCreditsError | null }\n  - actions:\n    - setClient(client: ReportCreditsClient): void (the default is createReportCreditsClient())\n    - load(query?: ReportCreditQuery): Promise<void>: replaces the rows, and keeps the query on error\n    - loadMore(): Promise<void>: appends the next page while nextCursor is set\n    - grant(creditId: string, reason: string): Promise<ReportCredit>\n    - refuse(creditId: string, reason: string): Promise<ReportCredit>\n    grant and refuse replace the row, and on failure set error and throw it again.\n- function canDecideCredits(roles: string[]): boolean: true only with 'maintainer'\n- function isFinalCreditState(state: CreditState): boolean: refused, applied and withdrawn\n- function canGrant(credit: ReportCredit, roles: string[]): boolean: maintainer, and the credit is pending",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Report credit repository on JSON lines",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K08"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/credits/__init__.py",
      "backend/devops/src/erp_devops/storage/credits/report_credit_repository.py",
      "backend/devops/src/erp_devops/storage/credits/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/credits/exceptions/credit_storage_errors.py"
    ],
    "brief": "Write `ReportCreditRepository`, so that K03's tests in `backend/devops/tests/storage/credits/` pass, including the 1-second list of 10,000 credits. Follow `storage/budgets/budget_notice_repository.py`:\n- the blocking file work goes through `asyncio.to_thread` with the inherited `_append` and `_read_lines`\n- a line that does not validate raises `SECreditRecordUnreadableError`, logged at ERROR with only `type(error).__name__`\n- `delete` raises through `self._unsupported(\"delete\")`\n\nEach version is appended, and the latest line of a credit id wins, so the history stays, as Audit and Retention (10 years) of [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) ask. Storage only reads and writes: no rule of [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) goes here. Log counts and ids, never a line's content or the owner.\n\nAlso: [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md), [performance](docs/specs/05-non-functional/performance.md) and [D438](docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nInterface (the tests and the code meet on it): Models from erp_devops.models.credits: ReportCredit, ReportCreditState, Severity (erp_devops.models.triage.enums), and ReportCreditQuery (erp_devops.models.credits.reads.report_credit_query), as pinned by K01.\n\nerp_devops.storage.credits.report_credit_repository.ReportCreditRepository(JsonLinesRepository[ReportCredit, str, ReportCredit, ReportCredit, ReportCreditQuery]). The constructor is inherited: __init__(self, path: Path, logger: Optional[Logger] = None). Methods, all async:\n- create(payload: ReportCredit) -> ReportCredit: appends the credit. Raises SECreditRecordExistsError when its credit_id is stored already.\n- read(key: str) -> Optional[ReportCredit]: the latest stored version, or None.\n- update(key: str, change: ReportCredit) -> ReportCredit: appends change as the new version. Raises SECreditRecordNotFoundError when key is unknown, and SECreditRecordMismatchError when change.credit_id != key.\n- delete(key: str) -> None: always raises SEOperationNotSupportedError (erp_devops.models.exceptions).\n- list(query: ReportCreditQuery) -> List[ReportCredit]: the latest version of every credit matching query.company, query.severity and query.state (None matches all), in first-stored order. It ignores view, sort, cursor and limit, because the service sorts and pages.\n- for_fault(fault: int) -> List[ReportCredit]: the latest versions of the credits of that fault.\n- for_advisory(advisory: str) -> List[ReportCredit]: the latest versions of the credits of that advisory.\n\nErrors in erp_devops.storage.credits.exceptions (credit_storage_errors.py, re-exported by a sorted __all__): SECreditStorageError(Exception), SECreditRecordExistsError, SECreditRecordMismatchError, SECreditRecordNotFoundError, SECreditRecordUnreadableError (a stored line that does not validate). File failures stay SEJsonLinesFileUnreadableError and SEJsonLinesFileUnwritableError of erp_devops.storage.exceptions.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/credits -n 2` passes, `uv run mypy backend/devops/src` and `uv run ruff check backend/devops/src/erp_devops/storage/credits` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "Models from erp_devops.models.credits: ReportCredit, ReportCreditState, Severity (erp_devops.models.triage.enums), and ReportCreditQuery (erp_devops.models.credits.reads.report_credit_query), as pinned by K01.\n\nerp_devops.storage.credits.report_credit_repository.ReportCreditRepository(JsonLinesRepository[ReportCredit, str, ReportCredit, ReportCredit, ReportCreditQuery]). The constructor is inherited: __init__(self, path: Path, logger: Optional[Logger] = None). Methods, all async:\n- create(payload: ReportCredit) -> ReportCredit: appends the credit. Raises SECreditRecordExistsError when its credit_id is stored already.\n- read(key: str) -> Optional[ReportCredit]: the latest stored version, or None.\n- update(key: str, change: ReportCredit) -> ReportCredit: appends change as the new version. Raises SECreditRecordNotFoundError when key is unknown, and SECreditRecordMismatchError when change.credit_id != key.\n- delete(key: str) -> None: always raises SEOperationNotSupportedError (erp_devops.models.exceptions).\n- list(query: ReportCreditQuery) -> List[ReportCredit]: the latest version of every credit matching query.company, query.severity and query.state (None matches all), in first-stored order. It ignores view, sort, cursor and limit, because the service sorts and pages.\n- for_fault(fault: int) -> List[ReportCredit]: the latest versions of the credits of that fault.\n- for_advisory(advisory: str) -> List[ReportCredit]: the latest versions of the credits of that advisory.\n\nErrors in erp_devops.storage.credits.exceptions (credit_storage_errors.py, re-exported by a sorted __all__): SECreditStorageError(Exception), SECreditRecordExistsError, SECreditRecordMismatchError, SECreditRecordNotFoundError, SECreditRecordUnreadableError (a stored line that does not validate). File failures stay SEJsonLinesFileUnreadableError and SEJsonLinesFileUnwritableError of erp_devops.storage.exceptions.",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "Front end: S-F25-27 Report credits screen",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06",
      "K10"
    ],
    "files": [
      "frontend/devops/src/views/credits/ReportCreditsView.vue",
      "frontend/devops/src/locales/en/credits.json",
      "frontend/devops/src/locales/fr/credits.json"
    ],
    "brief": "Build the screen [S-F25-27 Report credits](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md) in `frontend/devops/src/views/credits/ReportCreditsView.vue`, with its English and French texts in `src/locales/{en,fr}/credits.json` (keys under `credits.`). The i18n loader globs `locales/*/*.json`, and `tests/locales/catalogues.test.ts` must still pass.\n\nWhat the screen shows:\n- The KPI header: Pending, Granted, Applied this year, Total.\n- The table: report, company, severity, amount with currency, reason, bill, state.\n- Grant and Refuse with reason, with their dialogs and reason fields, for the maintainer on Pending rows only.\n- Open report for the maintainer and the administrator.\n- No action on a final state (Refused, Applied, Withdrawn: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md)), nor for a user who is no maintainer.\n\nIts states: normal, empty, loading, error (D122, with Retry; what the user typed stays), read-only and offline. Offline means it is not available offline: it shows so and reloads when the network is back, reusing `src/composables/useConnection.ts` or `src/network/` if they fit. It focuses the row of `?credit=<id>`.\n\nRead the mock-ups first: [empty](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-empty-desktop.html), [loading](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-loading-desktop.html), [read-only](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-read-only-desktop.html) and [offline](docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-27-report-credits-offline-desktop.html). Accessibility: every control is reachable by keyboard, states are announced, and nothing relies on colour alone. Use the design tokens of `src/styles/tokens.css`.\n\nRelated pages: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) (2 s for 10,000 records), [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) and [FL-F25-07](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md).\n\nDo not touch `src/router/routes.ts`, `src/navigation/items.ts` or `src/shell/AppShell.vue`: they belong to T1.32. K15 adds the route.\n\nInterface (the tests and the code meet on it): Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):\n- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.\n- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=<credit_id> scrolls to that row and focuses it.\nBoth views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).\n\nAPI used, stood in by e2e/fixtures/reportCreditsApi.ts:\n- GET /v1/me\n- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\n- Problems as application/problem+json {type, title, status, detail, code, reference, action}.\nCredit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.\n\nS-F25-27 (ReportCreditsView) data-testids:\n- 'credits-kpis': Pending, Granted, Applied this year, Total.\n- 'credits-table', with rows 'credit-row-<credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.\n- Row buttons:\n  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.\n  - 'credit-open-report': maintainer and administrator.\n- Dialogs:\n  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.\n  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.\n- States:\n  - 'credits-loading': aria-busy=\"true\", placeholders for the headings and the table.\n  - 'credits-empty': no credit yet, with a link to /report-a-bug.\n  - 'credits-error': role=\"alert\", the D122 title, why, action and reference, and a Retry button 'credits-retry'.\n  - 'credits-offline': role=\"status\". The screen reloads when the network is back.\n  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.\n- A refused credit's reason cell shows the earlier report or what is missing.\n\nS-F25-L18 (ReportCreditsListView) data-testids:\n- 'credits-list-kpis': count, needs attention = pending, new this month.\n- 'credits-list-facets': company, severity and state, with counts.\n- 'credits-list-views': All, Needs attention, Recently changed.\n- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-<credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=<id>.\n- 'credits-list-count': \"n of N results\", aria-live=\"polite\".\n- 'credits-list-chips': each chip has its remove button.\n- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').\n- 'credits-list-more': the next page.\n\nSeverity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec vitest run tests/locales` passes.",
    "interface": "Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):\n- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.\n- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=<credit_id> scrolls to that row and focuses it.\nBoth views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).\n\nAPI used, stood in by e2e/fixtures/reportCreditsApi.ts:\n- GET /v1/me\n- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\n- Problems as application/problem+json {type, title, status, detail, code, reference, action}.\nCredit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.\n\nS-F25-27 (ReportCreditsView) data-testids:\n- 'credits-kpis': Pending, Granted, Applied this year, Total.\n- 'credits-table', with rows 'credit-row-<credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.\n- Row buttons:\n  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.\n  - 'credit-open-report': maintainer and administrator.\n- Dialogs:\n  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.\n  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.\n- States:\n  - 'credits-loading': aria-busy=\"true\", placeholders for the headings and the table.\n  - 'credits-empty': no credit yet, with a link to /report-a-bug.\n  - 'credits-error': role=\"alert\", the D122 title, why, action and reference, and a Retry button 'credits-retry'.\n  - 'credits-offline': role=\"status\". The screen reloads when the network is back.\n  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.\n- A refused credit's reason cell shows the earlier report or what is missing.\n\nS-F25-L18 (ReportCreditsListView) data-testids:\n- 'credits-list-kpis': count, needs attention = pending, new this month.\n- 'credits-list-facets': company, severity and state, with counts.\n- 'credits-list-views': All, Needs attention, Recently changed.\n- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-<credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=<id>.\n- 'credits-list-count': \"n of N results\", aria-live=\"polite\".\n- 'credits-list-chips': each chip has its remove button.\n- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').\n- 'credits-list-more': the next page.\n\nSeverity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Front end: S-F25-L18 Report credits list",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06",
      "K10"
    ],
    "files": [
      "frontend/devops/src/views/credits/ReportCreditsListView.vue",
      "frontend/devops/src/locales/en/creditsList.json",
      "frontend/devops/src/locales/fr/creditsList.json"
    ],
    "brief": "Build the aggregated list [S-F25-L18 Report credits](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md) in `frontend/devops/src/views/credits/ReportCreditsListView.vue`, with its texts in `src/locales/{en,fr}/creditsList.json` (keys under `creditsList.`). Reuse `src/views/lists/AggregatedList.vue` and `src/lists/usePagedList.ts` where they fit, without changing them.\n\nBuild:\n- The KPI strip: count, needs attention (Pending), new this month by bill.\n- The facets company, severity and state, counted on the visible rows.\n- The saved views All, Needs attention and Recently changed.\n- Sortable columns Report, Company, Severity, Amount, Bill and State.\n- Filter chips, the result count announced, and server paging with the first 50.\n- Open ›, which goes to S-F25-27 `?credit=<id>`.\n- The states loading, listed, filtered, no result, empty and error with Retry.\n\nThe owner is never shown (Hidden fields). The bulk bar, Tag, Delete, New, Export, Ask about this list and chart pinning are not built: see the plan's assumptions.\n\nAlso: [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md), [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) and [performance](docs/specs/05-non-functional/performance.md) (first page within 1 s). Do not touch the files of T1.32 (`routes.ts`, `items.ts`, `AppShell.vue`, `src/work/`).\n\nInterface (the tests and the code meet on it): Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):\n- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.\n- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=<credit_id> scrolls to that row and focuses it.\nBoth views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).\n\nAPI used, stood in by e2e/fixtures/reportCreditsApi.ts:\n- GET /v1/me\n- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\n- Problems as application/problem+json {type, title, status, detail, code, reference, action}.\nCredit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.\n\nS-F25-27 (ReportCreditsView) data-testids:\n- 'credits-kpis': Pending, Granted, Applied this year, Total.\n- 'credits-table', with rows 'credit-row-<credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.\n- Row buttons:\n  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.\n  - 'credit-open-report': maintainer and administrator.\n- Dialogs:\n  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.\n  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.\n- States:\n  - 'credits-loading': aria-busy=\"true\", placeholders for the headings and the table.\n  - 'credits-empty': no credit yet, with a link to /report-a-bug.\n  - 'credits-error': role=\"alert\", the D122 title, why, action and reference, and a Retry button 'credits-retry'.\n  - 'credits-offline': role=\"status\". The screen reloads when the network is back.\n  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.\n- A refused credit's reason cell shows the earlier report or what is missing.\n\nS-F25-L18 (ReportCreditsListView) data-testids:\n- 'credits-list-kpis': count, needs attention = pending, new this month.\n- 'credits-list-facets': company, severity and state, with counts.\n- 'credits-list-views': All, Needs attention, Recently changed.\n- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-<credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=<id>.\n- 'credits-list-count': \"n of N results\", aria-live=\"polite\".\n- 'credits-list-chips': each chip has its remove button.\n- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').\n- 'credits-list-more': the next page.\n\nSeverity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec vitest run tests/locales` passes.",
    "interface": "Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):\n- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.\n- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=<credit_id> scrolls to that row and focuses it.\nBoth views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).\n\nAPI used, stood in by e2e/fixtures/reportCreditsApi.ts:\n- GET /v1/me\n- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\n- Problems as application/problem+json {type, title, status, detail, code, reference, action}.\nCredit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.\n\nS-F25-27 (ReportCreditsView) data-testids:\n- 'credits-kpis': Pending, Granted, Applied this year, Total.\n- 'credits-table', with rows 'credit-row-<credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.\n- Row buttons:\n  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.\n  - 'credit-open-report': maintainer and administrator.\n- Dialogs:\n  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.\n  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.\n- States:\n  - 'credits-loading': aria-busy=\"true\", placeholders for the headings and the table.\n  - 'credits-empty': no credit yet, with a link to /report-a-bug.\n  - 'credits-error': role=\"alert\", the D122 title, why, action and reference, and a Retry button 'credits-retry'.\n  - 'credits-offline': role=\"status\". The screen reloads when the network is back.\n  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.\n- A refused credit's reason cell shows the earlier report or what is missing.\n\nS-F25-L18 (ReportCreditsListView) data-testids:\n- 'credits-list-kpis': count, needs attention = pending, new this month.\n- 'credits-list-facets': company, severity and state, with counts.\n- 'credits-list-views': All, Needs attention, Recently changed.\n- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-<credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=<id>.\n- 'credits-list-count': \"n of N results\", aria-live=\"polite\".\n- 'credits-list-chips': each chip has its remove button.\n- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').\n- 'credits-list-more': the next page.\n\nSeverity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Report credit service, its errors and its assembly",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K08",
      "K09",
      "K11"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/credits/__init__.py",
      "backend/devops/src/erp_devops/service/credits/report_credit_service.py",
      "backend/devops/src/erp_devops/service/credits/credit_services.py",
      "backend/devops/src/erp_devops/service/credits/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/credits/exceptions/credit_errors.py"
    ],
    "brief": "Write `ReportCreditService` on `BaseService` (D576; see `service/triage/triage_service.py` for the clock and `_unsupported`) and `CreditServices`, which assembles the repository and the service so that `api` never imports `storage` (as `service/budgets/budget_services.py` does). K04's tests in `backend/devops/tests/service/credits/` must pass.\n\nRules:\n- Only a confirmed first report of a fault earns a credit: duplicates, reports that cannot be reproduced and second reports earn none, and the earlier timestamp wins ([BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) examples, [BR-F25-03](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md)).\n- The same company claiming a fault twice is refused (UC-F25-27 3e).\n- The amount is the published schedule for the triage severity ([BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md)), at creation and again at the grant (ticket criterion 3).\n- A vulnerability report is never granted before its advisory is disclosed, and stays Pending ([BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [FL-F25-07](docs/specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md) E1).\n- `record_disclosure` is the hook that T1.28 or a maintainer calls.\n- The lifecycle and audit events follow [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md), and the list, summary and views follow [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md).\n\nLog each decision at INFO with ids and counts, and log a refusal at WARNING or ERROR just before raising. Never log the owner. Use `match`/`case` on the enums.\n\nAlso: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md), [D544](docs/specs/06-decisions/f25-devops-agents/d544-benchmark-gaps-f25-devops-agents.md) and [DevOps design](docs/technical/operations/devops.md).\n\nInterface (the tests and the code meet on it): Uses K01's models (erp_devops.models.credits: ReportCredit, ReportCreditEvent, ReportConfirmation, CreditDecision, the enums; erp_devops.models.credits.reads: ReportCreditQuery, ReportCreditSummary), K02's CreditsConfig (erp_devops.models.config.credits.credits_config), and K03's ReportCreditRepository(path: Path, logger=None) (erp_devops.storage.credits.report_credit_repository). ListPage is erp_devops.models.reads.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets: Dict[str, Dict[str, int]]).\n\nerp_devops.service.credits.report_credit_service.ReportCreditService(BaseService[ReportCredit, str, ReportConfirmation, NoPayload, ReportCreditQuery]).\nClassVars:\n- ACTOR = \"maintainer\"\n- BILLING_ACTOR = \"billing\"\n- FIRST_REPORT_REASON = \"first confirmed report\"\n__init__(self, repository: ReportCreditRepository, config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None)\n\nSync public method:\n- amount_for(severity: Severity) -> Decimal: the schedule's amount. Raises SECreditScheduleMissingError when the schedule has none for that severity.\n\nAsync public methods:\n- decide(confirmation: ReportConfirmation) -> CreditDecision\n  - DUPLICATE: earned False, earlier_report = duplicate_of, nothing stored.\n  - NOT_REPRODUCED: earned False, reason = missing, nothing stored.\n  - CONFIRMED: let existing = repository.for_fault(fault).\n    - Any credit of the same company: raise SECreditClaimedTwiceError.\n    - A holder in GRANTED or APPLIED, or a PENDING holder with reported_at <= confirmation.reported_at: earned False, earlier_report = holder.report.\n    - A PENDING holder with a later reported_at: that holder is updated to REFUSED with amount 0.00 and a REFUSED event, then the new credit is created.\n    - The new credit: credit_id = uuid4().hex, state PENDING, amount = amount_for(severity), currency = config.currency, reason = FIRST_REPORT_REASON, advisory copied, reported_at from the confirmation, updated_at = now, and one CREATED event (actor ACTOR, amount, severity). The decision has earned True and the credit.\n- create(payload: ReportConfirmation) -> ReportCredit: calls decide, and raises SECreditNotEarnedError when no credit was earned.\n- get(key: str) -> Optional[ReportCredit]\n- update(key: str, change: NoPayload) -> ReportCredit and delete(key: str) -> None: raise SEOperationNotSupportedError.\n- list(query: ReportCreditQuery) -> ListPage\n  - The rows are repository.list(query). The view NEEDS_ATTENTION keeps PENDING only, and RECENTLY_CHANGED sorts by updated_at descending; otherwise the rows sort by query.sort (ties by credit_id), reversed when descending.\n  - The page is offset int(cursor or 0) with query.limit rows. next_cursor is the next offset as a str, or None.\n  - items = credit.model_dump(mode=\"json\", exclude={\"owner\"}). total = all filtered rows. facets = {\"company\": {...}, \"severity\": {...}, \"state\": {...}} counted on all filtered rows.\n- summary(query: ReportCreditQuery) -> ReportCreditSummary: on the same filtered rows (after the view):\n  - count\n  - pending\n  - granted\n  - applied_this_year: APPLIED with a bill in the clock's year\n  - new_this_month: bill equal to the clock's YYYY-MM\n  - total_amount: the sum of the GRANTED and APPLIED amounts\n  - currency = config.currency\n- grant(credit_id: str, reason: str) -> ReportCredit\n  - Raises SECreditUnknownError for an unknown id, SECreditReasonMissingError for a blank reason, and SECreditTransitionError unless the credit is PENDING.\n  - With an advisory and no advisory_disclosed, it raises SECreditAdvisoryNotDisclosedError and stores nothing.\n  - Otherwise: state GRANTED, amount = amount_for(severity), the reason, updated_at = now, and a GRANTED event.\n- refuse(credit_id: str, reason: str) -> ReportCredit: PENDING only, reason required, amount 0.00, a REFUSED event.\n- apply(credit_id: str, bill: str) -> ReportCredit: GRANTED only, bill YYYY-MM, an APPLIED event with actor BILLING_ACTOR.\n- withdraw(credit_id: str, reason: str) -> ReportCredit: GRANTED only, reason required, a WITHDRAWN event.\n- record_disclosure(advisory: str, disclosed_on: date) -> List[ReportCredit]: every PENDING credit of the advisory gets advisory_disclosed and an ADVISORY_DISCLOSED event, and those credits are returned. The others are untouched.\n\nErrors in erp_devops.service.credits.exceptions (credit_errors.py, re-exported by a sorted __all__): SECreditError(Exception), SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditReasonMissingError, SECreditScheduleMissingError, SECreditTransitionError, SECreditUnknownError.\n\nerp_devops.service.credits.credit_services.CreditServices(config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None), with these attributes:\n- config\n- repository: ReportCreditRepository(Path(config.path))\n- report_credit_service: ReportCreditService\n- logger",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/credits -n 2` passes, `uv run mypy backend/devops/src` and `uv run ruff check backend/devops/src/erp_devops/service/credits` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "Uses K01's models (erp_devops.models.credits: ReportCredit, ReportCreditEvent, ReportConfirmation, CreditDecision, the enums; erp_devops.models.credits.reads: ReportCreditQuery, ReportCreditSummary), K02's CreditsConfig (erp_devops.models.config.credits.credits_config), and K03's ReportCreditRepository(path: Path, logger=None) (erp_devops.storage.credits.report_credit_repository). ListPage is erp_devops.models.reads.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets: Dict[str, Dict[str, int]]).\n\nerp_devops.service.credits.report_credit_service.ReportCreditService(BaseService[ReportCredit, str, ReportConfirmation, NoPayload, ReportCreditQuery]).\nClassVars:\n- ACTOR = \"maintainer\"\n- BILLING_ACTOR = \"billing\"\n- FIRST_REPORT_REASON = \"first confirmed report\"\n__init__(self, repository: ReportCreditRepository, config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None)\n\nSync public method:\n- amount_for(severity: Severity) -> Decimal: the schedule's amount. Raises SECreditScheduleMissingError when the schedule has none for that severity.\n\nAsync public methods:\n- decide(confirmation: ReportConfirmation) -> CreditDecision\n  - DUPLICATE: earned False, earlier_report = duplicate_of, nothing stored.\n  - NOT_REPRODUCED: earned False, reason = missing, nothing stored.\n  - CONFIRMED: let existing = repository.for_fault(fault).\n    - Any credit of the same company: raise SECreditClaimedTwiceError.\n    - A holder in GRANTED or APPLIED, or a PENDING holder with reported_at <= confirmation.reported_at: earned False, earlier_report = holder.report.\n    - A PENDING holder with a later reported_at: that holder is updated to REFUSED with amount 0.00 and a REFUSED event, then the new credit is created.\n    - The new credit: credit_id = uuid4().hex, state PENDING, amount = amount_for(severity), currency = config.currency, reason = FIRST_REPORT_REASON, advisory copied, reported_at from the confirmation, updated_at = now, and one CREATED event (actor ACTOR, amount, severity). The decision has earned True and the credit.\n- create(payload: ReportConfirmation) -> ReportCredit: calls decide, and raises SECreditNotEarnedError when no credit was earned.\n- get(key: str) -> Optional[ReportCredit]\n- update(key: str, change: NoPayload) -> ReportCredit and delete(key: str) -> None: raise SEOperationNotSupportedError.\n- list(query: ReportCreditQuery) -> ListPage\n  - The rows are repository.list(query). The view NEEDS_ATTENTION keeps PENDING only, and RECENTLY_CHANGED sorts by updated_at descending; otherwise the rows sort by query.sort (ties by credit_id), reversed when descending.\n  - The page is offset int(cursor or 0) with query.limit rows. next_cursor is the next offset as a str, or None.\n  - items = credit.model_dump(mode=\"json\", exclude={\"owner\"}). total = all filtered rows. facets = {\"company\": {...}, \"severity\": {...}, \"state\": {...}} counted on all filtered rows.\n- summary(query: ReportCreditQuery) -> ReportCreditSummary: on the same filtered rows (after the view):\n  - count\n  - pending\n  - granted\n  - applied_this_year: APPLIED with a bill in the clock's year\n  - new_this_month: bill equal to the clock's YYYY-MM\n  - total_amount: the sum of the GRANTED and APPLIED amounts\n  - currency = config.currency\n- grant(credit_id: str, reason: str) -> ReportCredit\n  - Raises SECreditUnknownError for an unknown id, SECreditReasonMissingError for a blank reason, and SECreditTransitionError unless the credit is PENDING.\n  - With an advisory and no advisory_disclosed, it raises SECreditAdvisoryNotDisclosedError and stores nothing.\n  - Otherwise: state GRANTED, amount = amount_for(severity), the reason, updated_at = now, and a GRANTED event.\n- refuse(credit_id: str, reason: str) -> ReportCredit: PENDING only, reason required, amount 0.00, a REFUSED event.\n- apply(credit_id: str, bill: str) -> ReportCredit: GRANTED only, bill YYYY-MM, an APPLIED event with actor BILLING_ACTOR.\n- withdraw(credit_id: str, reason: str) -> ReportCredit: GRANTED only, reason required, a WITHDRAWN event.\n- record_disclosure(advisory: str, disclosed_on: date) -> List[ReportCredit]: every PENDING credit of the advisory gets advisory_disclosed and an ADVISORY_DISCLOSED event, and those credits are returned. The others are untouched.\n\nErrors in erp_devops.service.credits.exceptions (credit_errors.py, re-exported by a sorted __all__): SECreditError(Exception), SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditReasonMissingError, SECreditScheduleMissingError, SECreditTransitionError, SECreditUnknownError.\n\nerp_devops.service.credits.credit_services.CreditServices(config: CreditsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None), with these attributes:\n- config\n- repository: ReportCreditRepository(Path(config.path))\n- report_credit_service: ReportCreditService\n- logger",
    "wave": 4
  },
  {
    "id": "K15",
    "title": "Front end: report credits routes",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06",
      "K12",
      "K13"
    ],
    "files": [
      "frontend/devops/src/views/credits/creditRoutes.ts",
      "frontend/devops/src/router/createDevopsRouter.ts"
    ],
    "brief": "Register the two screens of the ticket, [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md) and [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md), as the interface pins:\n- `creditRoutes.ts` lazy-loads both views, with the meta roles the guard `src/router/requireRole.ts` reads.\n- `createDevopsRouter.ts` appends `creditRoutes` after `routes`.\n\n`src/router/routes.ts`, `src/navigation/items.ts` and `src/shell/AppShell.vue` are held by the open ticket T1.32 and must not be touched. So the menu entry 'DevOps agents › Report credits' is left as a follow-up (plan assumption), and the screens are reached by their URLs and by Open ›.\n\nThen run the Playwright tests of K06 against the images of `compose.e2e.yaml` and make them pass. Fix only the files of this task. If a view must change, report it in `blocked_by` for K12 or K13 (TKT-19).\n\nAlso: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md).\n\nInterface (the tests and the code meet on it): Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):\n- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.\n- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=<credit_id> scrolls to that row and focuses it.\nBoth views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).\n\nAPI used, stood in by e2e/fixtures/reportCreditsApi.ts:\n- GET /v1/me\n- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\n- Problems as application/problem+json {type, title, status, detail, code, reference, action}.\nCredit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.\n\nS-F25-27 (ReportCreditsView) data-testids:\n- 'credits-kpis': Pending, Granted, Applied this year, Total.\n- 'credits-table', with rows 'credit-row-<credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.\n- Row buttons:\n  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.\n  - 'credit-open-report': maintainer and administrator.\n- Dialogs:\n  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.\n  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.\n- States:\n  - 'credits-loading': aria-busy=\"true\", placeholders for the headings and the table.\n  - 'credits-empty': no credit yet, with a link to /report-a-bug.\n  - 'credits-error': role=\"alert\", the D122 title, why, action and reference, and a Retry button 'credits-retry'.\n  - 'credits-offline': role=\"status\". The screen reloads when the network is back.\n  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.\n- A refused credit's reason cell shows the earlier report or what is missing.\n\nS-F25-L18 (ReportCreditsListView) data-testids:\n- 'credits-list-kpis': count, needs attention = pending, new this month.\n- 'credits-list-facets': company, severity and state, with counts.\n- 'credits-list-views': All, Needs attention, Recently changed.\n- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-<credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=<id>.\n- 'credits-list-count': \"n of N results\", aria-live=\"polite\".\n- 'credits-list-chips': each chip has its remove button.\n- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').\n- 'credits-list-more': the next page.\n\nSeverity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).",
    "done_when": "`pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts credits` passes.",
    "interface": "Routes (frontend/devops/src/views/credits/creditRoutes.ts, `export const creditRoutes: RouteRecordRaw[]`, appended in src/router/createDevopsRouter.ts as `routes: [...routes, ...creditRoutes]`):\n- '/report-credits', name 'report-credits', goes to ReportCreditsListView.vue (S-F25-L18), with meta { titleKey: 'creditsList.title', roles: ['maintainer', 'administrator', 'owner'] }.\n- '/report-credits/review', name 'report-credits-review', goes to ReportCreditsView.vue (S-F25-27), with meta { titleKey: 'credits.title', roles: ['maintainer', 'administrator', 'owner'] }. The optional query ?credit=<credit_id> scrolls to that row and focuses it.\nBoth views read their data through useReportCreditsStore (src/stores/reportCredits.ts) and the roles from the currentRoles store (GET /v1/me answers {roles}).\n\nAPI used, stood in by e2e/fixtures/reportCreditsApi.ts:\n- GET /v1/me\n- GET /v1/report-credits?company&severity&state&view&sort&descending&cursor&limit, answering {items, next_cursor, total, facets, summary: {count, pending, granted, applied_this_year, new_this_month, total_amount, currency}}\n- POST /v1/report-credits/{id}/grant {reason}\n- POST /v1/report-credits/{id}/refuse {reason}\n- Problems as application/problem+json {type, title, status, detail, code, reference, action}.\nCredit items have: credit_id, report, fault, company, severity ('critical'|'high'|'normal'|'low'), amount (decimal string), currency, reason, bill ('YYYY-MM'|null), state ('pending'|'granted'|'refused'|'applied'|'withdrawn'), advisory, advisory_disclosed, reported_at, updated_at, events. They never have owner.\n\nS-F25-27 (ReportCreditsView) data-testids:\n- 'credits-kpis': Pending, Granted, Applied this year, Total.\n- 'credits-table', with rows 'credit-row-<credit_id>'. Row cells: 'credit-report', 'credit-company', 'credit-severity', 'credit-amount', 'credit-reason', 'credit-bill', 'credit-state'.\n- Row buttons:\n  - 'credit-grant' and 'credit-refuse': maintainer only, Pending rows only.\n  - 'credit-open-report': maintainer and administrator.\n- Dialogs:\n  - 'credit-grant-dialog', with 'credit-grant-reason' and 'credit-grant-confirm'.\n  - 'credit-refuse-dialog', with 'credit-refuse-reason' and 'credit-refuse-confirm'. A failed request keeps the typed reason.\n- States:\n  - 'credits-loading': aria-busy=\"true\", placeholders for the headings and the table.\n  - 'credits-empty': no credit yet, with a link to /report-a-bug.\n  - 'credits-error': role=\"alert\", the D122 title, why, action and reference, and a Retry button 'credits-retry'.\n  - 'credits-offline': role=\"status\". The screen reloads when the network is back.\n  - 'credits-read-only': the marker of a row in a final state (refused, applied, withdrawn) and of the whole table when the user is no maintainer. The values are shown with no grant or refuse.\n- A refused credit's reason cell shows the earlier report or what is missing.\n\nS-F25-L18 (ReportCreditsListView) data-testids:\n- 'credits-list-kpis': count, needs attention = pending, new this month.\n- 'credits-list-facets': company, severity and state, with counts.\n- 'credits-list-views': All, Needs attention, Recently changed.\n- 'credits-list-table', with sortable column headers (Report, Company, Severity, Amount, Bill, State) and rows 'credits-list-row-<credit_id>'. Each row has 'credits-list-open', a link to /report-credits/review?credit=<id>.\n- 'credits-list-count': \"n of N results\", aria-live=\"polite\".\n- 'credits-list-chips': each chip has its remove button.\n- States: 'credits-list-loading', 'credits-list-empty', 'credits-list-no-result' (with 'credits-list-clear'), 'credits-list-error' (with 'credits-list-retry').\n- 'credits-list-more': the next page.\n\nSeverity labels in English: critical Critical, high High, normal Medium, low Low. Translations are in src/locales/{en,fr}/credits.json (keys credits.*) and src/locales/{en,fr}/creditsList.json (keys creditsList.*).",
    "wave": 4
  },
  {
    "id": "K16",
    "title": "Report credits router and the administrator role",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K14"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/credits/__init__.py",
      "backend/devops/src/erp_devops/api/v1/credits/report_credits_router.py",
      "backend/devops/src/erp_devops/api/role_guard.py"
    ],
    "brief": "Write `ReportCreditsRouter` in `api/v1/credits/`, a class with a `router` property, as `api/v1/budgets/budgets_router.py` is, and add `ADMINISTRATOR` to `RoleGuard`.\n\n- The router holds no business rule. It reads the query and body, calls `ReportCreditService`, and answers JSON without the owner (Hidden fields of [S-F25-L18](docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l18-report-credits.md)).\n- It limits an administrator to the company of `X-SimpleERP-Company`, because the administrator reads their company's credits ([UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md) Permissions).\n- Grant, refuse, create and record a disclosure are for the maintainer only (actions of [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md)).\n- The domain errors propagate to the problem handler, which K17 wires.\n\nThe router and rights tests of K05 (`tests/api/v1/credits/test_report_credits_router.py` and `test_report_credits_rights.py`) pass once K17 has wired the router. In this task, check them by building a small FastAPI application in a scratch session, never in a committed file.\n\nAlso: [BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md), [BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md) and [DevOps design](docs/technical/operations/devops.md). `api/` holds 4 of 5 Python files: add none there, only in `api/v1/credits/`.\n\nInterface (the tests and the code meet on it): erp_devops.api.role_guard.RoleGuard gains `ADMINISTRATOR: ClassVar[str] = \"administrator\"` and nothing else changes. Its header stays X-SimpleERP-Role, and a missing or unlisted role answers 403.\n\nerp_devops.api.v1.credits.report_credits_router.ReportCreditsRouter(service: ReportCreditService, logger: Optional[Logger] = None).\nClassVars:\n- COMPANY_HEADER = \"X-SimpleERP-Company\"\n- READERS = (RoleGuard.MAINTAINER, RoleGuard.ADMINISTRATOR, RoleGuard.OWNER)\n- DECIDERS = (RoleGuard.MAINTAINER,)\nThe property router -> APIRouter(tags=[\"Report credits\"]) has these routes:\n- GET /v1/report-credits (READERS). Query: company, severity, state, view, sort, descending, cursor, limit (1..200, default 50). Answers 200 {\"items\", \"next_cursor\", \"total\", \"facets\", \"summary\"}, where summary = ReportCreditSummary in JSON. An administrator is limited to the company of COMPANY_HEADER, whatever company is asked, and gets 403 without it.\n- GET /v1/report-credits/{credit_id} (READERS): 200 with the credit, without \"owner\". 404 problem when unknown, or of another company for an administrator.\n- POST /v1/report-credits (DECIDERS). The body is a ReportConfirmation in JSON. Answers 201 {\"outcome\", \"earned\", \"credit\" (or null, without owner), \"reason\", \"earlier_report\"}. 409 problem when the company claims the fault twice; 422 problem on an invalid body.\n- POST /v1/report-credits/{credit_id}/grant (DECIDERS) with body {\"reason\": str}: 200 with the credit. 409 when not pending or the advisory is not disclosed, 404 when unknown, 422 for a blank reason.\n- POST /v1/report-credits/{credit_id}/refuse (DECIDERS) with body {\"reason\": str}: 200 with the credit, and 409, 404 or 422 as for grant.\n- POST /v1/report-credit-advisories/{advisory}/disclosure (DECIDERS) with body {\"disclosed_on\": \"YYYY-MM-DD\"}: 200 {\"items\": [credits]}.\nProblems are application/problem+json with exactly the keys action, code, detail, reference, status, title and type, and the code DEVOPS-REQUEST-01.\n\nWiring:\n- AppFactory.build() builds CreditServices(self.config.credits, logger=self.logger), sets application.state.report_credit_service, and includes ReportCreditsRouter(services.report_credit_service, self.logger).router.\n- AppFactory.TAGS gains {\"name\": \"Report credits\", \"description\": \"The credits earned by confirmed reports (E-F25-18).\"}.\n- OperationProblemHandler.ANSWERS gains, all with ProblemHandler.REQUEST_CODE:\n  - SECreditUnknownError: 404\n  - SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditScheduleMissingError, SECreditTransitionError: 409\n  - SECreditReasonMissingError: 422\n- INVALID_REQUESTS gains SEInvalidReportConfirmationException and SEInvalidReportCreditQueryException (422).\n- backend/devops/conf/app.yaml gains:\ncredits:\n  path: data/report_credits.jsonl\n  currency: EUR\n  schedule: {}\n- backend/devops/tests/api/openapi_before.json is written again from AppFactory(DevopsConfig()).build().openapi(), with sorted keys and a two-space indent.\n\nService, models and config as pinned by K01, K02 and K04.",
    "done_when": "`uv run mypy backend/devops/src` and `uv run ruff check backend/devops/src/erp_devops/api` pass, the existing `uv run --package devops pytest backend/devops/tests/api/v1/budgets backend/devops/tests/api/v1/costs -n 2` still pass, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "erp_devops.api.role_guard.RoleGuard gains `ADMINISTRATOR: ClassVar[str] = \"administrator\"` and nothing else changes. Its header stays X-SimpleERP-Role, and a missing or unlisted role answers 403.\n\nerp_devops.api.v1.credits.report_credits_router.ReportCreditsRouter(service: ReportCreditService, logger: Optional[Logger] = None).\nClassVars:\n- COMPANY_HEADER = \"X-SimpleERP-Company\"\n- READERS = (RoleGuard.MAINTAINER, RoleGuard.ADMINISTRATOR, RoleGuard.OWNER)\n- DECIDERS = (RoleGuard.MAINTAINER,)\nThe property router -> APIRouter(tags=[\"Report credits\"]) has these routes:\n- GET /v1/report-credits (READERS). Query: company, severity, state, view, sort, descending, cursor, limit (1..200, default 50). Answers 200 {\"items\", \"next_cursor\", \"total\", \"facets\", \"summary\"}, where summary = ReportCreditSummary in JSON. An administrator is limited to the company of COMPANY_HEADER, whatever company is asked, and gets 403 without it.\n- GET /v1/report-credits/{credit_id} (READERS): 200 with the credit, without \"owner\". 404 problem when unknown, or of another company for an administrator.\n- POST /v1/report-credits (DECIDERS). The body is a ReportConfirmation in JSON. Answers 201 {\"outcome\", \"earned\", \"credit\" (or null, without owner), \"reason\", \"earlier_report\"}. 409 problem when the company claims the fault twice; 422 problem on an invalid body.\n- POST /v1/report-credits/{credit_id}/grant (DECIDERS) with body {\"reason\": str}: 200 with the credit. 409 when not pending or the advisory is not disclosed, 404 when unknown, 422 for a blank reason.\n- POST /v1/report-credits/{credit_id}/refuse (DECIDERS) with body {\"reason\": str}: 200 with the credit, and 409, 404 or 422 as for grant.\n- POST /v1/report-credit-advisories/{advisory}/disclosure (DECIDERS) with body {\"disclosed_on\": \"YYYY-MM-DD\"}: 200 {\"items\": [credits]}.\nProblems are application/problem+json with exactly the keys action, code, detail, reference, status, title and type, and the code DEVOPS-REQUEST-01.\n\nWiring:\n- AppFactory.build() builds CreditServices(self.config.credits, logger=self.logger), sets application.state.report_credit_service, and includes ReportCreditsRouter(services.report_credit_service, self.logger).router.\n- AppFactory.TAGS gains {\"name\": \"Report credits\", \"description\": \"The credits earned by confirmed reports (E-F25-18).\"}.\n- OperationProblemHandler.ANSWERS gains, all with ProblemHandler.REQUEST_CODE:\n  - SECreditUnknownError: 404\n  - SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditScheduleMissingError, SECreditTransitionError: 409\n  - SECreditReasonMissingError: 422\n- INVALID_REQUESTS gains SEInvalidReportConfirmationException and SEInvalidReportCreditQueryException (422).\n- backend/devops/conf/app.yaml gains:\ncredits:\n  path: data/report_credits.jsonl\n  currency: EUR\n  schedule: {}\n- backend/devops/tests/api/openapi_before.json is written again from AppFactory(DevopsConfig()).build().openapi(), with sorted keys and a two-space indent.\n\nService, models and config as pinned by K01, K02 and K04.",
    "wave": 5
  },
  {
    "id": "K17",
    "title": "Wiring: app factory, problem codes, conf/app.yaml and the OpenAPI snapshot",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K09",
      "K16"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py",
      "backend/devops/conf/app.yaml",
      "backend/devops/tests/api/openapi_before.json"
    ],
    "brief": "Wire the report credits into the devops application as the interface pins:\n- `AppFactory.build()` builds `CreditServices` from `self.config.credits`, sets `application.state.report_credit_service`, and includes the router of `ReportCreditsRouter`. Add the tag `Report credits` to `TAGS`, and update the router count in the INFO log.\n- Add the credit errors to `OperationProblemHandler.ANSWERS`, and the two model bases to `INVALID_REQUESTS`.\n- Write out the `credits` section with every default in `backend/devops/conf/app.yaml`, keeping the schedule empty: the TICKET.md assumption says the maintainers publish the amounts and the ticket fixes none ([BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md) Configurable).\n- Write `backend/devops/tests/api/openapi_before.json` again from the built application (sorted keys, two-space indent), so that `tests/api/test_openapi.py` passes.\n\nAll of K05's tests must pass: `tests/api/v1/credits/` and `tests/conf/credits/`.\n\nAlso: [UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md), [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md), [S-F25-27](docs/specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-27-report-credits.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md) and [DevOps design](docs/technical/operations/devops.md).\n\nInterface (the tests and the code meet on it): erp_devops.api.role_guard.RoleGuard gains `ADMINISTRATOR: ClassVar[str] = \"administrator\"` and nothing else changes. Its header stays X-SimpleERP-Role, and a missing or unlisted role answers 403.\n\nerp_devops.api.v1.credits.report_credits_router.ReportCreditsRouter(service: ReportCreditService, logger: Optional[Logger] = None).\nClassVars:\n- COMPANY_HEADER = \"X-SimpleERP-Company\"\n- READERS = (RoleGuard.MAINTAINER, RoleGuard.ADMINISTRATOR, RoleGuard.OWNER)\n- DECIDERS = (RoleGuard.MAINTAINER,)\nThe property router -> APIRouter(tags=[\"Report credits\"]) has these routes:\n- GET /v1/report-credits (READERS). Query: company, severity, state, view, sort, descending, cursor, limit (1..200, default 50). Answers 200 {\"items\", \"next_cursor\", \"total\", \"facets\", \"summary\"}, where summary = ReportCreditSummary in JSON. An administrator is limited to the company of COMPANY_HEADER, whatever company is asked, and gets 403 without it.\n- GET /v1/report-credits/{credit_id} (READERS): 200 with the credit, without \"owner\". 404 problem when unknown, or of another company for an administrator.\n- POST /v1/report-credits (DECIDERS). The body is a ReportConfirmation in JSON. Answers 201 {\"outcome\", \"earned\", \"credit\" (or null, without owner), \"reason\", \"earlier_report\"}. 409 problem when the company claims the fault twice; 422 problem on an invalid body.\n- POST /v1/report-credits/{credit_id}/grant (DECIDERS) with body {\"reason\": str}: 200 with the credit. 409 when not pending or the advisory is not disclosed, 404 when unknown, 422 for a blank reason.\n- POST /v1/report-credits/{credit_id}/refuse (DECIDERS) with body {\"reason\": str}: 200 with the credit, and 409, 404 or 422 as for grant.\n- POST /v1/report-credit-advisories/{advisory}/disclosure (DECIDERS) with body {\"disclosed_on\": \"YYYY-MM-DD\"}: 200 {\"items\": [credits]}.\nProblems are application/problem+json with exactly the keys action, code, detail, reference, status, title and type, and the code DEVOPS-REQUEST-01.\n\nWiring:\n- AppFactory.build() builds CreditServices(self.config.credits, logger=self.logger), sets application.state.report_credit_service, and includes ReportCreditsRouter(services.report_credit_service, self.logger).router.\n- AppFactory.TAGS gains {\"name\": \"Report credits\", \"description\": \"The credits earned by confirmed reports (E-F25-18).\"}.\n- OperationProblemHandler.ANSWERS gains, all with ProblemHandler.REQUEST_CODE:\n  - SECreditUnknownError: 404\n  - SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditScheduleMissingError, SECreditTransitionError: 409\n  - SECreditReasonMissingError: 422\n- INVALID_REQUESTS gains SEInvalidReportConfirmationException and SEInvalidReportCreditQueryException (422).\n- backend/devops/conf/app.yaml gains:\ncredits:\n  path: data/report_credits.jsonl\n  currency: EUR\n  schedule: {}\n- backend/devops/tests/api/openapi_before.json is written again from AppFactory(DevopsConfig()).build().openapi(), with sorted keys and a two-space indent.\n\nService, models and config as pinned by K01, K02 and K04.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes (credits, conf, openapi and every existing test), `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "erp_devops.api.role_guard.RoleGuard gains `ADMINISTRATOR: ClassVar[str] = \"administrator\"` and nothing else changes. Its header stays X-SimpleERP-Role, and a missing or unlisted role answers 403.\n\nerp_devops.api.v1.credits.report_credits_router.ReportCreditsRouter(service: ReportCreditService, logger: Optional[Logger] = None).\nClassVars:\n- COMPANY_HEADER = \"X-SimpleERP-Company\"\n- READERS = (RoleGuard.MAINTAINER, RoleGuard.ADMINISTRATOR, RoleGuard.OWNER)\n- DECIDERS = (RoleGuard.MAINTAINER,)\nThe property router -> APIRouter(tags=[\"Report credits\"]) has these routes:\n- GET /v1/report-credits (READERS). Query: company, severity, state, view, sort, descending, cursor, limit (1..200, default 50). Answers 200 {\"items\", \"next_cursor\", \"total\", \"facets\", \"summary\"}, where summary = ReportCreditSummary in JSON. An administrator is limited to the company of COMPANY_HEADER, whatever company is asked, and gets 403 without it.\n- GET /v1/report-credits/{credit_id} (READERS): 200 with the credit, without \"owner\". 404 problem when unknown, or of another company for an administrator.\n- POST /v1/report-credits (DECIDERS). The body is a ReportConfirmation in JSON. Answers 201 {\"outcome\", \"earned\", \"credit\" (or null, without owner), \"reason\", \"earlier_report\"}. 409 problem when the company claims the fault twice; 422 problem on an invalid body.\n- POST /v1/report-credits/{credit_id}/grant (DECIDERS) with body {\"reason\": str}: 200 with the credit. 409 when not pending or the advisory is not disclosed, 404 when unknown, 422 for a blank reason.\n- POST /v1/report-credits/{credit_id}/refuse (DECIDERS) with body {\"reason\": str}: 200 with the credit, and 409, 404 or 422 as for grant.\n- POST /v1/report-credit-advisories/{advisory}/disclosure (DECIDERS) with body {\"disclosed_on\": \"YYYY-MM-DD\"}: 200 {\"items\": [credits]}.\nProblems are application/problem+json with exactly the keys action, code, detail, reference, status, title and type, and the code DEVOPS-REQUEST-01.\n\nWiring:\n- AppFactory.build() builds CreditServices(self.config.credits, logger=self.logger), sets application.state.report_credit_service, and includes ReportCreditsRouter(services.report_credit_service, self.logger).router.\n- AppFactory.TAGS gains {\"name\": \"Report credits\", \"description\": \"The credits earned by confirmed reports (E-F25-18).\"}.\n- OperationProblemHandler.ANSWERS gains, all with ProblemHandler.REQUEST_CODE:\n  - SECreditUnknownError: 404\n  - SECreditAdvisoryNotDisclosedError, SECreditClaimedTwiceError, SECreditNotEarnedError, SECreditScheduleMissingError, SECreditTransitionError: 409\n  - SECreditReasonMissingError: 422\n- INVALID_REQUESTS gains SEInvalidReportConfirmationException and SEInvalidReportCreditQueryException (422).\n- backend/devops/conf/app.yaml gains:\ncredits:\n  path: data/report_credits.jsonl\n  currency: EUR\n  schedule: {}\n- backend/devops/tests/api/openapi_before.json is written again from AppFactory(DevopsConfig()).build().openapi(), with sorted keys and a two-space indent.\n\nService, models and config as pinned by K01, K02 and K04.",
    "wave": 6
  },
  {
    "id": "K18",
    "title": "README of the devops service",
    "agent": "doc-writer",
    "depends_on": [
      "K17"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update `backend/devops/README.md` with the report credits (TKT-29, the `readme` skill), keeping the shape of the root README.\n- Business logic: credits only for confirmed first reports of a fault, none for duplicates, reports that cannot be reproduced or second claims, and the earlier timestamp wins ([BR-F25-20](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-20-credits-go-to-confirmed-non-duplicate-reports-only.md), [BR-F25-03](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md)). The amount comes from the published schedule by triage severity ([BR-F25-14](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md)). A vulnerability report waits for its advisory's disclosure ([BR-F25-15](docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md)). Say why a company needs this ([UC-F25-27](docs/specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-27-receive-credits-for-confirmed-reports.md), [D544](docs/specs/06-decisions/f25-devops-agents/d544-benchmark-gaps-f25-devops-agents.md)).\n- How it works: link each step to its file (models/credits, storage/credits, service/credits, api/v1/credits, the `credits` section of conf/app.yaml), and extend the Mermaid diagram with the credit lifecycle of [E-F25-18](docs/specs/02-functional/f25-devops-agents/data/e-f25-18-report-credit.md).\n- Configuration: the `credits` section.\n- Structure: the tree.\n- Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.\n\nDo not touch `backend/README.md` (a container redrawn by `ticket_tree.py integrate`) or `frontend/devops/README.md` (held by T1.32). Also: [D438](docs/specs/06-decisions/technical/d438-repository-layout.md) and [repository layout](docs/technical/architecture/repository-layout.md).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 7
  }
]
```

</details>
