# T1.49: Endpoints return Pydantic models, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md)
- [the conventions page](../../technical/architecture/conventions.md)
- [📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md)
- [📜 D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md)
- [📜 D577](../../specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
<!-- /ticket:specs -->

## Summary

T1.49 applies D587 to backend/devops: every endpoint returns a Pydantic model of erp_models (or a List of one), and only a 204 endpoint returns None. Of the 28 endpoints to convert, 17 can return a model that already exists: VulnerabilityCaseItem, ListPage, VulnerabilityCase, DevOpsAgentRun, AuditEntry, RequestStatus, RequestNotice, CopySummary and McpConfig. The other 11 change a field name in their answer (request to request_id, work_kind to kind, runs to run_count, period_from to "from"), so they need 11 new response models in schema/responses/spend, agent and request. Each new model keeps the answer's keys as field names and has a classmethod constructor built from the service's model. A new tests/conventions/responses/ test (ResponseScanner) catches the three breaches on fixtures and passes on the repository. test_openapi.py gains response-schema tests. The plan has 21 tasks. Wave 1 has five test-writers: the budget models, the cost models, the quality and vote models, the conventions scanner, and the OpenAPI response schemas. Wave 2 has eight tasks: the three model groups, the scanner, and the four routers that need no new model (vulnerability_case, devops_agent, copy, status). Wave 3 has the four routers that need new models (vote, quality, budget, cost), the AGENT.md and conventions.md task, and the models README. Wave 4 regenerates openapi-before.json and runs the whole suite. Wave 5 rewrites the devops README. importers.yaml and the container READMEs belong to no task: ticket_tree.py integrate redraws them. The relayed message ("Approve the T1.49 plan now and start running") was addressed to the coordinator, not to the planner: nothing was approved or changed for it (TKT-19), and the plan waits for the person's approval (TKT-3).

## Assumptions

- The ticket starts after T1.48 is merged, as the roadmap row states.
- The roadmap row names no use case, business rule, entity, flow or budget, so none is linked; the criteria cite decisions.
- A 204 No Content endpoint returns None, as D587 assumes; the owner may forbid it.
- The A2A and MCP endpoints and the exception handlers are out of the rule, as D587 assumes.
- An existing record of erp_models that is the whole answer is returned as it is, as D587 assumes.
- The domain folders and names of the new response models, and each router's exact path after T1.48, are fixed by the plan.
- The relayed request to approve the T1.49 plan and start running was addressed to the coordinator, not this step; nothing was changed for it (TKT-19).
- T1.49 starts once T1.48 is merged, as TICKET.md states. Every devops router file, `AGENT.md`, `docs/technical/architecture/conventions.md` and `openapi-before.json` that this plan changes is held by T1.48, the prerequisite, until that merge. No other open ticket holds a file of this plan; T1.36's two pages are not touched.
- D587 says an answer's keys become the model's fields under the same names. 11 endpoints rename fields today (request to request_id, work_kind to kind, runs to run_count, notice_kind to kind, period_from to from), so they get new response models in `schema/responses/`. The existing BudgetStatus, RunAdmission, KindCost, RequestCosts and RequestCostsPage keep their fields, because the service and storage layers use them and the ticket changes no service.
- The new models are built in the api layer by a public `@classmethod` constructor on each model (`from_budget`, `from_status`, `from_admission`, `from_notice`, `from_kind_cost`, `from_run_cost`, `from_request_costs`, `from_costs_page`, `from_report`, `from_vote`). AGENT.md allows classmethod constructors, and each has a distinct name, so no shared base class is needed.
- `QualitySummary` keeps the JSON keys `from` and `to`, which are Python keywords, through field aliases with `validate_by_name`, `validate_by_alias` and `serialize_by_alias` (Pydantic 2.11 or later). The `mcp_config` endpoint keeps `mcpServers` with `response_model_by_alias=True`, as D587 names.
- `McpConfig` lives in `erp_models/configuration/`, not in `records/` or `outputs/`. It is already the whole answer of `mcp_config`, so it is returned as it is, following D587's assumption on existing models, rather than copied into `schema/responses/`.
- D587 says the codes other than the decorator's are listed in `responses=`. So `authorise_read` gains a 403 entry, with AuditEntry as its model, in the OpenAPI document. This documents an existing behaviour, and it is the only change outside the response schemas besides the typed schemas themselves.
- The new models accept naive or aware datetimes and keep decimals as `Decimal(str(value))` with no rounding. That way the JSON bodies stay exactly as today, and FastAPI's re-validation of a returned model's JSON dump always succeeds.
- The conventions scanner works on the syntax tree. It resolves a return annotation by importing the `erp_models` module it comes from and checking that the name is a `BaseModel`. It leaves out `api/a2a_agent/`, the `*_mcp_server/` folders and `api/exception_handlers/`, as D587 assumes, and lives in a new folder `tests/conventions/responses/`, as the tag and router tests do.
- The new OpenAPI checks go into the existing `backend/devops/tests/api/test_openapi.py`, not into the per-router test folders, some of which are at the five-file limit (`tests/api/v1/github/vulnerability_case`). The existing endpoint tests already pin the JSON bodies and are not changed.
- `backend/models/importers.yaml` and the container READMEs (`backend/README.md`) belong to no task: `ticket_tree.py integrate` redraws them (TKT-16, TKT-29).
- The relayed user message, "Approve the T1.49 plan now and start running", was addressed to the coordinator, not to the planner. Approval is the person's step (TKT-3), so nothing was approved or changed for it (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05) | 5 of 5 |
| 2 | [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13) | 8 of 8 |
| 3 | [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K19](#k19), [K21](#k21) | 6 of 6 |
| 4 | [K18](#k18) | 1 of 1 |
| 5 | [K20](#k20) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the spend budget response models | 🧪 test-writer | none | [K06](#k06) |
| 1 | [K02](#k02) Tests of the spend cost response models | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K03](#k03) Tests of the quality summary and vote receipt models | 🧪 test-writer | none | [K08](#k08) |
| 1 | [K04](#k04) Conventions test: every endpoint returns a model | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K05](#k05) OpenAPI tests: each endpoint answers its model | 🧪 test-writer | none | [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) |
| 2 | [K06](#k06) Spend budget response models | 🐍 implementer | [K01](#k01) | [K16](#k16), [K21](#k21) |
| 2 | [K07](#k07) Spend cost response models | 🐍 implementer | [K02](#k02) | [K17](#k17), [K21](#k21) |
| 2 | [K08](#k08) Quality summary and vote receipt models | 🐍 implementer | [K03](#k03) | [K14](#k14), [K15](#k15), [K21](#k21) |
| 2 | [K09](#k09) ResponseScanner of the conventions test | 🐍 implementer | [K04](#k04) | [K19](#k19), [K18](#k18) |
| 2 | [K10](#k10) Vulnerability-case endpoints return their models | 🐍 implementer | [K05](#k05) | [K18](#k18) |
| 2 | [K11](#k11) Agent-run endpoints return their models | 🐍 implementer | [K05](#k05) | [K18](#k18) |
| 2 | [K12](#k12) Copy endpoints return their models | 🐍 implementer | [K05](#k05) | [K18](#k18) |
| 2 | [K13](#k13) Request-status endpoints return their models | 🐍 implementer | [K05](#k05) | [K18](#k18) |
| 3 | [K14](#k14) Vote endpoints return a model or nothing | 🐍 implementer | [K05](#k05), [K08](#k08) | [K18](#k18) |
| 3 | [K15](#k15) Quality endpoint returns QualitySummary | 🐍 implementer | [K05](#k05), [K08](#k08) | [K18](#k18) |
| 3 | [K16](#k16) Budget endpoints return their models | 🐍 implementer | [K05](#k05), [K06](#k06) | [K18](#k18) |
| 3 | [K17](#k17) Cost endpoints return their models | 🐍 implementer | [K05](#k05), [K07](#k07) | [K18](#k18) |
| 3 | [K19](#k19) AGENT.md and the conventions page state D587 | 📝 doc-writer | [K09](#k09) | none |
| 3 | [K21](#k21) README and graph of the models library | 📝 doc-writer | [K06](#k06), [K07](#k07), [K08](#k08) | none |
| 4 | [K18](#k18) Regenerate the devops OpenAPI snapshot | 🐍 implementer | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) | [K20](#k20) |
| 5 | [K20](#k20) README and graph of devops | 📝 doc-writer | [K18](#k18) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the spend budget response models"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the spend cost response models"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the quality summary and vote receipt models"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Conventions test: every endpoint returns a model"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>OpenAPI tests: each endpoint answers its model"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K06["K06 · 🐍 implementer<br/>Spend budget response models"]:::implementer
    K07["K07 · 🐍 implementer<br/>Spend cost response models"]:::implementer
    K08["K08 · 🐍 implementer<br/>Quality summary and vote receipt models"]:::implementer
    K09["K09 · 🐍 implementer<br/>ResponseScanner of the conventions test"]:::implementer
    K10["K10 · 🐍 implementer<br/>Vulnerability-case endpoints return their models"]:::implementer
    K11["K11 · 🐍 implementer<br/>Agent-run endpoints return their models"]:::implementer
    K12["K12 · 🐍 implementer<br/>Copy endpoints return their models"]:::implementer
    K13["K13 · 🐍 implementer<br/>Request-status endpoints return their models"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K14["K14 · 🐍 implementer<br/>Vote endpoints return a model or nothing"]:::implementer
    K15["K15 · 🐍 implementer<br/>Quality endpoint returns QualitySummary"]:::implementer
    K16["K16 · 🐍 implementer<br/>Budget endpoints return their models"]:::implementer
    K17["K17 · 🐍 implementer<br/>Cost endpoints return their models"]:::implementer
    K19["K19 · 📝 doc-writer<br/>AGENT.md and the conventions page state D587"]:::doc_writer
    K21["K21 · 📝 doc-writer<br/>README and graph of the models library"]:::doc_writer
  end
  subgraph W4["Wave 4"]
    direction TB
    K18["K18 · 🐍 implementer<br/>Regenerate the devops OpenAPI snapshot"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K20["K20 · 📝 doc-writer<br/>README and graph of devops"]:::doc_writer
  end
  K01 --> K06
  K02 --> K07
  K03 --> K08
  K04 --> K09
  K05 --> K10
  K05 --> K11
  K05 --> K12
  K05 --> K13
  K05 --> K14
  K08 --> K14
  K05 --> K15
  K08 --> K15
  K05 --> K16
  K06 --> K16
  K05 --> K17
  K07 --> K17
  K09 --> K19
  K06 --> K21
  K07 --> K21
  K08 --> K21
  K09 --> K18
  K10 --> K18
  K11 --> K18
  K12 --> K18
  K13 --> K18
  K14 --> K18
  K15 --> K18
  K16 --> K18
  K17 --> K18
  K18 --> K20
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the spend budget response models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/schema/responses/spend/budget_version/test_budget_version.py`
- `backend/models/tests/schema/responses/spend/request_budget_status/test_request_budget_status.py`
- `backend/models/tests/schema/responses/spend/request_run_admission/test_request_run_admission.py`
- `backend/models/tests/schema/responses/spend/budget_notice_item/test_budget_notice_item.py`
- `backend/models/tests/schema/responses/spend/budget_notice_page/test_budget_notice_page.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/models/tests/schema/responses/spend/budget_version backend/models/tests/schema/responses/spend/request_budget_status backend/models/tests/schema/responses/spend/request_run_admission backend/models/tests/schema/responses/spend/budget_notice_item backend/models/tests/schema/responses/spend/budget_notice_page` collects every test, and the only errors are imports of the pinned modules not written yet, which the hand-off reports.

**Brief:**

Write, before the code, the tests of the five new response models that the budget endpoints of `backend/devops/src/erp_devops/api/v1/spend/budget.py` will return, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md): one model per answer, the dictionary's keys as fields under the same names, in `backend/models/src/erp_models/schema/responses/spend/` (docs/technical/architecture/repository-layout.md, the `schema/responses/<domain>/` kind). Each file has one `Test<Model>` class with the six tests of AGENT.md (`test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`) and a test of its classmethod constructor when it has one, built from a real source model (RequestBudget, BudgetStatus, RunAdmission, BudgetNotice), never a mock. Use `pytest.raises` with the precise exception and `pytest.mark.parametrize` for the bad values. Also test that each model validates its own `model_dump(mode="json")` back to an equal model, because FastAPI re-validates the JSON dump of a returned model. Follow the precedent of `backend/models/tests/schema/responses/spend/budget_status/test_budget_status.py`. No docstrings, banners or import comments in tests; no `__init__.py`.

Interface (the tests and the code meet on it): Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra="forbid", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator("<field>", mode="before")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:
- `None` becomes the default of a field that has one, and is refused for a required field.
- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN`/`<FIELD>_MAX` ClassVars.
- Texts must be `str`. They are stripped and refused when empty.
- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.
- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.
- Enums accept the member or its value.
- A nested model accepts the model or a `dict` of its fields.
- A list must be a `list`.

The exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`, and callers import them from the `exceptions` package. A classmethod constructor sits under the "Publicly Exposed Methods" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode="json")` back to an equal model.

Models (package `erp_models.schema.responses.spend`):

1. `budget_version.budget_version.BudgetVersion`.
   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`, `AMOUNT_EUR_MIN: ClassVar[Decimal] = Decimal("0.01")`.
   - Fields: `request_id: int` (required, >= REQUEST_ID_MIN), `amount_eur: Decimal` (required, >= AMOUNT_EUR_MIN), `set_by: str` (required), `set_at: datetime` (required).
   - Exceptions (`budget_version.exceptions`): `SEInvalidBudgetVersionException`, `SEBudgetVersionInvalidAmountEur`, `SEBudgetVersionInvalidRequestId`, `SEBudgetVersionInvalidSetAt`, `SEBudgetVersionInvalidSetBy`.
   - `@classmethod def from_budget(cls, budget: RequestBudget) -> BudgetVersion`: `request_id=budget.request`, the other fields as they are (`RequestBudget` from `erp_models.records.spend.request_budget.request_budget`).

2. `request_budget_status.request_budget_status.RequestBudgetStatus`.
   - ClassVars: `REQUEST_ID_MIN = 1`, `AMOUNT_EUR_MIN = Decimal("0.01")`, `SPENT_EUR_MIN = Decimal("0")`, `SHARE_PCT_MIN = Decimal("0")`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`.
   - Fields: `request_id: int` (required), `amount_eur: Optional[Decimal] = None` (>= AMOUNT_EUR_MIN when given), `spent_eur: Decimal` (required, >= SPENT_EUR_MIN), `share_pct: Decimal = Decimal("0")` (>= SHARE_PCT_MIN), `state: BudgetState = BudgetState.WITHIN` (`BudgetState` from `erp_models.schema.responses.spend.budget_status.enums`), `thresholds_reached: List[int] = Field(default_factory=list, ...)` (each a whole number from THRESHOLD_PCT_MIN to THRESHOLD_PCT_MAX, `bool` refused).
   - Exceptions: `SEInvalidRequestBudgetStatusException`, `SERequestBudgetStatusInvalidAmountEur`, `SERequestBudgetStatusInvalidRequestId`, `SERequestBudgetStatusInvalidSharePct`, `SERequestBudgetStatusInvalidSpentEur`, `SERequestBudgetStatusInvalidState`, `SERequestBudgetStatusInvalidThresholdsReached`.
   - `@classmethod def from_status(cls, status: BudgetStatus) -> RequestBudgetStatus`: `request_id=status.request`, the other fields as they are (`BudgetStatus` from `erp_models.schema.responses.spend.budget_status.budget_status`).

3. `request_run_admission.request_run_admission.RequestRunAdmission`.
   - ClassVars: `REQUEST_ID_MIN = 1`, `TURN_LIMIT_MIN = 1`.
   - Fields: `request_id: int` (required), `kind: str` (required), `decision: AdmissionDecision` (required, from `erp_models.schema.responses.spend.run_admission.enums`), `turn_limit: Optional[int] = None` (>= TURN_LIMIT_MIN when given), `status: RequestBudgetStatus` (required).
   - Exceptions: `SEInvalidRequestRunAdmissionException`, `SERequestRunAdmissionInvalidDecision`, `SERequestRunAdmissionInvalidKind`, `SERequestRunAdmissionInvalidRequestId`, `SERequestRunAdmissionInvalidStatus`, `SERequestRunAdmissionInvalidTurnLimit`.
   - `@classmethod def from_admission(cls, admission: RunAdmission) -> RequestRunAdmission`: `request_id=admission.request`, `kind=admission.work_kind`, `decision` and `turn_limit` as they are, `status=RequestBudgetStatus.from_status(admission.status)` (`RunAdmission` from `erp_models.schema.responses.spend.run_admission.run_admission`).

4. `budget_notice_item.budget_notice_item.BudgetNoticeItem`.
   - ClassVars: `REQUEST_ID_MIN = 1`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`, `SPENT_EUR_MIN = Decimal("0")`, `AMOUNT_EUR_MIN = Decimal("0.01")`, `RECIPIENTS_DEFAULT: ClassVar[str] = "maintainers"`.
   - Fields: `request_id: int` (required), `kind: BudgetNoticeKind` (required, from `erp_models.records.spend.budget_notice.enums`), `threshold_pct: int` (required, MIN to MAX), `spent_eur: Decimal` (required), `amount_eur: Decimal` (required), `raised_at: datetime` (required), `recipients: str = RECIPIENTS_DEFAULT`.
   - Exceptions: `SEInvalidBudgetNoticeItemException`, `SEBudgetNoticeItemInvalidAmountEur`, `SEBudgetNoticeItemInvalidKind`, `SEBudgetNoticeItemInvalidRaisedAt`, `SEBudgetNoticeItemInvalidRecipients`, `SEBudgetNoticeItemInvalidRequestId`, `SEBudgetNoticeItemInvalidSpentEur`, `SEBudgetNoticeItemInvalidThresholdPct`.
   - `@classmethod def from_notice(cls, notice: BudgetNotice) -> BudgetNoticeItem`: `request_id=notice.request`, `kind=notice.notice_kind`, the other fields as they are (`BudgetNotice` from `erp_models.records.spend.budget_notice.budget_notice`).

5. `budget_notice_page.budget_notice_page.BudgetNoticePage`.
   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.
   - Fields: `items: List[BudgetNoticeItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.
   - Exceptions: `SEInvalidBudgetNoticePageException`, `SEBudgetNoticePageInvalidItems`, `SEBudgetNoticePageInvalidPage`, `SEBudgetNoticePageInvalidSize`, `SEBudgetNoticePageInvalidTotal`.
   - No classmethod.

Tests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor when there is one.

### <a id="k02"></a>K02: Tests of the spend cost response models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/schema/responses/spend/kind_cost_item/test_kind_cost_item.py`
- `backend/models/tests/schema/responses/spend/run_cost_item/test_run_cost_item.py`
- `backend/models/tests/schema/responses/spend/request_costs_item/test_request_costs_item.py`
- `backend/models/tests/schema/responses/spend/costs_page/test_costs_page.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/models/tests/schema/responses/spend/kind_cost_item backend/models/tests/schema/responses/spend/run_cost_item backend/models/tests/schema/responses/spend/request_costs_item backend/models/tests/schema/responses/spend/costs_page` collects every test, and the only errors are imports of the pinned modules not written yet, which the hand-off reports.

**Brief:**

Write, before the code, the tests of the four new response models that the cost endpoints of `backend/devops/src/erp_devops/api/v1/spend/cost.py` will return, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). The answer keeps the keys it has today (`request_id`, `kind`, `run_count`...), so the models carry them as fields, in `backend/models/src/erp_models/schema/responses/spend/` (docs/technical/architecture/repository-layout.md). Each file has one `Test<Model>` class with the six tests of AGENT.md and a test of its classmethod constructor. Build the constructor's source from real models (KindCost, RunCost, RequestCosts, RequestCostsPage), never a mock. Also test that the JSON dump of a model validates back to an equal model, and that a decimal keeps its digits: `cost_eur=Decimal("1.50")` dumps to "1.50" in mode json. Follow the precedent of `backend/models/tests/schema/responses/spend/kind_cost/test_kind_cost.py`. No docstrings, banners or import comments in tests; no `__init__.py`.

Interface (the tests and the code meet on it): Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra="forbid", frozen=True)`. Every field has `Field(description=...)` and one `@field_validator("<field>", mode="before")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:
- `None` becomes the default of a field that has one, and is refused for a required field.
- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.
- Texts must be `str`. They are stripped and refused when empty.
- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.
- A nested model accepts the model or a `dict` of its fields.
- A list must be a `list`.

The exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the "Publicly Exposed Methods" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode="json")` back to an equal model.

Models (package `erp_models.schema.responses.spend`):

1. `kind_cost_item.kind_cost_item.KindCostItem`.
   - ClassVars: `COST_EUR_MIN: ClassVar[Decimal] = Decimal("0")`, `RUN_COUNT_MIN: ClassVar[int] = 0`.
   - Fields: `kind: str` (required), `cost_eur: Decimal` (required), `run_count: int` (required).
   - Exceptions (`kind_cost_item.exceptions`): `SEInvalidKindCostItemException`, `SEKindCostItemInvalidCostEur`, `SEKindCostItemInvalidKind`, `SEKindCostItemInvalidRunCount`.
   - `@classmethod def from_kind_cost(cls, line: KindCost) -> KindCostItem`: `kind=line.work_kind`, `cost_eur=line.cost_eur`, `run_count=line.runs` (`KindCost` from `erp_models.schema.responses.spend.kind_cost.kind_cost`).

2. `run_cost_item.run_cost_item.RunCostItem`.
   - ClassVars: `REQUEST_ID_MIN = 1`, `COST_EUR_MIN = Decimal("0")`, `TURNS_MIN = 0`.
   - Fields: `run_id: str`, `request_id: int`, `kind: str`, `cost_eur: Decimal`, `turns: int` (all required).
   - Exceptions: `SEInvalidRunCostItemException`, `SERunCostItemInvalidCostEur`, `SERunCostItemInvalidKind`, `SERunCostItemInvalidRequestId`, `SERunCostItemInvalidRunId`, `SERunCostItemInvalidTurns`.
   - `@classmethod def from_run_cost(cls, run: RunCost) -> RunCostItem`: `run_id=run.run_id`, `request_id=run.request`, `kind=run.work_kind`, `cost_eur=run.cost_eur`, `turns=run.turns` (`RunCost` from `erp_models.records.spend.run_cost.run_cost`).

3. `request_costs_item.request_costs_item.RequestCostsItem`.
   - ClassVars: `REQUEST_ID_MIN = 1`, `TOTAL_EUR_MIN = Decimal("0")`.
   - Fields: `request_id: int` (required), `total_eur: Decimal` (required), `kinds: List[KindCostItem] = Field(default_factory=list, ...)`, `runs: List[RunCostItem] = Field(default_factory=list, ...)`.
   - Exceptions: `SEInvalidRequestCostsItemException`, `SERequestCostsItemInvalidKinds`, `SERequestCostsItemInvalidRequestId`, `SERequestCostsItemInvalidRuns`, `SERequestCostsItemInvalidTotalEur`.
   - `@classmethod def from_request_costs(cls, costs: RequestCosts) -> RequestCostsItem`: `request_id=costs.request`, `total_eur=costs.total_eur`, `kinds=[KindCostItem.from_kind_cost(line) for line in costs.kinds]`, `runs=[RunCostItem.from_run_cost(run) for run in costs.runs]` (`RequestCosts` from `erp_models.schema.responses.spend.request_costs.request_costs`).

4. `costs_page.costs_page.CostsPage`.
   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.
   - Fields: `items: List[RequestCostsItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.
   - Exceptions: `SEInvalidCostsPageException`, `SECostsPageInvalidItems`, `SECostsPageInvalidPage`, `SECostsPageInvalidSize`, `SECostsPageInvalidTotal`.
   - `@classmethod def from_costs_page(cls, costs_page: RequestCostsPage) -> CostsPage`: `items=[RequestCostsItem.from_request_costs(item) for item in costs_page.items]`, `page`, `size` and `total` as they are (`RequestCostsPage` from `erp_models.schema.responses.spend.request_costs_page.request_costs_page`).

Tests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip` and a test of the classmethod constructor.

### <a id="k03"></a>K03: Tests of the quality summary and vote receipt models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/schema/responses/agent/quality_summary/test_quality_summary.py`
- `backend/models/tests/schema/responses/request/vote_receipt/test_vote_receipt.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/models/tests/schema/responses/agent/quality_summary backend/models/tests/schema/responses/request/vote_receipt` collects every test, and the only errors are imports of the pinned modules not written yet, which the hand-off reports.

**Brief:**

Write, before the code, the tests of two new response models, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md):
- `QualitySummary` will be returned by `report` of `api/v1/agent/quality.py`. Its JSON keeps the keys `from` and `to` through aliases.
- `RequestVoteReceipt` will be returned by `cast` of `api/v1/request/vote.py`.

Each file has one `Test<Model>` class with the six tests of AGENT.md and a test of its classmethod constructor. Build the constructor's source from a real `QualityReport` or `RequestVote`, never a mock. For `QualitySummary`, also test the following:
- `model_dump()` and `model_dump(mode="json")` give the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.
- The model validates from both the alias keys and the field names.
- The JSON dump validates back to an equal model.

Follow the precedent of `backend/models/tests/schema/responses/agent/quality_report/test_quality_report.py`. No docstrings, banners or import comments in tests; no `__init__.py`.

Interface (the tests and the code meet on it): Rules shared by both models: a `pydantic.BaseModel` with `model_config = ConfigDict(extra="forbid", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator("<field>", mode="before")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:
- `None` becomes the default of a field that has one, and is refused for a required field.
- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.
- `bool` fields accept only `bool`.
- Texts must be `str`. They are stripped and refused when empty.
- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.
- Enums accept the member or its value.
- A list must be a `list`, and its nested models accept the model or a `dict` of its fields.

The exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the "Publicly Exposed Methods" banner and only copies fields. Each model validates its own `model_dump(mode="json")` back to an equal model.

1. `erp_models.schema.responses.agent.quality_summary.quality_summary.QualitySummary`.
   - `model_config = ConfigDict(extra="forbid", frozen=True, validate_by_name=True, validate_by_alias=True, serialize_by_alias=True)`.
   - Fields: `period_from: datetime = Field(alias="from", ...)` (required), `period_to: datetime = Field(alias="to", ...)` (required), `figures: List[KpiFigure] = Field(default_factory=list, ...)` (`KpiFigure` from `erp_models.schema.responses.agent.kpi_figure.kpi_figure`), `kinds: List[KindQuality] = Field(default_factory=list, ...)` (`KindQuality` from `erp_models.schema.responses.agent.kind_quality.kind_quality`), `enough: bool = False`, `message: Optional[str] = None`.
   - Exceptions (file `quality_summary_exceptions.py`, package `erp_models.schema.responses.agent.quality_summary.exceptions`): `SEInvalidQualitySummaryException`, `SEQualitySummaryInvalidEnough`, `SEQualitySummaryInvalidFigures`, `SEQualitySummaryInvalidKinds`, `SEQualitySummaryInvalidMessage`, `SEQualitySummaryInvalidPeriodFrom`, `SEQualitySummaryInvalidPeriodTo`.
   - `@classmethod def from_report(cls, report: QualityReport) -> QualitySummary`: `period_from=report.period_from`, `period_to=report.period_to`, `figures=report.overall`, `kinds=report.per_kind`, `enough=report.enough`, `message=report.message` (`QualityReport` from `erp_models.schema.responses.agent.quality_report.quality_report`).
   - `model_dump()` keys: `from`, `to`, `figures`, `kinds`, `enough`, `message`.

2. `erp_models.schema.responses.request.vote_receipt.vote_receipt.RequestVoteReceipt`.
   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`.
   - Fields: `request_id: int` (required), `state: VoteState` (required, from `erp_models.records.request.vote.enums`), `voted_at: datetime` (required).
   - Exceptions (file `request_vote_receipt_exceptions.py`, package `erp_models.schema.responses.request.vote_receipt.exceptions`): `SEInvalidRequestVoteReceiptException`, `SERequestVoteReceiptInvalidRequestId`, `SERequestVoteReceiptInvalidState`, `SERequestVoteReceiptInvalidVotedAt`.
   - `@classmethod def from_vote(cls, vote: RequestVote) -> RequestVoteReceipt`: `request_id=vote.request`, `state=vote.state`, `voted_at=vote.voted_at` (`RequestVote` from `erp_models.records.request.vote.vote`).

Tests: `backend/models/tests/schema/responses/agent/quality_summary/test_quality_summary.py` (`TestQualitySummary`) and `backend/models/tests/schema/responses/request/vote_receipt/test_vote_receipt.py` (`TestRequestVoteReceipt`). Each has the six tests `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor.

### <a id="k04"></a>K04: Conventions test: every endpoint returns a model

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `tests/conventions/responses/test_response_scanner.py`
- `tests/conventions/responses/test_responses.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/responses` collects every test, and the only error is the import of `tests.conventions.responses.response_scanner` not written yet, which the hand-off reports.

**Brief:**

Write, before the scanner, the conventions test that D587 asks for (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md, Consequences). It fails, each on a fixture of its breach, on three things:
- an endpoint whose return annotation is not a `BaseModel` of `erp_models` or a `List` of one;
- an endpoint whose body builds a `JSONResponse(...)` or another `*Response(...)`;
- a `None` return without `status_code=204`.

It passes on the repository. Mirror the shape of `tests/conventions/tags/test_tag_scanner.py` and `tests/conventions/tags/test_tags.py`. In `test_response_scanner.py` (class `TestResponseScanner`), write a tree under `tmp_path`:
- a `pyproject.toml`;
- `backend/demo/Dockerfile`;
- routers in `backend/demo/src/erp_demo/api/v1/` whose endpoints import real models, e.g. `from erp_models.paging.list_page.list_page import ListPage`.

Assert the endpoint names each rule reports for these cases:
- clean: `-> ListPage`, `-> List[ListPage]`, `-> None` with `status_code=204`, and `-> None` with `status_code=status.HTTP_204_NO_CONTENT`;
- breaches: `-> Dict[str, JsonValue]`, `-> JsonValue`, `-> JSONResponse`, `-> Response`, a class defined in the router file, a body building `JSONResponse(content={})` under a model annotation, and `-> None` without a status code or with `status_code=200`;
- exempt: an endpoint returning a dictionary under `api/a2a_agent/`, and an exception handler under `api/exception_handlers/` that builds a `JSONResponse` without a route decorator.

In `test_responses.py` (class `TestResponses`), parametrize over the three rule names and assert `getattr(ResponseScanner(ROOT), rule)() == []`, with `ROOT` from `tests.conventions.helpers`. This test is expected to fail until the routers are converted. Do not touch `tests/conventions/helpers.py`.

Interface (the tests and the code meet on it): Module `tests/conventions/responses/response_scanner.py` (import `from tests.conventions.responses.response_scanner import ResponseScanner`), class `ResponseScanner` (no base class).

ClassVars:
- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route"})`
- `API_FOLDER: ClassVar[str] = "api"`
- `EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"a2a_agent", "assistant_mcp_server", "copy_mcp_server", "mcp_server", "exception_handlers"})`
- `LIST_NAMES: ClassVar[FrozenSet[str]] = frozenset({"List", "list"})`
- `MODELS_PACKAGE: ClassVar[str] = "erp_models"`
- `NO_CONTENT: ClassVar[int] = 204`
- `NO_CONTENT_NAME: ClassVar[str] = "HTTP_204_NO_CONTENT"`

Constructor and methods:
- `def __init__(self, root: Path) -> None` stores `self.root`.
- `def endpoints_not_returning_a_model(self) -> List[str]`
- `def endpoints_building_a_response(self) -> List[str]`
- `def none_returns_without_no_content(self) -> List[str]`

Each public method returns its offenders sorted, each as `"<path relative to root, posix>:<line of the def> <function name>"`. Nothing is raised, and a file that cannot be read or parsed is skipped.

Scope: for each service of `tests.conventions.helpers.service_folders(root)` (a folder of `backend/` holding a `Dockerfile`), and each package folder of its `src/` that has an `api/` folder, every `*.py` below `api/` recursively. A file below a folder named in `EXEMPT_FOLDERS` is left out. An endpoint is a module-level `def` or `async def` with a decorator that is a call `@<name>.<method>(...)`, where `<method>` is in `ROUTE_METHODS`.

Rules:
1. `endpoints_not_returning_a_model`: the endpoint's return annotation is accepted when it is one of these:
   - a `Name` imported in the file by `from <module> import <Name>`, where `<module>` starts with `erp_models` and `getattr(importlib.import_module(<module>), <Name>)` is a class subclassing `pydantic.BaseModel`;
   - a subscript `List[X]` or `list[X]` of such a name;
   - the constant `None`, which rule 3 judges.
   Anything else is reported: a missing annotation, a dictionary, `JsonValue`, `JSONResponse`, `Response`, a local class, or a module that cannot be imported.
2. `endpoints_building_a_response`: the endpoint's body holds a call whose callee name (`Name.id` or `Attribute.attr`) is `Response` or ends with `Response`.
3. `none_returns_without_no_content`: the return annotation is `None` and the route decorator has no `status_code` keyword equal to the constant `NO_CONTENT` or to an attribute named `NO_CONTENT_NAME`.

Tests: `tests/conventions/responses/test_response_scanner.py` (class `TestResponseScanner`, fixtures under `tmp_path`) and `tests/conventions/responses/test_responses.py` (class `TestResponses`, one parametrized test asserting each of the three rules returns `[]` on `ROOT`).

### <a id="k05"></a>K05: OpenAPI tests: each endpoint answers its model

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/test_openapi.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/test_openapi.py` collects every test with no error. `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2` runs, and the new tests fail only on the untyped responses of the endpoints that T1.49 converts.

**Brief:**

Extend `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`) with tests that fail today and pass once every endpoint of `backend/devops` returns its Pydantic model, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md, with D585 docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md and D586 docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md for the paths). Read the document with `AppFactory(DevOpsConfig()).build().openapi()` and add these tests:
- `test_each_endpoint_answers_its_model`: parametrized over the table of the interface (method, path, status, model, list or not).
- `test_each_new_model_has_the_former_keys`: parametrized over the model and the set of its `properties`, read from `components.schemas`. A component name may carry a `-Output` suffix: match the name with the suffix removed.
- `test_no_success_response_is_untyped`: every 2xx response of every operation but a 204 has a `$ref` schema or an array of `$ref`.
- `test_withdraw_answers_204_without_content`.

Keep the two existing tests as they are. The snapshot test will fail until the snapshot is regenerated by another task. Check that every path of the table exists in today's document before you hand off. Do not change any other test file: the existing endpoint tests already pin the JSON bodies, which must not change. No docstrings, banners or import comments in tests.

Interface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).

Return types, by router:
- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.
  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)
  - `list_cases -> ListPage`
  - `case -> VulnerabilityCaseItem`
  - `history -> List[VulnerabilityCase]`
  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`
- `spend/budget.py`:
  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)
  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)
  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)
  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)
- `spend/cost.py`:
  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)
  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)
- `agent/devops_agent.py`:
  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `list_runs -> List[DevOpsAgentRun]`
  - `get_run -> DevOpsAgentRun`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {"model": AuditEntry, "description": "The read is refused: its audit entry."}}`.
  - `change_right` and `list_rights` are unchanged.
- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.
- `request/status.py`:
  - `record_event -> List[RequestStatus]`
  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
- `request/vote.py`:
  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)
- `copy/copy.py`:
  - `refresh -> CopySummary`
  - `status -> CopySummary`
  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`

Existing models and their modules:
- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`
- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`
- `ListPage`: `erp_models.paging.list_page.list_page`
- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`
- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`
- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`
- `RequestStatus`: `erp_models.records.request.status`
- `RequestNotice`: `erp_models.records.request.notice.notice`
- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`
- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`

New models of T1.49 (`S` stands for `erp_models.schema.responses`):
- `BudgetVersion`: `S.spend.budget_version.budget_version`
- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`
- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`
- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`
- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`
- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`
- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`
- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`
- `CostsPage`: `S.spend.costs_page.costs_page`
- `QualitySummary`: `S.agent.quality_summary.quality_summary`
- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`

OpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content["application/json"].schema` is either `{"$ref": ...}` or, for a list, `{"type": "array", "items": {"$ref": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:
- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases` 200: ListPage
- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase
- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem
- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion
- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus
- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission
- `GET /v1/budget-notices` 200: BudgetNoticePage
- `GET /v1/costs/requests` 200: CostsPage
- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem
- `POST /v1/agent-runs` 201: DevOpsAgentRun
- `GET /v1/agent-runs` 200: array of DevOpsAgentRun
- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry
- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun
- `GET /v1/quality` 200: QualitySummary
- `POST /v1/request-statuses/github-events` 200: array of RequestStatus
- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice
- `POST /v1/request-votes` 201: RequestVoteReceipt
- `DELETE /v1/request-votes/{request_id}` 204: no `content`
- `POST /v1/copies` 200: CopySummary
- `GET /v1/copies/{run_id}` 200: CopySummary
- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig

The component schema of each of these models has exactly these `properties`:
- BudgetVersion: {request_id, amount_eur, set_by, set_at}
- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}
- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}
- BudgetNoticePage: {items, page, size, total}
- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}
- CostsPage: {items, page, size, total}
- RequestCostsItem: {request_id, total_eur, kinds, runs}
- KindCostItem: {kind, cost_eur, run_count}
- RunCostItem: {run_id, request_id, kind, cost_eur, turns}
- QualitySummary: {from, to, figures, kinds, enough, message}
- RequestVoteReceipt: {request_id, state, voted_at}
- McpConfig: {mcpServers}

No 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.

### <a id="k06"></a>K06: Spend budget response models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K16](#k16), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/schema/responses/spend/budget_version/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_version/budget_version.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_version/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_version/exceptions/budget_version_exceptions.py`
- `backend/models/src/erp_models/schema/responses/spend/request_budget_status/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/request_budget_status/request_budget_status.py`
- `backend/models/src/erp_models/schema/responses/spend/request_budget_status/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/request_budget_status/exceptions/request_budget_status_exceptions.py`
- `backend/models/src/erp_models/schema/responses/spend/request_run_admission/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/request_run_admission/request_run_admission.py`
- `backend/models/src/erp_models/schema/responses/spend/request_run_admission/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/request_run_admission/exceptions/request_run_admission_exceptions.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_notice_item/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_notice_item/budget_notice_item.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_notice_item/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_notice_item/exceptions/budget_notice_item_exceptions.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_notice_page/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_notice_page/budget_notice_page.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_notice_page/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/budget_notice_page/exceptions/budget_notice_page_exceptions.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/schema/responses/spend/budget_version backend/models/tests/schema/responses/spend/request_budget_status backend/models/tests/schema/responses/spend/request_run_admission backend/models/tests/schema/responses/spend/budget_notice_item backend/models/tests/schema/responses/spend/budget_notice_page -n 2` passes, and `uv run ruff check backend/models` and `uv run mypy backend/models/src` report nothing.

**Brief:**

Create the five response models of the budget endpoints in `backend/models/src/erp_models/schema/responses/spend/`, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). An answer's keys become the model's fields under the same names. The models go in the `schema/responses/<domain>/` kind of docs/technical/architecture/repository-layout.md, and follow AGENT.md: Pydantic models, one class per file, exceptions, docstrings, typing with no `Any`, `object` or `|` (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Copy the shape of `schema/responses/spend/budget_status/budget_status.py`: the ClassVars, the `Validators` banner and the validator messages (`Invalid <field>: {value!r}.` then `Must be ...`, with `# noqa: E501`). Each package `__init__.py` is empty but for `from __future__ import annotations`, as the neighbours'. Models never log. Do not edit `backend/models/importers.yaml`: integration regenerates it. Make the tests of K01 pass without changing them; if a test is wrong, report it in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra="forbid", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator("<field>", mode="before")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:
- `None` becomes the default of a field that has one, and is refused for a required field.
- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN`/`<FIELD>_MAX` ClassVars.
- Texts must be `str`. They are stripped and refused when empty.
- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.
- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.
- Enums accept the member or its value.
- A nested model accepts the model or a `dict` of its fields.
- A list must be a `list`.

The exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`, and callers import them from the `exceptions` package. A classmethod constructor sits under the "Publicly Exposed Methods" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode="json")` back to an equal model.

Models (package `erp_models.schema.responses.spend`):

1. `budget_version.budget_version.BudgetVersion`.
   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`, `AMOUNT_EUR_MIN: ClassVar[Decimal] = Decimal("0.01")`.
   - Fields: `request_id: int` (required, >= REQUEST_ID_MIN), `amount_eur: Decimal` (required, >= AMOUNT_EUR_MIN), `set_by: str` (required), `set_at: datetime` (required).
   - Exceptions (`budget_version.exceptions`): `SEInvalidBudgetVersionException`, `SEBudgetVersionInvalidAmountEur`, `SEBudgetVersionInvalidRequestId`, `SEBudgetVersionInvalidSetAt`, `SEBudgetVersionInvalidSetBy`.
   - `@classmethod def from_budget(cls, budget: RequestBudget) -> BudgetVersion`: `request_id=budget.request`, the other fields as they are (`RequestBudget` from `erp_models.records.spend.request_budget.request_budget`).

2. `request_budget_status.request_budget_status.RequestBudgetStatus`.
   - ClassVars: `REQUEST_ID_MIN = 1`, `AMOUNT_EUR_MIN = Decimal("0.01")`, `SPENT_EUR_MIN = Decimal("0")`, `SHARE_PCT_MIN = Decimal("0")`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`.
   - Fields: `request_id: int` (required), `amount_eur: Optional[Decimal] = None` (>= AMOUNT_EUR_MIN when given), `spent_eur: Decimal` (required, >= SPENT_EUR_MIN), `share_pct: Decimal = Decimal("0")` (>= SHARE_PCT_MIN), `state: BudgetState = BudgetState.WITHIN` (`BudgetState` from `erp_models.schema.responses.spend.budget_status.enums`), `thresholds_reached: List[int] = Field(default_factory=list, ...)` (each a whole number from THRESHOLD_PCT_MIN to THRESHOLD_PCT_MAX, `bool` refused).
   - Exceptions: `SEInvalidRequestBudgetStatusException`, `SERequestBudgetStatusInvalidAmountEur`, `SERequestBudgetStatusInvalidRequestId`, `SERequestBudgetStatusInvalidSharePct`, `SERequestBudgetStatusInvalidSpentEur`, `SERequestBudgetStatusInvalidState`, `SERequestBudgetStatusInvalidThresholdsReached`.
   - `@classmethod def from_status(cls, status: BudgetStatus) -> RequestBudgetStatus`: `request_id=status.request`, the other fields as they are (`BudgetStatus` from `erp_models.schema.responses.spend.budget_status.budget_status`).

3. `request_run_admission.request_run_admission.RequestRunAdmission`.
   - ClassVars: `REQUEST_ID_MIN = 1`, `TURN_LIMIT_MIN = 1`.
   - Fields: `request_id: int` (required), `kind: str` (required), `decision: AdmissionDecision` (required, from `erp_models.schema.responses.spend.run_admission.enums`), `turn_limit: Optional[int] = None` (>= TURN_LIMIT_MIN when given), `status: RequestBudgetStatus` (required).
   - Exceptions: `SEInvalidRequestRunAdmissionException`, `SERequestRunAdmissionInvalidDecision`, `SERequestRunAdmissionInvalidKind`, `SERequestRunAdmissionInvalidRequestId`, `SERequestRunAdmissionInvalidStatus`, `SERequestRunAdmissionInvalidTurnLimit`.
   - `@classmethod def from_admission(cls, admission: RunAdmission) -> RequestRunAdmission`: `request_id=admission.request`, `kind=admission.work_kind`, `decision` and `turn_limit` as they are, `status=RequestBudgetStatus.from_status(admission.status)` (`RunAdmission` from `erp_models.schema.responses.spend.run_admission.run_admission`).

4. `budget_notice_item.budget_notice_item.BudgetNoticeItem`.
   - ClassVars: `REQUEST_ID_MIN = 1`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`, `SPENT_EUR_MIN = Decimal("0")`, `AMOUNT_EUR_MIN = Decimal("0.01")`, `RECIPIENTS_DEFAULT: ClassVar[str] = "maintainers"`.
   - Fields: `request_id: int` (required), `kind: BudgetNoticeKind` (required, from `erp_models.records.spend.budget_notice.enums`), `threshold_pct: int` (required, MIN to MAX), `spent_eur: Decimal` (required), `amount_eur: Decimal` (required), `raised_at: datetime` (required), `recipients: str = RECIPIENTS_DEFAULT`.
   - Exceptions: `SEInvalidBudgetNoticeItemException`, `SEBudgetNoticeItemInvalidAmountEur`, `SEBudgetNoticeItemInvalidKind`, `SEBudgetNoticeItemInvalidRaisedAt`, `SEBudgetNoticeItemInvalidRecipients`, `SEBudgetNoticeItemInvalidRequestId`, `SEBudgetNoticeItemInvalidSpentEur`, `SEBudgetNoticeItemInvalidThresholdPct`.
   - `@classmethod def from_notice(cls, notice: BudgetNotice) -> BudgetNoticeItem`: `request_id=notice.request`, `kind=notice.notice_kind`, the other fields as they are (`BudgetNotice` from `erp_models.records.spend.budget_notice.budget_notice`).

5. `budget_notice_page.budget_notice_page.BudgetNoticePage`.
   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.
   - Fields: `items: List[BudgetNoticeItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.
   - Exceptions: `SEInvalidBudgetNoticePageException`, `SEBudgetNoticePageInvalidItems`, `SEBudgetNoticePageInvalidPage`, `SEBudgetNoticePageInvalidSize`, `SEBudgetNoticePageInvalidTotal`.
   - No classmethod.

Tests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor when there is one.

### <a id="k07"></a>K07: Spend cost response models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K17](#k17), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/schema/responses/spend/kind_cost_item/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/kind_cost_item/kind_cost_item.py`
- `backend/models/src/erp_models/schema/responses/spend/kind_cost_item/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/kind_cost_item/exceptions/kind_cost_item_exceptions.py`
- `backend/models/src/erp_models/schema/responses/spend/run_cost_item/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/run_cost_item/run_cost_item.py`
- `backend/models/src/erp_models/schema/responses/spend/run_cost_item/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/run_cost_item/exceptions/run_cost_item_exceptions.py`
- `backend/models/src/erp_models/schema/responses/spend/request_costs_item/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/request_costs_item/request_costs_item.py`
- `backend/models/src/erp_models/schema/responses/spend/request_costs_item/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/request_costs_item/exceptions/request_costs_item_exceptions.py`
- `backend/models/src/erp_models/schema/responses/spend/costs_page/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/costs_page/costs_page.py`
- `backend/models/src/erp_models/schema/responses/spend/costs_page/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/spend/costs_page/exceptions/costs_page_exceptions.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/schema/responses/spend/kind_cost_item backend/models/tests/schema/responses/spend/run_cost_item backend/models/tests/schema/responses/spend/request_costs_item backend/models/tests/schema/responses/spend/costs_page -n 2` passes, and `uv run ruff check backend/models` and `uv run mypy backend/models/src` report nothing.

**Brief:**

Create the four response models of the cost endpoints in `backend/models/src/erp_models/schema/responses/spend/`, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). The answer keeps today's keys, so the fields carry the same names. The models go in the `schema/responses/<domain>/` kind of docs/technical/architecture/repository-layout.md and follow AGENT.md, with no `Any`, `object` or `|` (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Copy the shape of `schema/responses/spend/kind_cost/kind_cost.py` and its exceptions. Each package `__init__.py` holds only `from __future__ import annotations`. Models never log. Do not edit `backend/models/importers.yaml`. Make the tests of K02 pass without changing them; report a wrong test in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra="forbid", frozen=True)`. Every field has `Field(description=...)` and one `@field_validator("<field>", mode="before")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:
- `None` becomes the default of a field that has one, and is refused for a required field.
- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.
- Texts must be `str`. They are stripped and refused when empty.
- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.
- A nested model accepts the model or a `dict` of its fields.
- A list must be a `list`.

The exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the "Publicly Exposed Methods" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode="json")` back to an equal model.

Models (package `erp_models.schema.responses.spend`):

1. `kind_cost_item.kind_cost_item.KindCostItem`.
   - ClassVars: `COST_EUR_MIN: ClassVar[Decimal] = Decimal("0")`, `RUN_COUNT_MIN: ClassVar[int] = 0`.
   - Fields: `kind: str` (required), `cost_eur: Decimal` (required), `run_count: int` (required).
   - Exceptions (`kind_cost_item.exceptions`): `SEInvalidKindCostItemException`, `SEKindCostItemInvalidCostEur`, `SEKindCostItemInvalidKind`, `SEKindCostItemInvalidRunCount`.
   - `@classmethod def from_kind_cost(cls, line: KindCost) -> KindCostItem`: `kind=line.work_kind`, `cost_eur=line.cost_eur`, `run_count=line.runs` (`KindCost` from `erp_models.schema.responses.spend.kind_cost.kind_cost`).

2. `run_cost_item.run_cost_item.RunCostItem`.
   - ClassVars: `REQUEST_ID_MIN = 1`, `COST_EUR_MIN = Decimal("0")`, `TURNS_MIN = 0`.
   - Fields: `run_id: str`, `request_id: int`, `kind: str`, `cost_eur: Decimal`, `turns: int` (all required).
   - Exceptions: `SEInvalidRunCostItemException`, `SERunCostItemInvalidCostEur`, `SERunCostItemInvalidKind`, `SERunCostItemInvalidRequestId`, `SERunCostItemInvalidRunId`, `SERunCostItemInvalidTurns`.
   - `@classmethod def from_run_cost(cls, run: RunCost) -> RunCostItem`: `run_id=run.run_id`, `request_id=run.request`, `kind=run.work_kind`, `cost_eur=run.cost_eur`, `turns=run.turns` (`RunCost` from `erp_models.records.spend.run_cost.run_cost`).

3. `request_costs_item.request_costs_item.RequestCostsItem`.
   - ClassVars: `REQUEST_ID_MIN = 1`, `TOTAL_EUR_MIN = Decimal("0")`.
   - Fields: `request_id: int` (required), `total_eur: Decimal` (required), `kinds: List[KindCostItem] = Field(default_factory=list, ...)`, `runs: List[RunCostItem] = Field(default_factory=list, ...)`.
   - Exceptions: `SEInvalidRequestCostsItemException`, `SERequestCostsItemInvalidKinds`, `SERequestCostsItemInvalidRequestId`, `SERequestCostsItemInvalidRuns`, `SERequestCostsItemInvalidTotalEur`.
   - `@classmethod def from_request_costs(cls, costs: RequestCosts) -> RequestCostsItem`: `request_id=costs.request`, `total_eur=costs.total_eur`, `kinds=[KindCostItem.from_kind_cost(line) for line in costs.kinds]`, `runs=[RunCostItem.from_run_cost(run) for run in costs.runs]` (`RequestCosts` from `erp_models.schema.responses.spend.request_costs.request_costs`).

4. `costs_page.costs_page.CostsPage`.
   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.
   - Fields: `items: List[RequestCostsItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.
   - Exceptions: `SEInvalidCostsPageException`, `SECostsPageInvalidItems`, `SECostsPageInvalidPage`, `SECostsPageInvalidSize`, `SECostsPageInvalidTotal`.
   - `@classmethod def from_costs_page(cls, costs_page: RequestCostsPage) -> CostsPage`: `items=[RequestCostsItem.from_request_costs(item) for item in costs_page.items]`, `page`, `size` and `total` as they are (`RequestCostsPage` from `erp_models.schema.responses.spend.request_costs_page.request_costs_page`).

Tests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip` and a test of the classmethod constructor.

### <a id="k08"></a>K08: Quality summary and vote receipt models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K14](#k14), [K15](#k15), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/schema/responses/agent/quality_summary/__init__.py`
- `backend/models/src/erp_models/schema/responses/agent/quality_summary/quality_summary.py`
- `backend/models/src/erp_models/schema/responses/agent/quality_summary/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/agent/quality_summary/exceptions/quality_summary_exceptions.py`
- `backend/models/src/erp_models/schema/responses/request/vote_receipt/__init__.py`
- `backend/models/src/erp_models/schema/responses/request/vote_receipt/vote_receipt.py`
- `backend/models/src/erp_models/schema/responses/request/vote_receipt/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/request/vote_receipt/exceptions/request_vote_receipt_exceptions.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/schema/responses/agent/quality_summary backend/models/tests/schema/responses/request/vote_receipt -n 2` passes, and `uv run ruff check backend/models` and `uv run mypy backend/models/src` report nothing.

**Brief:**

Create two response models, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md):
- `QualitySummary`, in `backend/models/src/erp_models/schema/responses/agent/quality_summary/`. Its JSON keeps the keys `from` and `to` through Pydantic aliases (`validate_by_name`, `validate_by_alias` and `serialize_by_alias` in its `ConfigDict`).
- `RequestVoteReceipt`, in `backend/models/src/erp_models/schema/responses/request/vote_receipt/`.

They go in the `schema/responses/<domain>/` kind (docs/technical/architecture/repository-layout.md) and follow AGENT.md, with no `Any`, `object` or `|` (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Copy the shape of `schema/responses/agent/quality_report/quality_report.py` and `schema/responses/request/vote_page/vote_page.py`. Each package `__init__.py` holds only `from __future__ import annotations`. Models never log. Do not edit `backend/models/importers.yaml`. Make the tests of K03 pass without changing them; report a wrong test in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Rules shared by both models: a `pydantic.BaseModel` with `model_config = ConfigDict(extra="forbid", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator("<field>", mode="before")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:
- `None` becomes the default of a field that has one, and is refused for a required field.
- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.
- `bool` fields accept only `bool`.
- Texts must be `str`. They are stripped and refused when empty.
- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.
- Enums accept the member or its value.
- A list must be a `list`, and its nested models accept the model or a `dict` of its fields.

The exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the "Publicly Exposed Methods" banner and only copies fields. Each model validates its own `model_dump(mode="json")` back to an equal model.

1. `erp_models.schema.responses.agent.quality_summary.quality_summary.QualitySummary`.
   - `model_config = ConfigDict(extra="forbid", frozen=True, validate_by_name=True, validate_by_alias=True, serialize_by_alias=True)`.
   - Fields: `period_from: datetime = Field(alias="from", ...)` (required), `period_to: datetime = Field(alias="to", ...)` (required), `figures: List[KpiFigure] = Field(default_factory=list, ...)` (`KpiFigure` from `erp_models.schema.responses.agent.kpi_figure.kpi_figure`), `kinds: List[KindQuality] = Field(default_factory=list, ...)` (`KindQuality` from `erp_models.schema.responses.agent.kind_quality.kind_quality`), `enough: bool = False`, `message: Optional[str] = None`.
   - Exceptions (file `quality_summary_exceptions.py`, package `erp_models.schema.responses.agent.quality_summary.exceptions`): `SEInvalidQualitySummaryException`, `SEQualitySummaryInvalidEnough`, `SEQualitySummaryInvalidFigures`, `SEQualitySummaryInvalidKinds`, `SEQualitySummaryInvalidMessage`, `SEQualitySummaryInvalidPeriodFrom`, `SEQualitySummaryInvalidPeriodTo`.
   - `@classmethod def from_report(cls, report: QualityReport) -> QualitySummary`: `period_from=report.period_from`, `period_to=report.period_to`, `figures=report.overall`, `kinds=report.per_kind`, `enough=report.enough`, `message=report.message` (`QualityReport` from `erp_models.schema.responses.agent.quality_report.quality_report`).
   - `model_dump()` keys: `from`, `to`, `figures`, `kinds`, `enough`, `message`.

2. `erp_models.schema.responses.request.vote_receipt.vote_receipt.RequestVoteReceipt`.
   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`.
   - Fields: `request_id: int` (required), `state: VoteState` (required, from `erp_models.records.request.vote.enums`), `voted_at: datetime` (required).
   - Exceptions (file `request_vote_receipt_exceptions.py`, package `erp_models.schema.responses.request.vote_receipt.exceptions`): `SEInvalidRequestVoteReceiptException`, `SERequestVoteReceiptInvalidRequestId`, `SERequestVoteReceiptInvalidState`, `SERequestVoteReceiptInvalidVotedAt`.
   - `@classmethod def from_vote(cls, vote: RequestVote) -> RequestVoteReceipt`: `request_id=vote.request`, `state=vote.state`, `voted_at=vote.voted_at` (`RequestVote` from `erp_models.records.request.vote.vote`).

Tests: `backend/models/tests/schema/responses/agent/quality_summary/test_quality_summary.py` (`TestQualitySummary`) and `backend/models/tests/schema/responses/request/vote_receipt/test_vote_receipt.py` (`TestRequestVoteReceipt`). Each has the six tests `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor.

### <a id="k09"></a>K09: ResponseScanner of the conventions test

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K19](#k19), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `tests/conventions/responses/response_scanner.py`

**Done when:** `uv run pytest tests/conventions/responses/test_response_scanner.py -n 2` passes, and `uv run ruff check tests/conventions/responses` reports nothing.

**Brief:**

Write `tests/conventions/responses/response_scanner.py`, the AST scanner behind the D587 conventions test (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md, Consequences; the rules a test enforces in docs/technical/architecture/conventions.md). It reports three things:
- an endpoint whose return annotation is not a `BaseModel` of `erp_models` or a `List` of one;
- an endpoint that builds a `*Response(...)`;
- a `None` return without `status_code=204`.

The A2A and MCP endpoints and the exception handlers are left out, as D587 assumes. Model it on `tests/conventions/tags/tag_scanner.py`: one class, the two banners, a short docstring on every method, `service_folders` from `tests.conventions.helpers`, sorted offender lists, files that cannot be parsed skipped. To resolve a name, use `importlib.import_module` on the module of its `from ... import` and check `issubclass(..., pydantic.BaseModel)`. Catch `ImportError` and `AttributeError` and report those endpoints as offenders. Follow AGENT.md typing: no `Any`, `object` or `|` (D577). Do not touch `tests/conventions/helpers.py`. Make `tests/conventions/responses/test_response_scanner.py` (from K04) pass without changing it. `test_responses.py` passes only once every router is converted, by K10 to K17.

Interface (the tests and the code meet on it): Module `tests/conventions/responses/response_scanner.py` (import `from tests.conventions.responses.response_scanner import ResponseScanner`), class `ResponseScanner` (no base class).

ClassVars:
- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route"})`
- `API_FOLDER: ClassVar[str] = "api"`
- `EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"a2a_agent", "assistant_mcp_server", "copy_mcp_server", "mcp_server", "exception_handlers"})`
- `LIST_NAMES: ClassVar[FrozenSet[str]] = frozenset({"List", "list"})`
- `MODELS_PACKAGE: ClassVar[str] = "erp_models"`
- `NO_CONTENT: ClassVar[int] = 204`
- `NO_CONTENT_NAME: ClassVar[str] = "HTTP_204_NO_CONTENT"`

Constructor and methods:
- `def __init__(self, root: Path) -> None` stores `self.root`.
- `def endpoints_not_returning_a_model(self) -> List[str]`
- `def endpoints_building_a_response(self) -> List[str]`
- `def none_returns_without_no_content(self) -> List[str]`

Each public method returns its offenders sorted, each as `"<path relative to root, posix>:<line of the def> <function name>"`. Nothing is raised, and a file that cannot be read or parsed is skipped.

Scope: for each service of `tests.conventions.helpers.service_folders(root)` (a folder of `backend/` holding a `Dockerfile`), and each package folder of its `src/` that has an `api/` folder, every `*.py` below `api/` recursively. A file below a folder named in `EXEMPT_FOLDERS` is left out. An endpoint is a module-level `def` or `async def` with a decorator that is a call `@<name>.<method>(...)`, where `<method>` is in `ROUTE_METHODS`.

Rules:
1. `endpoints_not_returning_a_model`: the endpoint's return annotation is accepted when it is one of these:
   - a `Name` imported in the file by `from <module> import <Name>`, where `<module>` starts with `erp_models` and `getattr(importlib.import_module(<module>), <Name>)` is a class subclassing `pydantic.BaseModel`;
   - a subscript `List[X]` or `list[X]` of such a name;
   - the constant `None`, which rule 3 judges.
   Anything else is reported: a missing annotation, a dictionary, `JsonValue`, `JSONResponse`, `Response`, a local class, or a module that cannot be imported.
2. `endpoints_building_a_response`: the endpoint's body holds a call whose callee name (`Name.id` or `Attribute.attr`) is `Response` or ends with `Response`.
3. `none_returns_without_no_content`: the return annotation is `None` and the route decorator has no `status_code` keyword equal to the constant `NO_CONTENT` or to an attribute named `NO_CONTENT_NAME`.

Tests: `tests/conventions/responses/test_response_scanner.py` (class `TestResponseScanner`, fixtures under `tmp_path`) and `tests/conventions/responses/test_responses.py` (class `TestResponses`, one parametrized test asserting each of the three rules returns `[]` on `ROOT`).

### <a id="k10"></a>K10: Vulnerability-case endpoints return their models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/github -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/vulnerability-cases` path (the snapshot test waits for K18). `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.

**Brief:**

In `backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py`, make the ten endpoints return the service's models as they are, instead of `model_dump(mode="json")` dictionaries, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):
- `create_case`, `case`, `change`, `confirm`, `close`, `send_report`, `record_fix` and `disclose` return `VulnerabilityCaseItem`;
- `list_cases` returns `ListPage`;
- `history` returns `List[VulnerabilityCase]`.

Keep every path, decorator, role guard, parameter, log line and `Raises:` section. Change only the return annotations, the returned expressions, the imports and each docstring's `Returns:`. Remove the `JsonValue` import only if nothing else uses it: the bodies still are `Dict[str, JsonValue]`. The JSON bodies must stay identical, and the existing tests in `backend/devops/tests/api/v1/github/vulnerability_case/` pin them: do not change them. Do not touch `openapi-before.json` (K18 regenerates it). If a test fails because of another task's file, report it in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).

Return types, by router:
- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.
  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)
  - `list_cases -> ListPage`
  - `case -> VulnerabilityCaseItem`
  - `history -> List[VulnerabilityCase]`
  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`
- `spend/budget.py`:
  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)
  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)
  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)
  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)
- `spend/cost.py`:
  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)
  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)
- `agent/devops_agent.py`:
  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `list_runs -> List[DevOpsAgentRun]`
  - `get_run -> DevOpsAgentRun`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {"model": AuditEntry, "description": "The read is refused: its audit entry."}}`.
  - `change_right` and `list_rights` are unchanged.
- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.
- `request/status.py`:
  - `record_event -> List[RequestStatus]`
  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
- `request/vote.py`:
  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)
- `copy/copy.py`:
  - `refresh -> CopySummary`
  - `status -> CopySummary`
  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`

Existing models and their modules:
- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`
- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`
- `ListPage`: `erp_models.paging.list_page.list_page`
- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`
- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`
- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`
- `RequestStatus`: `erp_models.records.request.status`
- `RequestNotice`: `erp_models.records.request.notice.notice`
- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`
- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`

New models of T1.49 (`S` stands for `erp_models.schema.responses`):
- `BudgetVersion`: `S.spend.budget_version.budget_version`
- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`
- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`
- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`
- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`
- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`
- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`
- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`
- `CostsPage`: `S.spend.costs_page.costs_page`
- `QualitySummary`: `S.agent.quality_summary.quality_summary`
- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`

OpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content["application/json"].schema` is either `{"$ref": ...}` or, for a list, `{"type": "array", "items": {"$ref": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:
- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases` 200: ListPage
- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase
- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem
- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion
- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus
- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission
- `GET /v1/budget-notices` 200: BudgetNoticePage
- `GET /v1/costs/requests` 200: CostsPage
- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem
- `POST /v1/agent-runs` 201: DevOpsAgentRun
- `GET /v1/agent-runs` 200: array of DevOpsAgentRun
- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry
- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun
- `GET /v1/quality` 200: QualitySummary
- `POST /v1/request-statuses/github-events` 200: array of RequestStatus
- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice
- `POST /v1/request-votes` 201: RequestVoteReceipt
- `DELETE /v1/request-votes/{request_id}` 204: no `content`
- `POST /v1/copies` 200: CopySummary
- `GET /v1/copies/{run_id}` 200: CopySummary
- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig

The component schema of each of these models has exactly these `properties`:
- BudgetVersion: {request_id, amount_eur, set_by, set_at}
- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}
- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}
- BudgetNoticePage: {items, page, size, total}
- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}
- CostsPage: {items, page, size, total}
- RequestCostsItem: {request_id, total_eur, kinds, runs}
- KindCostItem: {kind, cost_eur, run_count}
- RunCostItem: {run_id, request_id, kind, cost_eur, turns}
- QualitySummary: {from, to, figures, kinds, enough, message}
- RequestVoteReceipt: {request_id, state, voted_at}
- McpConfig: {mcpServers}

No 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.

### <a id="k11"></a>K11: Agent-run endpoints return their models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/agent/devops_agent.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/agent/devops_agent -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/agent-runs` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.

**Brief:**

In `backend/devops/src/erp_devops/api/v1/agent/devops_agent.py`, convert four endpoints, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):
- `record_run` returns `DevOpsAgentRun`, keeping `status_code=status.HTTP_201_CREATED` on the decorator.
- `list_runs` returns `List[DevOpsAgentRun]`.
- `get_run` returns `DevOpsAgentRun`.
- `authorise_read` takes an injected `response: Response` (`from fastapi import Response`), sets `response.status_code` to 403 when the entry is refused, and returns the `AuditEntry`. Its decorator lists 403 in `responses=`, as D587 says ("the other codes are listed in the decorator's responses=").

Remove the `JSONResponse` import. Keep every log line, the budget evaluation of `record_run`, `change_right` and `list_rights` as they are. Update each docstring's `Returns:`. The JSON bodies and status codes must stay identical, as the tests in `backend/devops/tests/api/v1/agent/devops_agent/` pin them: do not change those tests. Do not touch `openapi-before.json`.

Interface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).

Return types, by router:
- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.
  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)
  - `list_cases -> ListPage`
  - `case -> VulnerabilityCaseItem`
  - `history -> List[VulnerabilityCase]`
  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`
- `spend/budget.py`:
  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)
  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)
  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)
  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)
- `spend/cost.py`:
  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)
  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)
- `agent/devops_agent.py`:
  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `list_runs -> List[DevOpsAgentRun]`
  - `get_run -> DevOpsAgentRun`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {"model": AuditEntry, "description": "The read is refused: its audit entry."}}`.
  - `change_right` and `list_rights` are unchanged.
- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.
- `request/status.py`:
  - `record_event -> List[RequestStatus]`
  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
- `request/vote.py`:
  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)
- `copy/copy.py`:
  - `refresh -> CopySummary`
  - `status -> CopySummary`
  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`

Existing models and their modules:
- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`
- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`
- `ListPage`: `erp_models.paging.list_page.list_page`
- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`
- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`
- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`
- `RequestStatus`: `erp_models.records.request.status`
- `RequestNotice`: `erp_models.records.request.notice.notice`
- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`
- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`

New models of T1.49 (`S` stands for `erp_models.schema.responses`):
- `BudgetVersion`: `S.spend.budget_version.budget_version`
- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`
- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`
- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`
- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`
- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`
- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`
- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`
- `CostsPage`: `S.spend.costs_page.costs_page`
- `QualitySummary`: `S.agent.quality_summary.quality_summary`
- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`

OpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content["application/json"].schema` is either `{"$ref": ...}` or, for a list, `{"type": "array", "items": {"$ref": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:
- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases` 200: ListPage
- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase
- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem
- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion
- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus
- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission
- `GET /v1/budget-notices` 200: BudgetNoticePage
- `GET /v1/costs/requests` 200: CostsPage
- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem
- `POST /v1/agent-runs` 201: DevOpsAgentRun
- `GET /v1/agent-runs` 200: array of DevOpsAgentRun
- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry
- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun
- `GET /v1/quality` 200: QualitySummary
- `POST /v1/request-statuses/github-events` 200: array of RequestStatus
- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice
- `POST /v1/request-votes` 201: RequestVoteReceipt
- `DELETE /v1/request-votes/{request_id}` 204: no `content`
- `POST /v1/copies` 200: CopySummary
- `GET /v1/copies/{run_id}` 200: CopySummary
- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig

The component schema of each of these models has exactly these `properties`:
- BudgetVersion: {request_id, amount_eur, set_by, set_at}
- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}
- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}
- BudgetNoticePage: {items, page, size, total}
- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}
- CostsPage: {items, page, size, total}
- RequestCostsItem: {request_id, total_eur, kinds, runs}
- KindCostItem: {kind, cost_eur, run_count}
- RunCostItem: {run_id, request_id, kind, cost_eur, turns}
- QualitySummary: {from, to, figures, kinds, enough, message}
- RequestVoteReceipt: {request_id, state, voted_at}
- McpConfig: {mcpServers}

No 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.

### <a id="k12"></a>K12: Copy endpoints return their models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/copy/copy.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/copy -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/copies` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.

**Brief:**

In `backend/devops/src/erp_devops/api/v1/copy/copy.py`, make the endpoints return models instead of `JSONResponse`s, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):
- `refresh` and `status` return the `CopySummary` they build.
- `mcp_config` returns the `McpConfig` it builds, with `response_model_by_alias=True` on its decorator. That keeps the `mcpServers` key that `claude --mcp-config` reads, which D587 asks to keep.

Remove the `JSONResponse` import. Keep the error paths, logs and status codes. Update each docstring's `Returns:`. The JSON bodies must stay identical, as the tests in `backend/devops/tests/api/v1/copy/` pin them: do not change them. Do not touch `openapi-before.json`.

Interface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).

Return types, by router:
- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.
  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)
  - `list_cases -> ListPage`
  - `case -> VulnerabilityCaseItem`
  - `history -> List[VulnerabilityCase]`
  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`
- `spend/budget.py`:
  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)
  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)
  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)
  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)
- `spend/cost.py`:
  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)
  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)
- `agent/devops_agent.py`:
  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `list_runs -> List[DevOpsAgentRun]`
  - `get_run -> DevOpsAgentRun`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {"model": AuditEntry, "description": "The read is refused: its audit entry."}}`.
  - `change_right` and `list_rights` are unchanged.
- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.
- `request/status.py`:
  - `record_event -> List[RequestStatus]`
  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
- `request/vote.py`:
  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)
- `copy/copy.py`:
  - `refresh -> CopySummary`
  - `status -> CopySummary`
  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`

Existing models and their modules:
- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`
- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`
- `ListPage`: `erp_models.paging.list_page.list_page`
- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`
- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`
- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`
- `RequestStatus`: `erp_models.records.request.status`
- `RequestNotice`: `erp_models.records.request.notice.notice`
- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`
- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`

New models of T1.49 (`S` stands for `erp_models.schema.responses`):
- `BudgetVersion`: `S.spend.budget_version.budget_version`
- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`
- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`
- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`
- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`
- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`
- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`
- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`
- `CostsPage`: `S.spend.costs_page.costs_page`
- `QualitySummary`: `S.agent.quality_summary.quality_summary`
- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`

OpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content["application/json"].schema` is either `{"$ref": ...}` or, for a list, `{"type": "array", "items": {"$ref": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:
- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases` 200: ListPage
- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase
- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem
- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion
- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus
- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission
- `GET /v1/budget-notices` 200: BudgetNoticePage
- `GET /v1/costs/requests` 200: CostsPage
- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem
- `POST /v1/agent-runs` 201: DevOpsAgentRun
- `GET /v1/agent-runs` 200: array of DevOpsAgentRun
- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry
- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun
- `GET /v1/quality` 200: QualitySummary
- `POST /v1/request-statuses/github-events` 200: array of RequestStatus
- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice
- `POST /v1/request-votes` 201: RequestVoteReceipt
- `DELETE /v1/request-votes/{request_id}` 204: no `content`
- `POST /v1/copies` 200: CopySummary
- `GET /v1/copies/{run_id}` 200: CopySummary
- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig

The component schema of each of these models has exactly these `properties`:
- BudgetVersion: {request_id, amount_eur, set_by, set_at}
- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}
- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}
- BudgetNoticePage: {items, page, size, total}
- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}
- CostsPage: {items, page, size, total}
- RequestCostsItem: {request_id, total_eur, kinds, runs}
- KindCostItem: {kind, cost_eur, run_count}
- RunCostItem: {run_id, request_id, kind, cost_eur, turns}
- QualitySummary: {from, to, figures, kinds, enough, message}
- RequestVoteReceipt: {request_id, state, voted_at}
- McpConfig: {mcpServers}

No 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.

### <a id="k13"></a>K13: Request-status endpoints return their models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/request/status.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/request/status -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/request-statuses` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.

**Brief:**

In `backend/devops/src/erp_devops/api/v1/request/status.py`, convert two endpoints, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):
- `record_event` returns `List[RequestStatus]`, the service's changes as they are.
- `offer_factory` returns `List[RequestNotice]`, keeping `status_code=status.HTTP_201_CREATED` on its decorator.

Remove the `JSONResponse` import. Leave the other endpoints of the file unchanged. Update each docstring's `Returns:`. The JSON bodies and status codes must stay identical, as the tests in `backend/devops/tests/api/v1/request/status/` pin them: do not change them. Do not touch `openapi-before.json`.

Interface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).

Return types, by router:
- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.
  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)
  - `list_cases -> ListPage`
  - `case -> VulnerabilityCaseItem`
  - `history -> List[VulnerabilityCase]`
  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`
- `spend/budget.py`:
  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)
  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)
  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)
  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)
- `spend/cost.py`:
  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)
  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)
- `agent/devops_agent.py`:
  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `list_runs -> List[DevOpsAgentRun]`
  - `get_run -> DevOpsAgentRun`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {"model": AuditEntry, "description": "The read is refused: its audit entry."}}`.
  - `change_right` and `list_rights` are unchanged.
- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.
- `request/status.py`:
  - `record_event -> List[RequestStatus]`
  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
- `request/vote.py`:
  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)
- `copy/copy.py`:
  - `refresh -> CopySummary`
  - `status -> CopySummary`
  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`

Existing models and their modules:
- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`
- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`
- `ListPage`: `erp_models.paging.list_page.list_page`
- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`
- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`
- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`
- `RequestStatus`: `erp_models.records.request.status`
- `RequestNotice`: `erp_models.records.request.notice.notice`
- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`
- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`

New models of T1.49 (`S` stands for `erp_models.schema.responses`):
- `BudgetVersion`: `S.spend.budget_version.budget_version`
- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`
- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`
- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`
- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`
- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`
- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`
- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`
- `CostsPage`: `S.spend.costs_page.costs_page`
- `QualitySummary`: `S.agent.quality_summary.quality_summary`
- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`

OpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content["application/json"].schema` is either `{"$ref": ...}` or, for a list, `{"type": "array", "items": {"$ref": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:
- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases` 200: ListPage
- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase
- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem
- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion
- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus
- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission
- `GET /v1/budget-notices` 200: BudgetNoticePage
- `GET /v1/costs/requests` 200: CostsPage
- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem
- `POST /v1/agent-runs` 201: DevOpsAgentRun
- `GET /v1/agent-runs` 200: array of DevOpsAgentRun
- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry
- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun
- `GET /v1/quality` 200: QualitySummary
- `POST /v1/request-statuses/github-events` 200: array of RequestStatus
- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice
- `POST /v1/request-votes` 201: RequestVoteReceipt
- `DELETE /v1/request-votes/{request_id}` 204: no `content`
- `POST /v1/copies` 200: CopySummary
- `GET /v1/copies/{run_id}` 200: CopySummary
- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig

The component schema of each of these models has exactly these `properties`:
- BudgetVersion: {request_id, amount_eur, set_by, set_at}
- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}
- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}
- BudgetNoticePage: {items, page, size, total}
- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}
- CostsPage: {items, page, size, total}
- RequestCostsItem: {request_id, total_eur, kinds, runs}
- KindCostItem: {kind, cost_eur, run_count}
- RunCostItem: {run_id, request_id, kind, cost_eur, turns}
- QualitySummary: {from, to, figures, kinds, enough, message}
- RequestVoteReceipt: {request_id, state, voted_at}
- McpConfig: {mcpServers}

No 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.

### <a id="k14"></a>K14: Vote endpoints return a model or nothing

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K08](#k08) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/request/vote.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/request/vote -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/request-votes` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.

**Brief:**

In `backend/devops/src/erp_devops/api/v1/request/vote.py`, convert two endpoints, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):
- `cast` returns `RequestVoteReceipt.from_vote(vote)`, keeping `status_code=status.HTTP_201_CREATED` on its decorator.
- `withdraw` is annotated `-> None` with `status_code=status.HTTP_204_NO_CONTENT` on its decorator, and its body returns nothing. This is the one exception D587 allows.

Remove the `JSONResponse` and `Response` imports. Keep the body validation, the logs and `company_votes` and `public` as they are. Update each docstring's `Returns:`, and drop the `Returns:` of `withdraw`. The JSON bodies and status codes must stay identical, as the tests in `backend/devops/tests/api/v1/request/vote/` pin them: do not change them. Do not touch `openapi-before.json`.

Interface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).

Return types, by router:
- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.
  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)
  - `list_cases -> ListPage`
  - `case -> VulnerabilityCaseItem`
  - `history -> List[VulnerabilityCase]`
  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`
- `spend/budget.py`:
  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)
  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)
  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)
  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)
- `spend/cost.py`:
  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)
  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)
- `agent/devops_agent.py`:
  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `list_runs -> List[DevOpsAgentRun]`
  - `get_run -> DevOpsAgentRun`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {"model": AuditEntry, "description": "The read is refused: its audit entry."}}`.
  - `change_right` and `list_rights` are unchanged.
- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.
- `request/status.py`:
  - `record_event -> List[RequestStatus]`
  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
- `request/vote.py`:
  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)
- `copy/copy.py`:
  - `refresh -> CopySummary`
  - `status -> CopySummary`
  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`

Existing models and their modules:
- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`
- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`
- `ListPage`: `erp_models.paging.list_page.list_page`
- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`
- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`
- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`
- `RequestStatus`: `erp_models.records.request.status`
- `RequestNotice`: `erp_models.records.request.notice.notice`
- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`
- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`

New models of T1.49 (`S` stands for `erp_models.schema.responses`):
- `BudgetVersion`: `S.spend.budget_version.budget_version`
- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`
- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`
- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`
- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`
- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`
- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`
- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`
- `CostsPage`: `S.spend.costs_page.costs_page`
- `QualitySummary`: `S.agent.quality_summary.quality_summary`
- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`

OpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content["application/json"].schema` is either `{"$ref": ...}` or, for a list, `{"type": "array", "items": {"$ref": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:
- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases` 200: ListPage
- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase
- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem
- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion
- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus
- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission
- `GET /v1/budget-notices` 200: BudgetNoticePage
- `GET /v1/costs/requests` 200: CostsPage
- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem
- `POST /v1/agent-runs` 201: DevOpsAgentRun
- `GET /v1/agent-runs` 200: array of DevOpsAgentRun
- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry
- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun
- `GET /v1/quality` 200: QualitySummary
- `POST /v1/request-statuses/github-events` 200: array of RequestStatus
- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice
- `POST /v1/request-votes` 201: RequestVoteReceipt
- `DELETE /v1/request-votes/{request_id}` 204: no `content`
- `POST /v1/copies` 200: CopySummary
- `GET /v1/copies/{run_id}` 200: CopySummary
- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig

The component schema of each of these models has exactly these `properties`:
- BudgetVersion: {request_id, amount_eur, set_by, set_at}
- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}
- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}
- BudgetNoticePage: {items, page, size, total}
- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}
- CostsPage: {items, page, size, total}
- RequestCostsItem: {request_id, total_eur, kinds, runs}
- KindCostItem: {kind, cost_eur, run_count}
- RunCostItem: {run_id, request_id, kind, cost_eur, turns}
- QualitySummary: {from, to, figures, kinds, enough, message}
- RequestVoteReceipt: {request_id, state, voted_at}
- McpConfig: {mcpServers}

No 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.

### <a id="k15"></a>K15: Quality endpoint returns QualitySummary

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K08](#k08) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/agent/quality.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/agent/quality -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names `/v1/quality` or `QualitySummary`. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.

**Brief:**

In `backend/devops/src/erp_devops/api/v1/agent/quality.py`, make `report` return `QualitySummary.from_report(result)` instead of a hand-built dictionary, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md). The JSON keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message` through the model's aliases. Keep the UTC handling of naive dates, the logs and the role guard. Remove the `JsonValue` and `Dict` imports if nothing else uses them. Update the docstring's `Returns:`. The JSON body must stay identical, as the tests in `backend/devops/tests/api/v1/agent/quality/` pin it (S-F25-19): do not change them. Do not touch `openapi-before.json`.

Interface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).

Return types, by router:
- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.
  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)
  - `list_cases -> ListPage`
  - `case -> VulnerabilityCaseItem`
  - `history -> List[VulnerabilityCase]`
  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`
- `spend/budget.py`:
  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)
  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)
  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)
  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)
- `spend/cost.py`:
  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)
  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)
- `agent/devops_agent.py`:
  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `list_runs -> List[DevOpsAgentRun]`
  - `get_run -> DevOpsAgentRun`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {"model": AuditEntry, "description": "The read is refused: its audit entry."}}`.
  - `change_right` and `list_rights` are unchanged.
- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.
- `request/status.py`:
  - `record_event -> List[RequestStatus]`
  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
- `request/vote.py`:
  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)
- `copy/copy.py`:
  - `refresh -> CopySummary`
  - `status -> CopySummary`
  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`

Existing models and their modules:
- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`
- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`
- `ListPage`: `erp_models.paging.list_page.list_page`
- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`
- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`
- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`
- `RequestStatus`: `erp_models.records.request.status`
- `RequestNotice`: `erp_models.records.request.notice.notice`
- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`
- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`

New models of T1.49 (`S` stands for `erp_models.schema.responses`):
- `BudgetVersion`: `S.spend.budget_version.budget_version`
- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`
- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`
- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`
- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`
- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`
- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`
- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`
- `CostsPage`: `S.spend.costs_page.costs_page`
- `QualitySummary`: `S.agent.quality_summary.quality_summary`
- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`

OpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content["application/json"].schema` is either `{"$ref": ...}` or, for a list, `{"type": "array", "items": {"$ref": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:
- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases` 200: ListPage
- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase
- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem
- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion
- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus
- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission
- `GET /v1/budget-notices` 200: BudgetNoticePage
- `GET /v1/costs/requests` 200: CostsPage
- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem
- `POST /v1/agent-runs` 201: DevOpsAgentRun
- `GET /v1/agent-runs` 200: array of DevOpsAgentRun
- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry
- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun
- `GET /v1/quality` 200: QualitySummary
- `POST /v1/request-statuses/github-events` 200: array of RequestStatus
- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice
- `POST /v1/request-votes` 201: RequestVoteReceipt
- `DELETE /v1/request-votes/{request_id}` 204: no `content`
- `POST /v1/copies` 200: CopySummary
- `GET /v1/copies/{run_id}` 200: CopySummary
- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig

The component schema of each of these models has exactly these `properties`:
- BudgetVersion: {request_id, amount_eur, set_by, set_at}
- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}
- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}
- BudgetNoticePage: {items, page, size, total}
- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}
- CostsPage: {items, page, size, total}
- RequestCostsItem: {request_id, total_eur, kinds, runs}
- KindCostItem: {kind, cost_eur, run_count}
- RunCostItem: {run_id, request_id, kind, cost_eur, turns}
- QualitySummary: {from, to, figures, kinds, enough, message}
- RequestVoteReceipt: {request_id, state, voted_at}
- McpConfig: {mcpServers}

No 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.

### <a id="k16"></a>K16: Budget endpoints return their models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K06](#k06) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/spend/budget.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/spend/budget -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/requests/{request_id}/budget`, `/run-admission` or `/v1/budget-notices` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.

**Brief:**

In `backend/devops/src/erp_devops/api/v1/spend/budget.py`, make the four endpoints return the new spend models instead of renamed dictionaries, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):
- `set_budget` returns `BudgetVersion.from_budget(saved)`.
- `budget` returns `RequestBudgetStatus.from_status(...)`.
- `run_admission` returns `RequestRunAdmission.from_admission(admission)`.
- `notices` returns a `BudgetNoticePage` of `BudgetNoticeItem.from_notice(...)`, with the same slicing, page, size and total as today.

Keep the body validation of `set_budget`, its exceptions, the role guards and the logs. Remove the dictionary-renaming code and any `JsonValue` import that nothing uses any more: `payload` keeps `Dict[str, JsonValue]`. Update each docstring's `Returns:`. The JSON bodies must stay identical, as the tests in `backend/devops/tests/api/v1/spend/budget/` pin them: do not change them. If a model of K06 serialises a value differently, report it in `blocked_by` (TKT-19) rather than working around it. Do not touch `openapi-before.json`.

Interface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).

Return types, by router:
- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.
  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)
  - `list_cases -> ListPage`
  - `case -> VulnerabilityCaseItem`
  - `history -> List[VulnerabilityCase]`
  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`
- `spend/budget.py`:
  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)
  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)
  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)
  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)
- `spend/cost.py`:
  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)
  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)
- `agent/devops_agent.py`:
  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `list_runs -> List[DevOpsAgentRun]`
  - `get_run -> DevOpsAgentRun`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {"model": AuditEntry, "description": "The read is refused: its audit entry."}}`.
  - `change_right` and `list_rights` are unchanged.
- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.
- `request/status.py`:
  - `record_event -> List[RequestStatus]`
  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
- `request/vote.py`:
  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)
- `copy/copy.py`:
  - `refresh -> CopySummary`
  - `status -> CopySummary`
  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`

Existing models and their modules:
- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`
- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`
- `ListPage`: `erp_models.paging.list_page.list_page`
- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`
- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`
- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`
- `RequestStatus`: `erp_models.records.request.status`
- `RequestNotice`: `erp_models.records.request.notice.notice`
- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`
- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`

New models of T1.49 (`S` stands for `erp_models.schema.responses`):
- `BudgetVersion`: `S.spend.budget_version.budget_version`
- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`
- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`
- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`
- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`
- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`
- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`
- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`
- `CostsPage`: `S.spend.costs_page.costs_page`
- `QualitySummary`: `S.agent.quality_summary.quality_summary`
- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`

OpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content["application/json"].schema` is either `{"$ref": ...}` or, for a list, `{"type": "array", "items": {"$ref": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:
- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases` 200: ListPage
- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase
- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem
- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion
- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus
- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission
- `GET /v1/budget-notices` 200: BudgetNoticePage
- `GET /v1/costs/requests` 200: CostsPage
- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem
- `POST /v1/agent-runs` 201: DevOpsAgentRun
- `GET /v1/agent-runs` 200: array of DevOpsAgentRun
- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry
- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun
- `GET /v1/quality` 200: QualitySummary
- `POST /v1/request-statuses/github-events` 200: array of RequestStatus
- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice
- `POST /v1/request-votes` 201: RequestVoteReceipt
- `DELETE /v1/request-votes/{request_id}` 204: no `content`
- `POST /v1/copies` 200: CopySummary
- `GET /v1/copies/{run_id}` 200: CopySummary
- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig

The component schema of each of these models has exactly these `properties`:
- BudgetVersion: {request_id, amount_eur, set_by, set_at}
- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}
- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}
- BudgetNoticePage: {items, page, size, total}
- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}
- CostsPage: {items, page, size, total}
- RequestCostsItem: {request_id, total_eur, kinds, runs}
- KindCostItem: {kind, cost_eur, run_count}
- RunCostItem: {run_id, request_id, kind, cost_eur, turns}
- QualitySummary: {from, to, figures, kinds, enough, message}
- RequestVoteReceipt: {request_id, state, voted_at}
- McpConfig: {mcpServers}

No 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.

### <a id="k17"></a>K17: Cost endpoints return their models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K07](#k07) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/spend/cost.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/v1/spend/cost -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/costs` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.

**Brief:**

In `backend/devops/src/erp_devops/api/v1/spend/cost.py`, make the two endpoints return models instead of hand-built dictionaries, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):
- `page` returns `CostsPage.from_costs_page(result)`.
- `request_costs` returns `RequestCostsItem.from_request_costs(found)`.

Keep the query bounds, the role guard and the logs. Remove the `JsonValue` and `Dict` imports if nothing uses them. Update each docstring's `Returns:`. The JSON bodies must stay identical, money included: `str(Decimal)` today. The tests in `backend/devops/tests/api/v1/spend/cost/` pin them: do not change them. If a model of K07 serialises a value differently, report it in `blocked_by` (TKT-19). Do not touch `openapi-before.json`.

Interface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).

Return types, by router:
- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.
  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)
  - `list_cases -> ListPage`
  - `case -> VulnerabilityCaseItem`
  - `history -> List[VulnerabilityCase]`
  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`
- `spend/budget.py`:
  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)
  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)
  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)
  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)
- `spend/cost.py`:
  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)
  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)
- `agent/devops_agent.py`:
  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `list_runs -> List[DevOpsAgentRun]`
  - `get_run -> DevOpsAgentRun`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description="The read an agent asks to make.")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {"model": AuditEntry, "description": "The read is refused: its audit entry."}}`.
  - `change_right` and `list_rights` are unchanged.
- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.
- `request/status.py`:
  - `record_event -> List[RequestStatus]`
  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)
- `request/vote.py`:
  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)
  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)
- `copy/copy.py`:
  - `refresh -> CopySummary`
  - `status -> CopySummary`
  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`

Existing models and their modules:
- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`
- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`
- `ListPage`: `erp_models.paging.list_page.list_page`
- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`
- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`
- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`
- `RequestStatus`: `erp_models.records.request.status`
- `RequestNotice`: `erp_models.records.request.notice.notice`
- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`
- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`

New models of T1.49 (`S` stands for `erp_models.schema.responses`):
- `BudgetVersion`: `S.spend.budget_version.budget_version`
- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`
- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`
- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`
- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`
- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`
- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`
- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`
- `CostsPage`: `S.spend.costs_page.costs_page`
- `QualitySummary`: `S.agent.quality_summary.quality_summary`
- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`

OpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content["application/json"].schema` is either `{"$ref": ...}` or, for a list, `{"type": "array", "items": {"$ref": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:
- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases` 200: ListPage
- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase
- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem
- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem
- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion
- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus
- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission
- `GET /v1/budget-notices` 200: BudgetNoticePage
- `GET /v1/costs/requests` 200: CostsPage
- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem
- `POST /v1/agent-runs` 201: DevOpsAgentRun
- `GET /v1/agent-runs` 200: array of DevOpsAgentRun
- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry
- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun
- `GET /v1/quality` 200: QualitySummary
- `POST /v1/request-statuses/github-events` 200: array of RequestStatus
- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice
- `POST /v1/request-votes` 201: RequestVoteReceipt
- `DELETE /v1/request-votes/{request_id}` 204: no `content`
- `POST /v1/copies` 200: CopySummary
- `GET /v1/copies/{run_id}` 200: CopySummary
- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig

The component schema of each of these models has exactly these `properties`:
- BudgetVersion: {request_id, amount_eur, set_by, set_at}
- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}
- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}
- BudgetNoticePage: {items, page, size, total}
- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}
- CostsPage: {items, page, size, total}
- RequestCostsItem: {request_id, total_eur, kinds, runs}
- KindCostItem: {kind, cost_eur, run_count}
- RunCostItem: {run_id, request_id, kind, cost_eur, turns}
- QualitySummary: {from, to, figures, kinds, enough, message}
- RequestVoteReceipt: {request_id, state, voted_at}
- McpConfig: {mcpServers}

No 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.

### <a id="k19"></a>K19: AGENT.md and the conventions page state D587

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K09](#k09) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `docs/technical/architecture/conventions.md`

**Done when:** `AGENT.md` and `docs/technical/architecture/conventions.md` state the D587 rule with its link and name `tests/conventions/responses/`, and `git diff --stat` shows only these two files changed by this task.

**Brief:**

Write D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md) into the two documents it names, as the decision's Consequences ask.

(1) `AGENT.md`, "Layout": under the bullet "Every endpoint follows the FastAPI standard" (D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md), add that every endpoint returns a Pydantic model of `erp_models`, or a `List` of one. That model comes from `schema/responses/<domain>/`, or is an existing model of `records/` or `outputs/` that is the whole answer, and its return annotation names it. An endpoint never returns a dictionary, a `JsonValue`, a `JSONResponse` or another `Response`. A fixed status code goes on the decorator, and one that depends on the outcome on an injected `response: Response`, with the other codes in `responses=`. A `204` endpoint returns `None` with `status_code=204`. The exception handlers and the A2A and MCP endpoints are left out.

(2) `AGENT.md`, "Rules a test enforces": name `tests/conventions/responses/` beside the router, tag and mirror tests.

(3) `docs/technical/architecture/conventions.md`: add the rule entry in the shape of the D586 tag entry. It names the three breaches the test catches and the exemptions, and links D587 and `tests/conventions/responses/`.

Write plain British English, with no em dashes. Change nothing else in either file. The specifications of `docs/specs/` are read-only.

### <a id="k21"></a>K21: README and graph of the models library

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K06](#k06), [K07](#k07), [K08](#k08) | none |

**Files** (only this task may change them in its wave):

- `backend/models/README.md`
- `backend/models/.graphify/graph.svg`
- `backend/models/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.

**Brief:**

Update `backend/models/README.md` for the new response models of `schema/responses/` (TKT-29, the `readme` skill in `.claude/skills/readme/`): the spend answers `BudgetVersion`, `RequestBudgetStatus`, `RequestRunAdmission`, `BudgetNoticeItem`, `BudgetNoticePage`, `KindCostItem`, `RunCostItem`, `RequestCostsItem` and `CostsPage`, plus `agent/QualitySummary` and `request/RequestVoteReceipt`. Explain that they exist because every endpoint returns a Pydantic model (D587, docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; the `schema/responses/<domain>/` kind of docs/technical/architecture/repository-layout.md). Keep the README in the shape of the root one. Then redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. Do not edit `backend/models/importers.yaml` or `backend/README.md`: integration regenerates them.

### <a id="k18"></a>K18: Regenerate the devops OpenAPI snapshot

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/openapi-before.json`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes, `uv run pytest tests/conventions -n 2` passes (with `tests/conventions/responses/test_responses.py`), and the old and new documents differ only in operation `responses` and `components.schemas`.

**Brief:**

Once every router is converted, regenerate `backend/devops/tests/api/openapi-before.json` from `AppFactory(DevOpsConfig()).build().openapi()`. Write it as `json.dumps(document, indent=2, sort_keys=True)` plus a final newline, as `test_openapi.py` checks. Use a one-off `uv run --package devops python -c ...` in your worktree, and leave no script or file behind (TKT-27). D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md) allows only the response schemas to change. Before you hand off, compare the old and new documents with a throwaway snippet. Only `responses` entries of operations and `components.schemas` may differ, plus the 403 entry of `POST /v1/agent-runs/reads`. Every path, method, parameter, request body, tag, summary, `operationId` and status code must be the same. If anything else changed, do not regenerate over it: report the router and the difference in `blocked_by` (TKT-19). Then run the whole devops suite and the conventions tests, which now include `tests/conventions/responses/`.

### <a id="k20"></a>K20: README and graph of devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K18](#k18) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

Update `backend/devops/README.md` for T1.49 (TKT-29, the `readme` skill in `.claude/skills/readme/`). Its API section must say that every endpoint returns a Pydantic model of `erp_models` (D587, docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). It must also say that the response schemas of the OpenAPI document are now typed, that `withdraw` answers 204 with no body, and that `authorise_read` sets 403 on an injected response. Keep the README in the shape of the root one, with its Mermaid diagram. Then redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Do not edit `backend/README.md`: it is a container README, and integration redraws it.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the spend budget response models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/schema/responses/spend/budget_version/test_budget_version.py",
      "backend/models/tests/schema/responses/spend/request_budget_status/test_request_budget_status.py",
      "backend/models/tests/schema/responses/spend/request_run_admission/test_request_run_admission.py",
      "backend/models/tests/schema/responses/spend/budget_notice_item/test_budget_notice_item.py",
      "backend/models/tests/schema/responses/spend/budget_notice_page/test_budget_notice_page.py"
    ],
    "brief": "Write, before the code, the tests of the five new response models that the budget endpoints of `backend/devops/src/erp_devops/api/v1/spend/budget.py` will return, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md): one model per answer, the dictionary's keys as fields under the same names, in `backend/models/src/erp_models/schema/responses/spend/` (docs/technical/architecture/repository-layout.md, the `schema/responses/<domain>/` kind). Each file has one `Test<Model>` class with the six tests of AGENT.md (`test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`) and a test of its classmethod constructor when it has one, built from a real source model (RequestBudget, BudgetStatus, RunAdmission, BudgetNotice), never a mock. Use `pytest.raises` with the precise exception and `pytest.mark.parametrize` for the bad values. Also test that each model validates its own `model_dump(mode=\"json\")` back to an equal model, because FastAPI re-validates the JSON dump of a returned model. Follow the precedent of `backend/models/tests/schema/responses/spend/budget_status/test_budget_status.py`. No docstrings, banners or import comments in tests; no `__init__.py`.\n\nInterface (the tests and the code meet on it): Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN`/`<FIELD>_MAX` ClassVars.\n- Texts must be `str`. They are stripped and refused when empty.\n- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.\n- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.\n- Enums accept the member or its value.\n- A nested model accepts the model or a `dict` of its fields.\n- A list must be a `list`.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`, and callers import them from the `exceptions` package. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\nModels (package `erp_models.schema.responses.spend`):\n\n1. `budget_version.budget_version.BudgetVersion`.\n   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`, `AMOUNT_EUR_MIN: ClassVar[Decimal] = Decimal(\"0.01\")`.\n   - Fields: `request_id: int` (required, >= REQUEST_ID_MIN), `amount_eur: Decimal` (required, >= AMOUNT_EUR_MIN), `set_by: str` (required), `set_at: datetime` (required).\n   - Exceptions (`budget_version.exceptions`): `SEInvalidBudgetVersionException`, `SEBudgetVersionInvalidAmountEur`, `SEBudgetVersionInvalidRequestId`, `SEBudgetVersionInvalidSetAt`, `SEBudgetVersionInvalidSetBy`.\n   - `@classmethod def from_budget(cls, budget: RequestBudget) -> BudgetVersion`: `request_id=budget.request`, the other fields as they are (`RequestBudget` from `erp_models.records.spend.request_budget.request_budget`).\n\n2. `request_budget_status.request_budget_status.RequestBudgetStatus`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `AMOUNT_EUR_MIN = Decimal(\"0.01\")`, `SPENT_EUR_MIN = Decimal(\"0\")`, `SHARE_PCT_MIN = Decimal(\"0\")`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`.\n   - Fields: `request_id: int` (required), `amount_eur: Optional[Decimal] = None` (>= AMOUNT_EUR_MIN when given), `spent_eur: Decimal` (required, >= SPENT_EUR_MIN), `share_pct: Decimal = Decimal(\"0\")` (>= SHARE_PCT_MIN), `state: BudgetState = BudgetState.WITHIN` (`BudgetState` from `erp_models.schema.responses.spend.budget_status.enums`), `thresholds_reached: List[int] = Field(default_factory=list, ...)` (each a whole number from THRESHOLD_PCT_MIN to THRESHOLD_PCT_MAX, `bool` refused).\n   - Exceptions: `SEInvalidRequestBudgetStatusException`, `SERequestBudgetStatusInvalidAmountEur`, `SERequestBudgetStatusInvalidRequestId`, `SERequestBudgetStatusInvalidSharePct`, `SERequestBudgetStatusInvalidSpentEur`, `SERequestBudgetStatusInvalidState`, `SERequestBudgetStatusInvalidThresholdsReached`.\n   - `@classmethod def from_status(cls, status: BudgetStatus) -> RequestBudgetStatus`: `request_id=status.request`, the other fields as they are (`BudgetStatus` from `erp_models.schema.responses.spend.budget_status.budget_status`).\n\n3. `request_run_admission.request_run_admission.RequestRunAdmission`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `TURN_LIMIT_MIN = 1`.\n   - Fields: `request_id: int` (required), `kind: str` (required), `decision: AdmissionDecision` (required, from `erp_models.schema.responses.spend.run_admission.enums`), `turn_limit: Optional[int] = None` (>= TURN_LIMIT_MIN when given), `status: RequestBudgetStatus` (required).\n   - Exceptions: `SEInvalidRequestRunAdmissionException`, `SERequestRunAdmissionInvalidDecision`, `SERequestRunAdmissionInvalidKind`, `SERequestRunAdmissionInvalidRequestId`, `SERequestRunAdmissionInvalidStatus`, `SERequestRunAdmissionInvalidTurnLimit`.\n   - `@classmethod def from_admission(cls, admission: RunAdmission) -> RequestRunAdmission`: `request_id=admission.request`, `kind=admission.work_kind`, `decision` and `turn_limit` as they are, `status=RequestBudgetStatus.from_status(admission.status)` (`RunAdmission` from `erp_models.schema.responses.spend.run_admission.run_admission`).\n\n4. `budget_notice_item.budget_notice_item.BudgetNoticeItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`, `SPENT_EUR_MIN = Decimal(\"0\")`, `AMOUNT_EUR_MIN = Decimal(\"0.01\")`, `RECIPIENTS_DEFAULT: ClassVar[str] = \"maintainers\"`.\n   - Fields: `request_id: int` (required), `kind: BudgetNoticeKind` (required, from `erp_models.records.spend.budget_notice.enums`), `threshold_pct: int` (required, MIN to MAX), `spent_eur: Decimal` (required), `amount_eur: Decimal` (required), `raised_at: datetime` (required), `recipients: str = RECIPIENTS_DEFAULT`.\n   - Exceptions: `SEInvalidBudgetNoticeItemException`, `SEBudgetNoticeItemInvalidAmountEur`, `SEBudgetNoticeItemInvalidKind`, `SEBudgetNoticeItemInvalidRaisedAt`, `SEBudgetNoticeItemInvalidRecipients`, `SEBudgetNoticeItemInvalidRequestId`, `SEBudgetNoticeItemInvalidSpentEur`, `SEBudgetNoticeItemInvalidThresholdPct`.\n   - `@classmethod def from_notice(cls, notice: BudgetNotice) -> BudgetNoticeItem`: `request_id=notice.request`, `kind=notice.notice_kind`, the other fields as they are (`BudgetNotice` from `erp_models.records.spend.budget_notice.budget_notice`).\n\n5. `budget_notice_page.budget_notice_page.BudgetNoticePage`.\n   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.\n   - Fields: `items: List[BudgetNoticeItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.\n   - Exceptions: `SEInvalidBudgetNoticePageException`, `SEBudgetNoticePageInvalidItems`, `SEBudgetNoticePageInvalidPage`, `SEBudgetNoticePageInvalidSize`, `SEBudgetNoticePageInvalidTotal`.\n   - No classmethod.\n\nTests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor when there is one.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/models/tests/schema/responses/spend/budget_version backend/models/tests/schema/responses/spend/request_budget_status backend/models/tests/schema/responses/spend/request_run_admission backend/models/tests/schema/responses/spend/budget_notice_item backend/models/tests/schema/responses/spend/budget_notice_page` collects every test, and the only errors are imports of the pinned modules not written yet, which the hand-off reports.",
    "interface": "Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN`/`<FIELD>_MAX` ClassVars.\n- Texts must be `str`. They are stripped and refused when empty.\n- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.\n- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.\n- Enums accept the member or its value.\n- A nested model accepts the model or a `dict` of its fields.\n- A list must be a `list`.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`, and callers import them from the `exceptions` package. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\nModels (package `erp_models.schema.responses.spend`):\n\n1. `budget_version.budget_version.BudgetVersion`.\n   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`, `AMOUNT_EUR_MIN: ClassVar[Decimal] = Decimal(\"0.01\")`.\n   - Fields: `request_id: int` (required, >= REQUEST_ID_MIN), `amount_eur: Decimal` (required, >= AMOUNT_EUR_MIN), `set_by: str` (required), `set_at: datetime` (required).\n   - Exceptions (`budget_version.exceptions`): `SEInvalidBudgetVersionException`, `SEBudgetVersionInvalidAmountEur`, `SEBudgetVersionInvalidRequestId`, `SEBudgetVersionInvalidSetAt`, `SEBudgetVersionInvalidSetBy`.\n   - `@classmethod def from_budget(cls, budget: RequestBudget) -> BudgetVersion`: `request_id=budget.request`, the other fields as they are (`RequestBudget` from `erp_models.records.spend.request_budget.request_budget`).\n\n2. `request_budget_status.request_budget_status.RequestBudgetStatus`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `AMOUNT_EUR_MIN = Decimal(\"0.01\")`, `SPENT_EUR_MIN = Decimal(\"0\")`, `SHARE_PCT_MIN = Decimal(\"0\")`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`.\n   - Fields: `request_id: int` (required), `amount_eur: Optional[Decimal] = None` (>= AMOUNT_EUR_MIN when given), `spent_eur: Decimal` (required, >= SPENT_EUR_MIN), `share_pct: Decimal = Decimal(\"0\")` (>= SHARE_PCT_MIN), `state: BudgetState = BudgetState.WITHIN` (`BudgetState` from `erp_models.schema.responses.spend.budget_status.enums`), `thresholds_reached: List[int] = Field(default_factory=list, ...)` (each a whole number from THRESHOLD_PCT_MIN to THRESHOLD_PCT_MAX, `bool` refused).\n   - Exceptions: `SEInvalidRequestBudgetStatusException`, `SERequestBudgetStatusInvalidAmountEur`, `SERequestBudgetStatusInvalidRequestId`, `SERequestBudgetStatusInvalidSharePct`, `SERequestBudgetStatusInvalidSpentEur`, `SERequestBudgetStatusInvalidState`, `SERequestBudgetStatusInvalidThresholdsReached`.\n   - `@classmethod def from_status(cls, status: BudgetStatus) -> RequestBudgetStatus`: `request_id=status.request`, the other fields as they are (`BudgetStatus` from `erp_models.schema.responses.spend.budget_status.budget_status`).\n\n3. `request_run_admission.request_run_admission.RequestRunAdmission`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `TURN_LIMIT_MIN = 1`.\n   - Fields: `request_id: int` (required), `kind: str` (required), `decision: AdmissionDecision` (required, from `erp_models.schema.responses.spend.run_admission.enums`), `turn_limit: Optional[int] = None` (>= TURN_LIMIT_MIN when given), `status: RequestBudgetStatus` (required).\n   - Exceptions: `SEInvalidRequestRunAdmissionException`, `SERequestRunAdmissionInvalidDecision`, `SERequestRunAdmissionInvalidKind`, `SERequestRunAdmissionInvalidRequestId`, `SERequestRunAdmissionInvalidStatus`, `SERequestRunAdmissionInvalidTurnLimit`.\n   - `@classmethod def from_admission(cls, admission: RunAdmission) -> RequestRunAdmission`: `request_id=admission.request`, `kind=admission.work_kind`, `decision` and `turn_limit` as they are, `status=RequestBudgetStatus.from_status(admission.status)` (`RunAdmission` from `erp_models.schema.responses.spend.run_admission.run_admission`).\n\n4. `budget_notice_item.budget_notice_item.BudgetNoticeItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`, `SPENT_EUR_MIN = Decimal(\"0\")`, `AMOUNT_EUR_MIN = Decimal(\"0.01\")`, `RECIPIENTS_DEFAULT: ClassVar[str] = \"maintainers\"`.\n   - Fields: `request_id: int` (required), `kind: BudgetNoticeKind` (required, from `erp_models.records.spend.budget_notice.enums`), `threshold_pct: int` (required, MIN to MAX), `spent_eur: Decimal` (required), `amount_eur: Decimal` (required), `raised_at: datetime` (required), `recipients: str = RECIPIENTS_DEFAULT`.\n   - Exceptions: `SEInvalidBudgetNoticeItemException`, `SEBudgetNoticeItemInvalidAmountEur`, `SEBudgetNoticeItemInvalidKind`, `SEBudgetNoticeItemInvalidRaisedAt`, `SEBudgetNoticeItemInvalidRecipients`, `SEBudgetNoticeItemInvalidRequestId`, `SEBudgetNoticeItemInvalidSpentEur`, `SEBudgetNoticeItemInvalidThresholdPct`.\n   - `@classmethod def from_notice(cls, notice: BudgetNotice) -> BudgetNoticeItem`: `request_id=notice.request`, `kind=notice.notice_kind`, the other fields as they are (`BudgetNotice` from `erp_models.records.spend.budget_notice.budget_notice`).\n\n5. `budget_notice_page.budget_notice_page.BudgetNoticePage`.\n   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.\n   - Fields: `items: List[BudgetNoticeItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.\n   - Exceptions: `SEInvalidBudgetNoticePageException`, `SEBudgetNoticePageInvalidItems`, `SEBudgetNoticePageInvalidPage`, `SEBudgetNoticePageInvalidSize`, `SEBudgetNoticePageInvalidTotal`.\n   - No classmethod.\n\nTests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor when there is one.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the spend cost response models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/schema/responses/spend/kind_cost_item/test_kind_cost_item.py",
      "backend/models/tests/schema/responses/spend/run_cost_item/test_run_cost_item.py",
      "backend/models/tests/schema/responses/spend/request_costs_item/test_request_costs_item.py",
      "backend/models/tests/schema/responses/spend/costs_page/test_costs_page.py"
    ],
    "brief": "Write, before the code, the tests of the four new response models that the cost endpoints of `backend/devops/src/erp_devops/api/v1/spend/cost.py` will return, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). The answer keeps the keys it has today (`request_id`, `kind`, `run_count`...), so the models carry them as fields, in `backend/models/src/erp_models/schema/responses/spend/` (docs/technical/architecture/repository-layout.md). Each file has one `Test<Model>` class with the six tests of AGENT.md and a test of its classmethod constructor. Build the constructor's source from real models (KindCost, RunCost, RequestCosts, RequestCostsPage), never a mock. Also test that the JSON dump of a model validates back to an equal model, and that a decimal keeps its digits: `cost_eur=Decimal(\"1.50\")` dumps to \"1.50\" in mode json. Follow the precedent of `backend/models/tests/schema/responses/spend/kind_cost/test_kind_cost.py`. No docstrings, banners or import comments in tests; no `__init__.py`.\n\nInterface (the tests and the code meet on it): Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.\n- Texts must be `str`. They are stripped and refused when empty.\n- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.\n- A nested model accepts the model or a `dict` of its fields.\n- A list must be a `list`.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\nModels (package `erp_models.schema.responses.spend`):\n\n1. `kind_cost_item.kind_cost_item.KindCostItem`.\n   - ClassVars: `COST_EUR_MIN: ClassVar[Decimal] = Decimal(\"0\")`, `RUN_COUNT_MIN: ClassVar[int] = 0`.\n   - Fields: `kind: str` (required), `cost_eur: Decimal` (required), `run_count: int` (required).\n   - Exceptions (`kind_cost_item.exceptions`): `SEInvalidKindCostItemException`, `SEKindCostItemInvalidCostEur`, `SEKindCostItemInvalidKind`, `SEKindCostItemInvalidRunCount`.\n   - `@classmethod def from_kind_cost(cls, line: KindCost) -> KindCostItem`: `kind=line.work_kind`, `cost_eur=line.cost_eur`, `run_count=line.runs` (`KindCost` from `erp_models.schema.responses.spend.kind_cost.kind_cost`).\n\n2. `run_cost_item.run_cost_item.RunCostItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `COST_EUR_MIN = Decimal(\"0\")`, `TURNS_MIN = 0`.\n   - Fields: `run_id: str`, `request_id: int`, `kind: str`, `cost_eur: Decimal`, `turns: int` (all required).\n   - Exceptions: `SEInvalidRunCostItemException`, `SERunCostItemInvalidCostEur`, `SERunCostItemInvalidKind`, `SERunCostItemInvalidRequestId`, `SERunCostItemInvalidRunId`, `SERunCostItemInvalidTurns`.\n   - `@classmethod def from_run_cost(cls, run: RunCost) -> RunCostItem`: `run_id=run.run_id`, `request_id=run.request`, `kind=run.work_kind`, `cost_eur=run.cost_eur`, `turns=run.turns` (`RunCost` from `erp_models.records.spend.run_cost.run_cost`).\n\n3. `request_costs_item.request_costs_item.RequestCostsItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `TOTAL_EUR_MIN = Decimal(\"0\")`.\n   - Fields: `request_id: int` (required), `total_eur: Decimal` (required), `kinds: List[KindCostItem] = Field(default_factory=list, ...)`, `runs: List[RunCostItem] = Field(default_factory=list, ...)`.\n   - Exceptions: `SEInvalidRequestCostsItemException`, `SERequestCostsItemInvalidKinds`, `SERequestCostsItemInvalidRequestId`, `SERequestCostsItemInvalidRuns`, `SERequestCostsItemInvalidTotalEur`.\n   - `@classmethod def from_request_costs(cls, costs: RequestCosts) -> RequestCostsItem`: `request_id=costs.request`, `total_eur=costs.total_eur`, `kinds=[KindCostItem.from_kind_cost(line) for line in costs.kinds]`, `runs=[RunCostItem.from_run_cost(run) for run in costs.runs]` (`RequestCosts` from `erp_models.schema.responses.spend.request_costs.request_costs`).\n\n4. `costs_page.costs_page.CostsPage`.\n   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.\n   - Fields: `items: List[RequestCostsItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.\n   - Exceptions: `SEInvalidCostsPageException`, `SECostsPageInvalidItems`, `SECostsPageInvalidPage`, `SECostsPageInvalidSize`, `SECostsPageInvalidTotal`.\n   - `@classmethod def from_costs_page(cls, costs_page: RequestCostsPage) -> CostsPage`: `items=[RequestCostsItem.from_request_costs(item) for item in costs_page.items]`, `page`, `size` and `total` as they are (`RequestCostsPage` from `erp_models.schema.responses.spend.request_costs_page.request_costs_page`).\n\nTests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip` and a test of the classmethod constructor.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/models/tests/schema/responses/spend/kind_cost_item backend/models/tests/schema/responses/spend/run_cost_item backend/models/tests/schema/responses/spend/request_costs_item backend/models/tests/schema/responses/spend/costs_page` collects every test, and the only errors are imports of the pinned modules not written yet, which the hand-off reports.",
    "interface": "Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.\n- Texts must be `str`. They are stripped and refused when empty.\n- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.\n- A nested model accepts the model or a `dict` of its fields.\n- A list must be a `list`.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\nModels (package `erp_models.schema.responses.spend`):\n\n1. `kind_cost_item.kind_cost_item.KindCostItem`.\n   - ClassVars: `COST_EUR_MIN: ClassVar[Decimal] = Decimal(\"0\")`, `RUN_COUNT_MIN: ClassVar[int] = 0`.\n   - Fields: `kind: str` (required), `cost_eur: Decimal` (required), `run_count: int` (required).\n   - Exceptions (`kind_cost_item.exceptions`): `SEInvalidKindCostItemException`, `SEKindCostItemInvalidCostEur`, `SEKindCostItemInvalidKind`, `SEKindCostItemInvalidRunCount`.\n   - `@classmethod def from_kind_cost(cls, line: KindCost) -> KindCostItem`: `kind=line.work_kind`, `cost_eur=line.cost_eur`, `run_count=line.runs` (`KindCost` from `erp_models.schema.responses.spend.kind_cost.kind_cost`).\n\n2. `run_cost_item.run_cost_item.RunCostItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `COST_EUR_MIN = Decimal(\"0\")`, `TURNS_MIN = 0`.\n   - Fields: `run_id: str`, `request_id: int`, `kind: str`, `cost_eur: Decimal`, `turns: int` (all required).\n   - Exceptions: `SEInvalidRunCostItemException`, `SERunCostItemInvalidCostEur`, `SERunCostItemInvalidKind`, `SERunCostItemInvalidRequestId`, `SERunCostItemInvalidRunId`, `SERunCostItemInvalidTurns`.\n   - `@classmethod def from_run_cost(cls, run: RunCost) -> RunCostItem`: `run_id=run.run_id`, `request_id=run.request`, `kind=run.work_kind`, `cost_eur=run.cost_eur`, `turns=run.turns` (`RunCost` from `erp_models.records.spend.run_cost.run_cost`).\n\n3. `request_costs_item.request_costs_item.RequestCostsItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `TOTAL_EUR_MIN = Decimal(\"0\")`.\n   - Fields: `request_id: int` (required), `total_eur: Decimal` (required), `kinds: List[KindCostItem] = Field(default_factory=list, ...)`, `runs: List[RunCostItem] = Field(default_factory=list, ...)`.\n   - Exceptions: `SEInvalidRequestCostsItemException`, `SERequestCostsItemInvalidKinds`, `SERequestCostsItemInvalidRequestId`, `SERequestCostsItemInvalidRuns`, `SERequestCostsItemInvalidTotalEur`.\n   - `@classmethod def from_request_costs(cls, costs: RequestCosts) -> RequestCostsItem`: `request_id=costs.request`, `total_eur=costs.total_eur`, `kinds=[KindCostItem.from_kind_cost(line) for line in costs.kinds]`, `runs=[RunCostItem.from_run_cost(run) for run in costs.runs]` (`RequestCosts` from `erp_models.schema.responses.spend.request_costs.request_costs`).\n\n4. `costs_page.costs_page.CostsPage`.\n   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.\n   - Fields: `items: List[RequestCostsItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.\n   - Exceptions: `SEInvalidCostsPageException`, `SECostsPageInvalidItems`, `SECostsPageInvalidPage`, `SECostsPageInvalidSize`, `SECostsPageInvalidTotal`.\n   - `@classmethod def from_costs_page(cls, costs_page: RequestCostsPage) -> CostsPage`: `items=[RequestCostsItem.from_request_costs(item) for item in costs_page.items]`, `page`, `size` and `total` as they are (`RequestCostsPage` from `erp_models.schema.responses.spend.request_costs_page.request_costs_page`).\n\nTests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip` and a test of the classmethod constructor.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the quality summary and vote receipt models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/schema/responses/agent/quality_summary/test_quality_summary.py",
      "backend/models/tests/schema/responses/request/vote_receipt/test_vote_receipt.py"
    ],
    "brief": "Write, before the code, the tests of two new response models, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md):\n- `QualitySummary` will be returned by `report` of `api/v1/agent/quality.py`. Its JSON keeps the keys `from` and `to` through aliases.\n- `RequestVoteReceipt` will be returned by `cast` of `api/v1/request/vote.py`.\n\nEach file has one `Test<Model>` class with the six tests of AGENT.md and a test of its classmethod constructor. Build the constructor's source from a real `QualityReport` or `RequestVote`, never a mock. For `QualitySummary`, also test the following:\n- `model_dump()` and `model_dump(mode=\"json\")` give the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- The model validates from both the alias keys and the field names.\n- The JSON dump validates back to an equal model.\n\nFollow the precedent of `backend/models/tests/schema/responses/agent/quality_report/test_quality_report.py`. No docstrings, banners or import comments in tests; no `__init__.py`.\n\nInterface (the tests and the code meet on it): Rules shared by both models: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.\n- `bool` fields accept only `bool`.\n- Texts must be `str`. They are stripped and refused when empty.\n- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.\n- Enums accept the member or its value.\n- A list must be a `list`, and its nested models accept the model or a `dict` of its fields.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\n1. `erp_models.schema.responses.agent.quality_summary.quality_summary.QualitySummary`.\n   - `model_config = ConfigDict(extra=\"forbid\", frozen=True, validate_by_name=True, validate_by_alias=True, serialize_by_alias=True)`.\n   - Fields: `period_from: datetime = Field(alias=\"from\", ...)` (required), `period_to: datetime = Field(alias=\"to\", ...)` (required), `figures: List[KpiFigure] = Field(default_factory=list, ...)` (`KpiFigure` from `erp_models.schema.responses.agent.kpi_figure.kpi_figure`), `kinds: List[KindQuality] = Field(default_factory=list, ...)` (`KindQuality` from `erp_models.schema.responses.agent.kind_quality.kind_quality`), `enough: bool = False`, `message: Optional[str] = None`.\n   - Exceptions (file `quality_summary_exceptions.py`, package `erp_models.schema.responses.agent.quality_summary.exceptions`): `SEInvalidQualitySummaryException`, `SEQualitySummaryInvalidEnough`, `SEQualitySummaryInvalidFigures`, `SEQualitySummaryInvalidKinds`, `SEQualitySummaryInvalidMessage`, `SEQualitySummaryInvalidPeriodFrom`, `SEQualitySummaryInvalidPeriodTo`.\n   - `@classmethod def from_report(cls, report: QualityReport) -> QualitySummary`: `period_from=report.period_from`, `period_to=report.period_to`, `figures=report.overall`, `kinds=report.per_kind`, `enough=report.enough`, `message=report.message` (`QualityReport` from `erp_models.schema.responses.agent.quality_report.quality_report`).\n   - `model_dump()` keys: `from`, `to`, `figures`, `kinds`, `enough`, `message`.\n\n2. `erp_models.schema.responses.request.vote_receipt.vote_receipt.RequestVoteReceipt`.\n   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`.\n   - Fields: `request_id: int` (required), `state: VoteState` (required, from `erp_models.records.request.vote.enums`), `voted_at: datetime` (required).\n   - Exceptions (file `request_vote_receipt_exceptions.py`, package `erp_models.schema.responses.request.vote_receipt.exceptions`): `SEInvalidRequestVoteReceiptException`, `SERequestVoteReceiptInvalidRequestId`, `SERequestVoteReceiptInvalidState`, `SERequestVoteReceiptInvalidVotedAt`.\n   - `@classmethod def from_vote(cls, vote: RequestVote) -> RequestVoteReceipt`: `request_id=vote.request`, `state=vote.state`, `voted_at=vote.voted_at` (`RequestVote` from `erp_models.records.request.vote.vote`).\n\nTests: `backend/models/tests/schema/responses/agent/quality_summary/test_quality_summary.py` (`TestQualitySummary`) and `backend/models/tests/schema/responses/request/vote_receipt/test_vote_receipt.py` (`TestRequestVoteReceipt`). Each has the six tests `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/models/tests/schema/responses/agent/quality_summary backend/models/tests/schema/responses/request/vote_receipt` collects every test, and the only errors are imports of the pinned modules not written yet, which the hand-off reports.",
    "interface": "Rules shared by both models: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.\n- `bool` fields accept only `bool`.\n- Texts must be `str`. They are stripped and refused when empty.\n- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.\n- Enums accept the member or its value.\n- A list must be a `list`, and its nested models accept the model or a `dict` of its fields.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\n1. `erp_models.schema.responses.agent.quality_summary.quality_summary.QualitySummary`.\n   - `model_config = ConfigDict(extra=\"forbid\", frozen=True, validate_by_name=True, validate_by_alias=True, serialize_by_alias=True)`.\n   - Fields: `period_from: datetime = Field(alias=\"from\", ...)` (required), `period_to: datetime = Field(alias=\"to\", ...)` (required), `figures: List[KpiFigure] = Field(default_factory=list, ...)` (`KpiFigure` from `erp_models.schema.responses.agent.kpi_figure.kpi_figure`), `kinds: List[KindQuality] = Field(default_factory=list, ...)` (`KindQuality` from `erp_models.schema.responses.agent.kind_quality.kind_quality`), `enough: bool = False`, `message: Optional[str] = None`.\n   - Exceptions (file `quality_summary_exceptions.py`, package `erp_models.schema.responses.agent.quality_summary.exceptions`): `SEInvalidQualitySummaryException`, `SEQualitySummaryInvalidEnough`, `SEQualitySummaryInvalidFigures`, `SEQualitySummaryInvalidKinds`, `SEQualitySummaryInvalidMessage`, `SEQualitySummaryInvalidPeriodFrom`, `SEQualitySummaryInvalidPeriodTo`.\n   - `@classmethod def from_report(cls, report: QualityReport) -> QualitySummary`: `period_from=report.period_from`, `period_to=report.period_to`, `figures=report.overall`, `kinds=report.per_kind`, `enough=report.enough`, `message=report.message` (`QualityReport` from `erp_models.schema.responses.agent.quality_report.quality_report`).\n   - `model_dump()` keys: `from`, `to`, `figures`, `kinds`, `enough`, `message`.\n\n2. `erp_models.schema.responses.request.vote_receipt.vote_receipt.RequestVoteReceipt`.\n   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`.\n   - Fields: `request_id: int` (required), `state: VoteState` (required, from `erp_models.records.request.vote.enums`), `voted_at: datetime` (required).\n   - Exceptions (file `request_vote_receipt_exceptions.py`, package `erp_models.schema.responses.request.vote_receipt.exceptions`): `SEInvalidRequestVoteReceiptException`, `SERequestVoteReceiptInvalidRequestId`, `SERequestVoteReceiptInvalidState`, `SERequestVoteReceiptInvalidVotedAt`.\n   - `@classmethod def from_vote(cls, vote: RequestVote) -> RequestVoteReceipt`: `request_id=vote.request`, `state=vote.state`, `voted_at=vote.voted_at` (`RequestVote` from `erp_models.records.request.vote.vote`).\n\nTests: `backend/models/tests/schema/responses/agent/quality_summary/test_quality_summary.py` (`TestQualitySummary`) and `backend/models/tests/schema/responses/request/vote_receipt/test_vote_receipt.py` (`TestRequestVoteReceipt`). Each has the six tests `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Conventions test: every endpoint returns a model",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/responses/test_response_scanner.py",
      "tests/conventions/responses/test_responses.py"
    ],
    "brief": "Write, before the scanner, the conventions test that D587 asks for (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md, Consequences). It fails, each on a fixture of its breach, on three things:\n- an endpoint whose return annotation is not a `BaseModel` of `erp_models` or a `List` of one;\n- an endpoint whose body builds a `JSONResponse(...)` or another `*Response(...)`;\n- a `None` return without `status_code=204`.\n\nIt passes on the repository. Mirror the shape of `tests/conventions/tags/test_tag_scanner.py` and `tests/conventions/tags/test_tags.py`. In `test_response_scanner.py` (class `TestResponseScanner`), write a tree under `tmp_path`:\n- a `pyproject.toml`;\n- `backend/demo/Dockerfile`;\n- routers in `backend/demo/src/erp_demo/api/v1/` whose endpoints import real models, e.g. `from erp_models.paging.list_page.list_page import ListPage`.\n\nAssert the endpoint names each rule reports for these cases:\n- clean: `-> ListPage`, `-> List[ListPage]`, `-> None` with `status_code=204`, and `-> None` with `status_code=status.HTTP_204_NO_CONTENT`;\n- breaches: `-> Dict[str, JsonValue]`, `-> JsonValue`, `-> JSONResponse`, `-> Response`, a class defined in the router file, a body building `JSONResponse(content={})` under a model annotation, and `-> None` without a status code or with `status_code=200`;\n- exempt: an endpoint returning a dictionary under `api/a2a_agent/`, and an exception handler under `api/exception_handlers/` that builds a `JSONResponse` without a route decorator.\n\nIn `test_responses.py` (class `TestResponses`), parametrize over the three rule names and assert `getattr(ResponseScanner(ROOT), rule)() == []`, with `ROOT` from `tests.conventions.helpers`. This test is expected to fail until the routers are converted. Do not touch `tests/conventions/helpers.py`.\n\nInterface (the tests and the code meet on it): Module `tests/conventions/responses/response_scanner.py` (import `from tests.conventions.responses.response_scanner import ResponseScanner`), class `ResponseScanner` (no base class).\n\nClassVars:\n- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})`\n- `API_FOLDER: ClassVar[str] = \"api\"`\n- `EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"a2a_agent\", \"assistant_mcp_server\", \"copy_mcp_server\", \"mcp_server\", \"exception_handlers\"})`\n- `LIST_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"List\", \"list\"})`\n- `MODELS_PACKAGE: ClassVar[str] = \"erp_models\"`\n- `NO_CONTENT: ClassVar[int] = 204`\n- `NO_CONTENT_NAME: ClassVar[str] = \"HTTP_204_NO_CONTENT\"`\n\nConstructor and methods:\n- `def __init__(self, root: Path) -> None` stores `self.root`.\n- `def endpoints_not_returning_a_model(self) -> List[str]`\n- `def endpoints_building_a_response(self) -> List[str]`\n- `def none_returns_without_no_content(self) -> List[str]`\n\nEach public method returns its offenders sorted, each as `\"<path relative to root, posix>:<line of the def> <function name>\"`. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nScope: for each service of `tests.conventions.helpers.service_folders(root)` (a folder of `backend/` holding a `Dockerfile`), and each package folder of its `src/` that has an `api/` folder, every `*.py` below `api/` recursively. A file below a folder named in `EXEMPT_FOLDERS` is left out. An endpoint is a module-level `def` or `async def` with a decorator that is a call `@<name>.<method>(...)`, where `<method>` is in `ROUTE_METHODS`.\n\nRules:\n1. `endpoints_not_returning_a_model`: the endpoint's return annotation is accepted when it is one of these:\n   - a `Name` imported in the file by `from <module> import <Name>`, where `<module>` starts with `erp_models` and `getattr(importlib.import_module(<module>), <Name>)` is a class subclassing `pydantic.BaseModel`;\n   - a subscript `List[X]` or `list[X]` of such a name;\n   - the constant `None`, which rule 3 judges.\n   Anything else is reported: a missing annotation, a dictionary, `JsonValue`, `JSONResponse`, `Response`, a local class, or a module that cannot be imported.\n2. `endpoints_building_a_response`: the endpoint's body holds a call whose callee name (`Name.id` or `Attribute.attr`) is `Response` or ends with `Response`.\n3. `none_returns_without_no_content`: the return annotation is `None` and the route decorator has no `status_code` keyword equal to the constant `NO_CONTENT` or to an attribute named `NO_CONTENT_NAME`.\n\nTests: `tests/conventions/responses/test_response_scanner.py` (class `TestResponseScanner`, fixtures under `tmp_path`) and `tests/conventions/responses/test_responses.py` (class `TestResponses`, one parametrized test asserting each of the three rules returns `[]` on `ROOT`).",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/responses` collects every test, and the only error is the import of `tests.conventions.responses.response_scanner` not written yet, which the hand-off reports.",
    "interface": "Module `tests/conventions/responses/response_scanner.py` (import `from tests.conventions.responses.response_scanner import ResponseScanner`), class `ResponseScanner` (no base class).\n\nClassVars:\n- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})`\n- `API_FOLDER: ClassVar[str] = \"api\"`\n- `EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"a2a_agent\", \"assistant_mcp_server\", \"copy_mcp_server\", \"mcp_server\", \"exception_handlers\"})`\n- `LIST_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"List\", \"list\"})`\n- `MODELS_PACKAGE: ClassVar[str] = \"erp_models\"`\n- `NO_CONTENT: ClassVar[int] = 204`\n- `NO_CONTENT_NAME: ClassVar[str] = \"HTTP_204_NO_CONTENT\"`\n\nConstructor and methods:\n- `def __init__(self, root: Path) -> None` stores `self.root`.\n- `def endpoints_not_returning_a_model(self) -> List[str]`\n- `def endpoints_building_a_response(self) -> List[str]`\n- `def none_returns_without_no_content(self) -> List[str]`\n\nEach public method returns its offenders sorted, each as `\"<path relative to root, posix>:<line of the def> <function name>\"`. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nScope: for each service of `tests.conventions.helpers.service_folders(root)` (a folder of `backend/` holding a `Dockerfile`), and each package folder of its `src/` that has an `api/` folder, every `*.py` below `api/` recursively. A file below a folder named in `EXEMPT_FOLDERS` is left out. An endpoint is a module-level `def` or `async def` with a decorator that is a call `@<name>.<method>(...)`, where `<method>` is in `ROUTE_METHODS`.\n\nRules:\n1. `endpoints_not_returning_a_model`: the endpoint's return annotation is accepted when it is one of these:\n   - a `Name` imported in the file by `from <module> import <Name>`, where `<module>` starts with `erp_models` and `getattr(importlib.import_module(<module>), <Name>)` is a class subclassing `pydantic.BaseModel`;\n   - a subscript `List[X]` or `list[X]` of such a name;\n   - the constant `None`, which rule 3 judges.\n   Anything else is reported: a missing annotation, a dictionary, `JsonValue`, `JSONResponse`, `Response`, a local class, or a module that cannot be imported.\n2. `endpoints_building_a_response`: the endpoint's body holds a call whose callee name (`Name.id` or `Attribute.attr`) is `Response` or ends with `Response`.\n3. `none_returns_without_no_content`: the return annotation is `None` and the route decorator has no `status_code` keyword equal to the constant `NO_CONTENT` or to an attribute named `NO_CONTENT_NAME`.\n\nTests: `tests/conventions/responses/test_response_scanner.py` (class `TestResponseScanner`, fixtures under `tmp_path`) and `tests/conventions/responses/test_responses.py` (class `TestResponses`, one parametrized test asserting each of the three rules returns `[]` on `ROOT`).",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "OpenAPI tests: each endpoint answers its model",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/test_openapi.py"
    ],
    "brief": "Extend `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`) with tests that fail today and pass once every endpoint of `backend/devops` returns its Pydantic model, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md, with D585 docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md and D586 docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md for the paths). Read the document with `AppFactory(DevOpsConfig()).build().openapi()` and add these tests:\n- `test_each_endpoint_answers_its_model`: parametrized over the table of the interface (method, path, status, model, list or not).\n- `test_each_new_model_has_the_former_keys`: parametrized over the model and the set of its `properties`, read from `components.schemas`. A component name may carry a `-Output` suffix: match the name with the suffix removed.\n- `test_no_success_response_is_untyped`: every 2xx response of every operation but a 204 has a `$ref` schema or an array of `$ref`.\n- `test_withdraw_answers_204_without_content`.\n\nKeep the two existing tests as they are. The snapshot test will fail until the snapshot is regenerated by another task. Check that every path of the table exists in today's document before you hand off. Do not change any other test file: the existing endpoint tests already pin the JSON bodies, which must not change. No docstrings, banners or import comments in tests.\n\nInterface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/api/test_openapi.py` collects every test with no error. `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2` runs, and the new tests fail only on the untyped responses of the endpoints that T1.49 converts.",
    "interface": "Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Spend budget response models",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/models/src/erp_models/schema/responses/spend/budget_version/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_version/budget_version.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_version/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_version/exceptions/budget_version_exceptions.py",
      "backend/models/src/erp_models/schema/responses/spend/request_budget_status/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/request_budget_status/request_budget_status.py",
      "backend/models/src/erp_models/schema/responses/spend/request_budget_status/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/request_budget_status/exceptions/request_budget_status_exceptions.py",
      "backend/models/src/erp_models/schema/responses/spend/request_run_admission/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/request_run_admission/request_run_admission.py",
      "backend/models/src/erp_models/schema/responses/spend/request_run_admission/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/request_run_admission/exceptions/request_run_admission_exceptions.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_notice_item/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_notice_item/budget_notice_item.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_notice_item/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_notice_item/exceptions/budget_notice_item_exceptions.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_notice_page/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_notice_page/budget_notice_page.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_notice_page/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/budget_notice_page/exceptions/budget_notice_page_exceptions.py"
    ],
    "brief": "Create the five response models of the budget endpoints in `backend/models/src/erp_models/schema/responses/spend/`, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). An answer's keys become the model's fields under the same names. The models go in the `schema/responses/<domain>/` kind of docs/technical/architecture/repository-layout.md, and follow AGENT.md: Pydantic models, one class per file, exceptions, docstrings, typing with no `Any`, `object` or `|` (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Copy the shape of `schema/responses/spend/budget_status/budget_status.py`: the ClassVars, the `Validators` banner and the validator messages (`Invalid <field>: {value!r}.` then `Must be ...`, with `# noqa: E501`). Each package `__init__.py` is empty but for `from __future__ import annotations`, as the neighbours'. Models never log. Do not edit `backend/models/importers.yaml`: integration regenerates it. Make the tests of K01 pass without changing them; if a test is wrong, report it in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN`/`<FIELD>_MAX` ClassVars.\n- Texts must be `str`. They are stripped and refused when empty.\n- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.\n- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.\n- Enums accept the member or its value.\n- A nested model accepts the model or a `dict` of its fields.\n- A list must be a `list`.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`, and callers import them from the `exceptions` package. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\nModels (package `erp_models.schema.responses.spend`):\n\n1. `budget_version.budget_version.BudgetVersion`.\n   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`, `AMOUNT_EUR_MIN: ClassVar[Decimal] = Decimal(\"0.01\")`.\n   - Fields: `request_id: int` (required, >= REQUEST_ID_MIN), `amount_eur: Decimal` (required, >= AMOUNT_EUR_MIN), `set_by: str` (required), `set_at: datetime` (required).\n   - Exceptions (`budget_version.exceptions`): `SEInvalidBudgetVersionException`, `SEBudgetVersionInvalidAmountEur`, `SEBudgetVersionInvalidRequestId`, `SEBudgetVersionInvalidSetAt`, `SEBudgetVersionInvalidSetBy`.\n   - `@classmethod def from_budget(cls, budget: RequestBudget) -> BudgetVersion`: `request_id=budget.request`, the other fields as they are (`RequestBudget` from `erp_models.records.spend.request_budget.request_budget`).\n\n2. `request_budget_status.request_budget_status.RequestBudgetStatus`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `AMOUNT_EUR_MIN = Decimal(\"0.01\")`, `SPENT_EUR_MIN = Decimal(\"0\")`, `SHARE_PCT_MIN = Decimal(\"0\")`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`.\n   - Fields: `request_id: int` (required), `amount_eur: Optional[Decimal] = None` (>= AMOUNT_EUR_MIN when given), `spent_eur: Decimal` (required, >= SPENT_EUR_MIN), `share_pct: Decimal = Decimal(\"0\")` (>= SHARE_PCT_MIN), `state: BudgetState = BudgetState.WITHIN` (`BudgetState` from `erp_models.schema.responses.spend.budget_status.enums`), `thresholds_reached: List[int] = Field(default_factory=list, ...)` (each a whole number from THRESHOLD_PCT_MIN to THRESHOLD_PCT_MAX, `bool` refused).\n   - Exceptions: `SEInvalidRequestBudgetStatusException`, `SERequestBudgetStatusInvalidAmountEur`, `SERequestBudgetStatusInvalidRequestId`, `SERequestBudgetStatusInvalidSharePct`, `SERequestBudgetStatusInvalidSpentEur`, `SERequestBudgetStatusInvalidState`, `SERequestBudgetStatusInvalidThresholdsReached`.\n   - `@classmethod def from_status(cls, status: BudgetStatus) -> RequestBudgetStatus`: `request_id=status.request`, the other fields as they are (`BudgetStatus` from `erp_models.schema.responses.spend.budget_status.budget_status`).\n\n3. `request_run_admission.request_run_admission.RequestRunAdmission`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `TURN_LIMIT_MIN = 1`.\n   - Fields: `request_id: int` (required), `kind: str` (required), `decision: AdmissionDecision` (required, from `erp_models.schema.responses.spend.run_admission.enums`), `turn_limit: Optional[int] = None` (>= TURN_LIMIT_MIN when given), `status: RequestBudgetStatus` (required).\n   - Exceptions: `SEInvalidRequestRunAdmissionException`, `SERequestRunAdmissionInvalidDecision`, `SERequestRunAdmissionInvalidKind`, `SERequestRunAdmissionInvalidRequestId`, `SERequestRunAdmissionInvalidStatus`, `SERequestRunAdmissionInvalidTurnLimit`.\n   - `@classmethod def from_admission(cls, admission: RunAdmission) -> RequestRunAdmission`: `request_id=admission.request`, `kind=admission.work_kind`, `decision` and `turn_limit` as they are, `status=RequestBudgetStatus.from_status(admission.status)` (`RunAdmission` from `erp_models.schema.responses.spend.run_admission.run_admission`).\n\n4. `budget_notice_item.budget_notice_item.BudgetNoticeItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`, `SPENT_EUR_MIN = Decimal(\"0\")`, `AMOUNT_EUR_MIN = Decimal(\"0.01\")`, `RECIPIENTS_DEFAULT: ClassVar[str] = \"maintainers\"`.\n   - Fields: `request_id: int` (required), `kind: BudgetNoticeKind` (required, from `erp_models.records.spend.budget_notice.enums`), `threshold_pct: int` (required, MIN to MAX), `spent_eur: Decimal` (required), `amount_eur: Decimal` (required), `raised_at: datetime` (required), `recipients: str = RECIPIENTS_DEFAULT`.\n   - Exceptions: `SEInvalidBudgetNoticeItemException`, `SEBudgetNoticeItemInvalidAmountEur`, `SEBudgetNoticeItemInvalidKind`, `SEBudgetNoticeItemInvalidRaisedAt`, `SEBudgetNoticeItemInvalidRecipients`, `SEBudgetNoticeItemInvalidRequestId`, `SEBudgetNoticeItemInvalidSpentEur`, `SEBudgetNoticeItemInvalidThresholdPct`.\n   - `@classmethod def from_notice(cls, notice: BudgetNotice) -> BudgetNoticeItem`: `request_id=notice.request`, `kind=notice.notice_kind`, the other fields as they are (`BudgetNotice` from `erp_models.records.spend.budget_notice.budget_notice`).\n\n5. `budget_notice_page.budget_notice_page.BudgetNoticePage`.\n   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.\n   - Fields: `items: List[BudgetNoticeItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.\n   - Exceptions: `SEInvalidBudgetNoticePageException`, `SEBudgetNoticePageInvalidItems`, `SEBudgetNoticePageInvalidPage`, `SEBudgetNoticePageInvalidSize`, `SEBudgetNoticePageInvalidTotal`.\n   - No classmethod.\n\nTests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor when there is one.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/schema/responses/spend/budget_version backend/models/tests/schema/responses/spend/request_budget_status backend/models/tests/schema/responses/spend/request_run_admission backend/models/tests/schema/responses/spend/budget_notice_item backend/models/tests/schema/responses/spend/budget_notice_page -n 2` passes, and `uv run ruff check backend/models` and `uv run mypy backend/models/src` report nothing.",
    "interface": "Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN`/`<FIELD>_MAX` ClassVars.\n- Texts must be `str`. They are stripped and refused when empty.\n- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.\n- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.\n- Enums accept the member or its value.\n- A nested model accepts the model or a `dict` of its fields.\n- A list must be a `list`.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`, and callers import them from the `exceptions` package. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\nModels (package `erp_models.schema.responses.spend`):\n\n1. `budget_version.budget_version.BudgetVersion`.\n   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`, `AMOUNT_EUR_MIN: ClassVar[Decimal] = Decimal(\"0.01\")`.\n   - Fields: `request_id: int` (required, >= REQUEST_ID_MIN), `amount_eur: Decimal` (required, >= AMOUNT_EUR_MIN), `set_by: str` (required), `set_at: datetime` (required).\n   - Exceptions (`budget_version.exceptions`): `SEInvalidBudgetVersionException`, `SEBudgetVersionInvalidAmountEur`, `SEBudgetVersionInvalidRequestId`, `SEBudgetVersionInvalidSetAt`, `SEBudgetVersionInvalidSetBy`.\n   - `@classmethod def from_budget(cls, budget: RequestBudget) -> BudgetVersion`: `request_id=budget.request`, the other fields as they are (`RequestBudget` from `erp_models.records.spend.request_budget.request_budget`).\n\n2. `request_budget_status.request_budget_status.RequestBudgetStatus`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `AMOUNT_EUR_MIN = Decimal(\"0.01\")`, `SPENT_EUR_MIN = Decimal(\"0\")`, `SHARE_PCT_MIN = Decimal(\"0\")`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`.\n   - Fields: `request_id: int` (required), `amount_eur: Optional[Decimal] = None` (>= AMOUNT_EUR_MIN when given), `spent_eur: Decimal` (required, >= SPENT_EUR_MIN), `share_pct: Decimal = Decimal(\"0\")` (>= SHARE_PCT_MIN), `state: BudgetState = BudgetState.WITHIN` (`BudgetState` from `erp_models.schema.responses.spend.budget_status.enums`), `thresholds_reached: List[int] = Field(default_factory=list, ...)` (each a whole number from THRESHOLD_PCT_MIN to THRESHOLD_PCT_MAX, `bool` refused).\n   - Exceptions: `SEInvalidRequestBudgetStatusException`, `SERequestBudgetStatusInvalidAmountEur`, `SERequestBudgetStatusInvalidRequestId`, `SERequestBudgetStatusInvalidSharePct`, `SERequestBudgetStatusInvalidSpentEur`, `SERequestBudgetStatusInvalidState`, `SERequestBudgetStatusInvalidThresholdsReached`.\n   - `@classmethod def from_status(cls, status: BudgetStatus) -> RequestBudgetStatus`: `request_id=status.request`, the other fields as they are (`BudgetStatus` from `erp_models.schema.responses.spend.budget_status.budget_status`).\n\n3. `request_run_admission.request_run_admission.RequestRunAdmission`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `TURN_LIMIT_MIN = 1`.\n   - Fields: `request_id: int` (required), `kind: str` (required), `decision: AdmissionDecision` (required, from `erp_models.schema.responses.spend.run_admission.enums`), `turn_limit: Optional[int] = None` (>= TURN_LIMIT_MIN when given), `status: RequestBudgetStatus` (required).\n   - Exceptions: `SEInvalidRequestRunAdmissionException`, `SERequestRunAdmissionInvalidDecision`, `SERequestRunAdmissionInvalidKind`, `SERequestRunAdmissionInvalidRequestId`, `SERequestRunAdmissionInvalidStatus`, `SERequestRunAdmissionInvalidTurnLimit`.\n   - `@classmethod def from_admission(cls, admission: RunAdmission) -> RequestRunAdmission`: `request_id=admission.request`, `kind=admission.work_kind`, `decision` and `turn_limit` as they are, `status=RequestBudgetStatus.from_status(admission.status)` (`RunAdmission` from `erp_models.schema.responses.spend.run_admission.run_admission`).\n\n4. `budget_notice_item.budget_notice_item.BudgetNoticeItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `THRESHOLD_PCT_MIN = 1`, `THRESHOLD_PCT_MAX = 100`, `SPENT_EUR_MIN = Decimal(\"0\")`, `AMOUNT_EUR_MIN = Decimal(\"0.01\")`, `RECIPIENTS_DEFAULT: ClassVar[str] = \"maintainers\"`.\n   - Fields: `request_id: int` (required), `kind: BudgetNoticeKind` (required, from `erp_models.records.spend.budget_notice.enums`), `threshold_pct: int` (required, MIN to MAX), `spent_eur: Decimal` (required), `amount_eur: Decimal` (required), `raised_at: datetime` (required), `recipients: str = RECIPIENTS_DEFAULT`.\n   - Exceptions: `SEInvalidBudgetNoticeItemException`, `SEBudgetNoticeItemInvalidAmountEur`, `SEBudgetNoticeItemInvalidKind`, `SEBudgetNoticeItemInvalidRaisedAt`, `SEBudgetNoticeItemInvalidRecipients`, `SEBudgetNoticeItemInvalidRequestId`, `SEBudgetNoticeItemInvalidSpentEur`, `SEBudgetNoticeItemInvalidThresholdPct`.\n   - `@classmethod def from_notice(cls, notice: BudgetNotice) -> BudgetNoticeItem`: `request_id=notice.request`, `kind=notice.notice_kind`, the other fields as they are (`BudgetNotice` from `erp_models.records.spend.budget_notice.budget_notice`).\n\n5. `budget_notice_page.budget_notice_page.BudgetNoticePage`.\n   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.\n   - Fields: `items: List[BudgetNoticeItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.\n   - Exceptions: `SEInvalidBudgetNoticePageException`, `SEBudgetNoticePageInvalidItems`, `SEBudgetNoticePageInvalidPage`, `SEBudgetNoticePageInvalidSize`, `SEBudgetNoticePageInvalidTotal`.\n   - No classmethod.\n\nTests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor when there is one.",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "Spend cost response models",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/models/src/erp_models/schema/responses/spend/kind_cost_item/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/kind_cost_item/kind_cost_item.py",
      "backend/models/src/erp_models/schema/responses/spend/kind_cost_item/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/kind_cost_item/exceptions/kind_cost_item_exceptions.py",
      "backend/models/src/erp_models/schema/responses/spend/run_cost_item/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/run_cost_item/run_cost_item.py",
      "backend/models/src/erp_models/schema/responses/spend/run_cost_item/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/run_cost_item/exceptions/run_cost_item_exceptions.py",
      "backend/models/src/erp_models/schema/responses/spend/request_costs_item/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/request_costs_item/request_costs_item.py",
      "backend/models/src/erp_models/schema/responses/spend/request_costs_item/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/request_costs_item/exceptions/request_costs_item_exceptions.py",
      "backend/models/src/erp_models/schema/responses/spend/costs_page/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/costs_page/costs_page.py",
      "backend/models/src/erp_models/schema/responses/spend/costs_page/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/spend/costs_page/exceptions/costs_page_exceptions.py"
    ],
    "brief": "Create the four response models of the cost endpoints in `backend/models/src/erp_models/schema/responses/spend/`, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). The answer keeps today's keys, so the fields carry the same names. The models go in the `schema/responses/<domain>/` kind of docs/technical/architecture/repository-layout.md and follow AGENT.md, with no `Any`, `object` or `|` (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Copy the shape of `schema/responses/spend/kind_cost/kind_cost.py` and its exceptions. Each package `__init__.py` holds only `from __future__ import annotations`. Models never log. Do not edit `backend/models/importers.yaml`. Make the tests of K02 pass without changing them; report a wrong test in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.\n- Texts must be `str`. They are stripped and refused when empty.\n- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.\n- A nested model accepts the model or a `dict` of its fields.\n- A list must be a `list`.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\nModels (package `erp_models.schema.responses.spend`):\n\n1. `kind_cost_item.kind_cost_item.KindCostItem`.\n   - ClassVars: `COST_EUR_MIN: ClassVar[Decimal] = Decimal(\"0\")`, `RUN_COUNT_MIN: ClassVar[int] = 0`.\n   - Fields: `kind: str` (required), `cost_eur: Decimal` (required), `run_count: int` (required).\n   - Exceptions (`kind_cost_item.exceptions`): `SEInvalidKindCostItemException`, `SEKindCostItemInvalidCostEur`, `SEKindCostItemInvalidKind`, `SEKindCostItemInvalidRunCount`.\n   - `@classmethod def from_kind_cost(cls, line: KindCost) -> KindCostItem`: `kind=line.work_kind`, `cost_eur=line.cost_eur`, `run_count=line.runs` (`KindCost` from `erp_models.schema.responses.spend.kind_cost.kind_cost`).\n\n2. `run_cost_item.run_cost_item.RunCostItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `COST_EUR_MIN = Decimal(\"0\")`, `TURNS_MIN = 0`.\n   - Fields: `run_id: str`, `request_id: int`, `kind: str`, `cost_eur: Decimal`, `turns: int` (all required).\n   - Exceptions: `SEInvalidRunCostItemException`, `SERunCostItemInvalidCostEur`, `SERunCostItemInvalidKind`, `SERunCostItemInvalidRequestId`, `SERunCostItemInvalidRunId`, `SERunCostItemInvalidTurns`.\n   - `@classmethod def from_run_cost(cls, run: RunCost) -> RunCostItem`: `run_id=run.run_id`, `request_id=run.request`, `kind=run.work_kind`, `cost_eur=run.cost_eur`, `turns=run.turns` (`RunCost` from `erp_models.records.spend.run_cost.run_cost`).\n\n3. `request_costs_item.request_costs_item.RequestCostsItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `TOTAL_EUR_MIN = Decimal(\"0\")`.\n   - Fields: `request_id: int` (required), `total_eur: Decimal` (required), `kinds: List[KindCostItem] = Field(default_factory=list, ...)`, `runs: List[RunCostItem] = Field(default_factory=list, ...)`.\n   - Exceptions: `SEInvalidRequestCostsItemException`, `SERequestCostsItemInvalidKinds`, `SERequestCostsItemInvalidRequestId`, `SERequestCostsItemInvalidRuns`, `SERequestCostsItemInvalidTotalEur`.\n   - `@classmethod def from_request_costs(cls, costs: RequestCosts) -> RequestCostsItem`: `request_id=costs.request`, `total_eur=costs.total_eur`, `kinds=[KindCostItem.from_kind_cost(line) for line in costs.kinds]`, `runs=[RunCostItem.from_run_cost(run) for run in costs.runs]` (`RequestCosts` from `erp_models.schema.responses.spend.request_costs.request_costs`).\n\n4. `costs_page.costs_page.CostsPage`.\n   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.\n   - Fields: `items: List[RequestCostsItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.\n   - Exceptions: `SEInvalidCostsPageException`, `SECostsPageInvalidItems`, `SECostsPageInvalidPage`, `SECostsPageInvalidSize`, `SECostsPageInvalidTotal`.\n   - `@classmethod def from_costs_page(cls, costs_page: RequestCostsPage) -> CostsPage`: `items=[RequestCostsItem.from_request_costs(item) for item in costs_page.items]`, `page`, `size` and `total` as they are (`RequestCostsPage` from `erp_models.schema.responses.spend.request_costs_page.request_costs_page`).\n\nTests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip` and a test of the classmethod constructor.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/schema/responses/spend/kind_cost_item backend/models/tests/schema/responses/spend/run_cost_item backend/models/tests/schema/responses/spend/request_costs_item backend/models/tests/schema/responses/spend/costs_page -n 2` passes, and `uv run ruff check backend/models` and `uv run mypy backend/models/src` report nothing.",
    "interface": "Rules shared by every model below: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.\n- Texts must be `str`. They are stripped and refused when empty.\n- Decimals accept `int`, `float`, `str` or `Decimal` and refuse `bool`. They must be finite and respect their minimum, and are kept as `Decimal(str(value).strip())` with no rounding.\n- A nested model accepts the model or a `dict` of its fields.\n- A list must be a `list`.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields, renaming them as stated. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\nModels (package `erp_models.schema.responses.spend`):\n\n1. `kind_cost_item.kind_cost_item.KindCostItem`.\n   - ClassVars: `COST_EUR_MIN: ClassVar[Decimal] = Decimal(\"0\")`, `RUN_COUNT_MIN: ClassVar[int] = 0`.\n   - Fields: `kind: str` (required), `cost_eur: Decimal` (required), `run_count: int` (required).\n   - Exceptions (`kind_cost_item.exceptions`): `SEInvalidKindCostItemException`, `SEKindCostItemInvalidCostEur`, `SEKindCostItemInvalidKind`, `SEKindCostItemInvalidRunCount`.\n   - `@classmethod def from_kind_cost(cls, line: KindCost) -> KindCostItem`: `kind=line.work_kind`, `cost_eur=line.cost_eur`, `run_count=line.runs` (`KindCost` from `erp_models.schema.responses.spend.kind_cost.kind_cost`).\n\n2. `run_cost_item.run_cost_item.RunCostItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `COST_EUR_MIN = Decimal(\"0\")`, `TURNS_MIN = 0`.\n   - Fields: `run_id: str`, `request_id: int`, `kind: str`, `cost_eur: Decimal`, `turns: int` (all required).\n   - Exceptions: `SEInvalidRunCostItemException`, `SERunCostItemInvalidCostEur`, `SERunCostItemInvalidKind`, `SERunCostItemInvalidRequestId`, `SERunCostItemInvalidRunId`, `SERunCostItemInvalidTurns`.\n   - `@classmethod def from_run_cost(cls, run: RunCost) -> RunCostItem`: `run_id=run.run_id`, `request_id=run.request`, `kind=run.work_kind`, `cost_eur=run.cost_eur`, `turns=run.turns` (`RunCost` from `erp_models.records.spend.run_cost.run_cost`).\n\n3. `request_costs_item.request_costs_item.RequestCostsItem`.\n   - ClassVars: `REQUEST_ID_MIN = 1`, `TOTAL_EUR_MIN = Decimal(\"0\")`.\n   - Fields: `request_id: int` (required), `total_eur: Decimal` (required), `kinds: List[KindCostItem] = Field(default_factory=list, ...)`, `runs: List[RunCostItem] = Field(default_factory=list, ...)`.\n   - Exceptions: `SEInvalidRequestCostsItemException`, `SERequestCostsItemInvalidKinds`, `SERequestCostsItemInvalidRequestId`, `SERequestCostsItemInvalidRuns`, `SERequestCostsItemInvalidTotalEur`.\n   - `@classmethod def from_request_costs(cls, costs: RequestCosts) -> RequestCostsItem`: `request_id=costs.request`, `total_eur=costs.total_eur`, `kinds=[KindCostItem.from_kind_cost(line) for line in costs.kinds]`, `runs=[RunCostItem.from_run_cost(run) for run in costs.runs]` (`RequestCosts` from `erp_models.schema.responses.spend.request_costs.request_costs`).\n\n4. `costs_page.costs_page.CostsPage`.\n   - ClassVars: `PAGE_MIN = 1`, `SIZE_MIN = 1`, `TOTAL_MIN = 0`.\n   - Fields: `items: List[RequestCostsItem] = Field(default_factory=list, ...)`, `page: int = 1`, `size: int = 50`, `total: int = 0`.\n   - Exceptions: `SEInvalidCostsPageException`, `SECostsPageInvalidItems`, `SECostsPageInvalidPage`, `SECostsPageInvalidSize`, `SECostsPageInvalidTotal`.\n   - `@classmethod def from_costs_page(cls, costs_page: RequestCostsPage) -> CostsPage`: `items=[RequestCostsItem.from_request_costs(item) for item in costs_page.items]`, `page`, `size` and `total` as they are (`RequestCostsPage` from `erp_models.schema.responses.spend.request_costs_page.request_costs_page`).\n\nTests: `backend/models/tests/schema/responses/spend/<model folder>/test_<model folder>.py`. Each has one `Test<Model>` class with `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip` and a test of the classmethod constructor.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "Quality summary and vote receipt models",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/models/src/erp_models/schema/responses/agent/quality_summary/__init__.py",
      "backend/models/src/erp_models/schema/responses/agent/quality_summary/quality_summary.py",
      "backend/models/src/erp_models/schema/responses/agent/quality_summary/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/agent/quality_summary/exceptions/quality_summary_exceptions.py",
      "backend/models/src/erp_models/schema/responses/request/vote_receipt/__init__.py",
      "backend/models/src/erp_models/schema/responses/request/vote_receipt/vote_receipt.py",
      "backend/models/src/erp_models/schema/responses/request/vote_receipt/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/request/vote_receipt/exceptions/request_vote_receipt_exceptions.py"
    ],
    "brief": "Create two response models, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md):\n- `QualitySummary`, in `backend/models/src/erp_models/schema/responses/agent/quality_summary/`. Its JSON keeps the keys `from` and `to` through Pydantic aliases (`validate_by_name`, `validate_by_alias` and `serialize_by_alias` in its `ConfigDict`).\n- `RequestVoteReceipt`, in `backend/models/src/erp_models/schema/responses/request/vote_receipt/`.\n\nThey go in the `schema/responses/<domain>/` kind (docs/technical/architecture/repository-layout.md) and follow AGENT.md, with no `Any`, `object` or `|` (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Copy the shape of `schema/responses/agent/quality_report/quality_report.py` and `schema/responses/request/vote_page/vote_page.py`. Each package `__init__.py` holds only `from __future__ import annotations`. Models never log. Do not edit `backend/models/importers.yaml`. Make the tests of K03 pass without changing them; report a wrong test in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Rules shared by both models: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.\n- `bool` fields accept only `bool`.\n- Texts must be `str`. They are stripped and refused when empty.\n- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.\n- Enums accept the member or its value.\n- A list must be a `list`, and its nested models accept the model or a `dict` of its fields.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\n1. `erp_models.schema.responses.agent.quality_summary.quality_summary.QualitySummary`.\n   - `model_config = ConfigDict(extra=\"forbid\", frozen=True, validate_by_name=True, validate_by_alias=True, serialize_by_alias=True)`.\n   - Fields: `period_from: datetime = Field(alias=\"from\", ...)` (required), `period_to: datetime = Field(alias=\"to\", ...)` (required), `figures: List[KpiFigure] = Field(default_factory=list, ...)` (`KpiFigure` from `erp_models.schema.responses.agent.kpi_figure.kpi_figure`), `kinds: List[KindQuality] = Field(default_factory=list, ...)` (`KindQuality` from `erp_models.schema.responses.agent.kind_quality.kind_quality`), `enough: bool = False`, `message: Optional[str] = None`.\n   - Exceptions (file `quality_summary_exceptions.py`, package `erp_models.schema.responses.agent.quality_summary.exceptions`): `SEInvalidQualitySummaryException`, `SEQualitySummaryInvalidEnough`, `SEQualitySummaryInvalidFigures`, `SEQualitySummaryInvalidKinds`, `SEQualitySummaryInvalidMessage`, `SEQualitySummaryInvalidPeriodFrom`, `SEQualitySummaryInvalidPeriodTo`.\n   - `@classmethod def from_report(cls, report: QualityReport) -> QualitySummary`: `period_from=report.period_from`, `period_to=report.period_to`, `figures=report.overall`, `kinds=report.per_kind`, `enough=report.enough`, `message=report.message` (`QualityReport` from `erp_models.schema.responses.agent.quality_report.quality_report`).\n   - `model_dump()` keys: `from`, `to`, `figures`, `kinds`, `enough`, `message`.\n\n2. `erp_models.schema.responses.request.vote_receipt.vote_receipt.RequestVoteReceipt`.\n   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`.\n   - Fields: `request_id: int` (required), `state: VoteState` (required, from `erp_models.records.request.vote.enums`), `voted_at: datetime` (required).\n   - Exceptions (file `request_vote_receipt_exceptions.py`, package `erp_models.schema.responses.request.vote_receipt.exceptions`): `SEInvalidRequestVoteReceiptException`, `SERequestVoteReceiptInvalidRequestId`, `SERequestVoteReceiptInvalidState`, `SERequestVoteReceiptInvalidVotedAt`.\n   - `@classmethod def from_vote(cls, vote: RequestVote) -> RequestVoteReceipt`: `request_id=vote.request`, `state=vote.state`, `voted_at=vote.voted_at` (`RequestVote` from `erp_models.records.request.vote.vote`).\n\nTests: `backend/models/tests/schema/responses/agent/quality_summary/test_quality_summary.py` (`TestQualitySummary`) and `backend/models/tests/schema/responses/request/vote_receipt/test_vote_receipt.py` (`TestRequestVoteReceipt`). Each has the six tests `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/schema/responses/agent/quality_summary backend/models/tests/schema/responses/request/vote_receipt -n 2` passes, and `uv run ruff check backend/models` and `uv run mypy backend/models/src` report nothing.",
    "interface": "Rules shared by both models: a `pydantic.BaseModel` with `model_config = ConfigDict(extra=\"forbid\", frozen=True)`, plus what a model states. Every field has `Field(description=...)` and one `@field_validator(\"<field>\", mode=\"before\")` named `validate_<field>` (no `@classmethod`), which raises that field's exception. The validators follow these rules:\n- `None` becomes the default of a field that has one, and is refused for a required field.\n- Integers refuse `bool` and non-integers, and respect their `<FIELD>_MIN` ClassVar.\n- `bool` fields accept only `bool`.\n- Texts must be `str`. They are stripped and refused when empty.\n- Datetimes accept a `datetime` or ISO 8601 text, naive or aware.\n- Enums accept the member or its value.\n- A list must be a `list`, and its nested models accept the model or a `dict` of its fields.\n\nThe exceptions sit in `<model folder>/exceptions/<model_snake>_exceptions.py`: the base `SEInvalid<Model>Exception(Exception)` first, then one `SE<Model>Invalid<Field>` per field subclassing it, sorted. `exceptions/__init__.py` re-exports them with a sorted `__all__`. A classmethod constructor sits under the \"Publicly Exposed Methods\" banner and only copies fields. Each model validates its own `model_dump(mode=\"json\")` back to an equal model.\n\n1. `erp_models.schema.responses.agent.quality_summary.quality_summary.QualitySummary`.\n   - `model_config = ConfigDict(extra=\"forbid\", frozen=True, validate_by_name=True, validate_by_alias=True, serialize_by_alias=True)`.\n   - Fields: `period_from: datetime = Field(alias=\"from\", ...)` (required), `period_to: datetime = Field(alias=\"to\", ...)` (required), `figures: List[KpiFigure] = Field(default_factory=list, ...)` (`KpiFigure` from `erp_models.schema.responses.agent.kpi_figure.kpi_figure`), `kinds: List[KindQuality] = Field(default_factory=list, ...)` (`KindQuality` from `erp_models.schema.responses.agent.kind_quality.kind_quality`), `enough: bool = False`, `message: Optional[str] = None`.\n   - Exceptions (file `quality_summary_exceptions.py`, package `erp_models.schema.responses.agent.quality_summary.exceptions`): `SEInvalidQualitySummaryException`, `SEQualitySummaryInvalidEnough`, `SEQualitySummaryInvalidFigures`, `SEQualitySummaryInvalidKinds`, `SEQualitySummaryInvalidMessage`, `SEQualitySummaryInvalidPeriodFrom`, `SEQualitySummaryInvalidPeriodTo`.\n   - `@classmethod def from_report(cls, report: QualityReport) -> QualitySummary`: `period_from=report.period_from`, `period_to=report.period_to`, `figures=report.overall`, `kinds=report.per_kind`, `enough=report.enough`, `message=report.message` (`QualityReport` from `erp_models.schema.responses.agent.quality_report.quality_report`).\n   - `model_dump()` keys: `from`, `to`, `figures`, `kinds`, `enough`, `message`.\n\n2. `erp_models.schema.responses.request.vote_receipt.vote_receipt.RequestVoteReceipt`.\n   - ClassVars: `REQUEST_ID_MIN: ClassVar[int] = 1`.\n   - Fields: `request_id: int` (required), `state: VoteState` (required, from `erp_models.records.request.vote.enums`), `voted_at: datetime` (required).\n   - Exceptions (file `request_vote_receipt_exceptions.py`, package `erp_models.schema.responses.request.vote_receipt.exceptions`): `SEInvalidRequestVoteReceiptException`, `SERequestVoteReceiptInvalidRequestId`, `SERequestVoteReceiptInvalidState`, `SERequestVoteReceiptInvalidVotedAt`.\n   - `@classmethod def from_vote(cls, vote: RequestVote) -> RequestVoteReceipt`: `request_id=vote.request`, `state=vote.state`, `voted_at=vote.voted_at` (`RequestVote` from `erp_models.records.request.vote.vote`).\n\nTests: `backend/models/tests/schema/responses/agent/quality_summary/test_quality_summary.py` (`TestQualitySummary`) and `backend/models/tests/schema/responses/request/vote_receipt/test_vote_receipt.py` (`TestRequestVoteReceipt`). Each has the six tests `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys`, `test_round_trip`, and a test of the classmethod constructor.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "ResponseScanner of the conventions test",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "tests/conventions/responses/response_scanner.py"
    ],
    "brief": "Write `tests/conventions/responses/response_scanner.py`, the AST scanner behind the D587 conventions test (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md, Consequences; the rules a test enforces in docs/technical/architecture/conventions.md). It reports three things:\n- an endpoint whose return annotation is not a `BaseModel` of `erp_models` or a `List` of one;\n- an endpoint that builds a `*Response(...)`;\n- a `None` return without `status_code=204`.\n\nThe A2A and MCP endpoints and the exception handlers are left out, as D587 assumes. Model it on `tests/conventions/tags/tag_scanner.py`: one class, the two banners, a short docstring on every method, `service_folders` from `tests.conventions.helpers`, sorted offender lists, files that cannot be parsed skipped. To resolve a name, use `importlib.import_module` on the module of its `from ... import` and check `issubclass(..., pydantic.BaseModel)`. Catch `ImportError` and `AttributeError` and report those endpoints as offenders. Follow AGENT.md typing: no `Any`, `object` or `|` (D577). Do not touch `tests/conventions/helpers.py`. Make `tests/conventions/responses/test_response_scanner.py` (from K04) pass without changing it. `test_responses.py` passes only once every router is converted, by K10 to K17.\n\nInterface (the tests and the code meet on it): Module `tests/conventions/responses/response_scanner.py` (import `from tests.conventions.responses.response_scanner import ResponseScanner`), class `ResponseScanner` (no base class).\n\nClassVars:\n- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})`\n- `API_FOLDER: ClassVar[str] = \"api\"`\n- `EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"a2a_agent\", \"assistant_mcp_server\", \"copy_mcp_server\", \"mcp_server\", \"exception_handlers\"})`\n- `LIST_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"List\", \"list\"})`\n- `MODELS_PACKAGE: ClassVar[str] = \"erp_models\"`\n- `NO_CONTENT: ClassVar[int] = 204`\n- `NO_CONTENT_NAME: ClassVar[str] = \"HTTP_204_NO_CONTENT\"`\n\nConstructor and methods:\n- `def __init__(self, root: Path) -> None` stores `self.root`.\n- `def endpoints_not_returning_a_model(self) -> List[str]`\n- `def endpoints_building_a_response(self) -> List[str]`\n- `def none_returns_without_no_content(self) -> List[str]`\n\nEach public method returns its offenders sorted, each as `\"<path relative to root, posix>:<line of the def> <function name>\"`. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nScope: for each service of `tests.conventions.helpers.service_folders(root)` (a folder of `backend/` holding a `Dockerfile`), and each package folder of its `src/` that has an `api/` folder, every `*.py` below `api/` recursively. A file below a folder named in `EXEMPT_FOLDERS` is left out. An endpoint is a module-level `def` or `async def` with a decorator that is a call `@<name>.<method>(...)`, where `<method>` is in `ROUTE_METHODS`.\n\nRules:\n1. `endpoints_not_returning_a_model`: the endpoint's return annotation is accepted when it is one of these:\n   - a `Name` imported in the file by `from <module> import <Name>`, where `<module>` starts with `erp_models` and `getattr(importlib.import_module(<module>), <Name>)` is a class subclassing `pydantic.BaseModel`;\n   - a subscript `List[X]` or `list[X]` of such a name;\n   - the constant `None`, which rule 3 judges.\n   Anything else is reported: a missing annotation, a dictionary, `JsonValue`, `JSONResponse`, `Response`, a local class, or a module that cannot be imported.\n2. `endpoints_building_a_response`: the endpoint's body holds a call whose callee name (`Name.id` or `Attribute.attr`) is `Response` or ends with `Response`.\n3. `none_returns_without_no_content`: the return annotation is `None` and the route decorator has no `status_code` keyword equal to the constant `NO_CONTENT` or to an attribute named `NO_CONTENT_NAME`.\n\nTests: `tests/conventions/responses/test_response_scanner.py` (class `TestResponseScanner`, fixtures under `tmp_path`) and `tests/conventions/responses/test_responses.py` (class `TestResponses`, one parametrized test asserting each of the three rules returns `[]` on `ROOT`).",
    "done_when": "`uv run pytest tests/conventions/responses/test_response_scanner.py -n 2` passes, and `uv run ruff check tests/conventions/responses` reports nothing.",
    "interface": "Module `tests/conventions/responses/response_scanner.py` (import `from tests.conventions.responses.response_scanner import ResponseScanner`), class `ResponseScanner` (no base class).\n\nClassVars:\n- `ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\"})`\n- `API_FOLDER: ClassVar[str] = \"api\"`\n- `EXEMPT_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"a2a_agent\", \"assistant_mcp_server\", \"copy_mcp_server\", \"mcp_server\", \"exception_handlers\"})`\n- `LIST_NAMES: ClassVar[FrozenSet[str]] = frozenset({\"List\", \"list\"})`\n- `MODELS_PACKAGE: ClassVar[str] = \"erp_models\"`\n- `NO_CONTENT: ClassVar[int] = 204`\n- `NO_CONTENT_NAME: ClassVar[str] = \"HTTP_204_NO_CONTENT\"`\n\nConstructor and methods:\n- `def __init__(self, root: Path) -> None` stores `self.root`.\n- `def endpoints_not_returning_a_model(self) -> List[str]`\n- `def endpoints_building_a_response(self) -> List[str]`\n- `def none_returns_without_no_content(self) -> List[str]`\n\nEach public method returns its offenders sorted, each as `\"<path relative to root, posix>:<line of the def> <function name>\"`. Nothing is raised, and a file that cannot be read or parsed is skipped.\n\nScope: for each service of `tests.conventions.helpers.service_folders(root)` (a folder of `backend/` holding a `Dockerfile`), and each package folder of its `src/` that has an `api/` folder, every `*.py` below `api/` recursively. A file below a folder named in `EXEMPT_FOLDERS` is left out. An endpoint is a module-level `def` or `async def` with a decorator that is a call `@<name>.<method>(...)`, where `<method>` is in `ROUTE_METHODS`.\n\nRules:\n1. `endpoints_not_returning_a_model`: the endpoint's return annotation is accepted when it is one of these:\n   - a `Name` imported in the file by `from <module> import <Name>`, where `<module>` starts with `erp_models` and `getattr(importlib.import_module(<module>), <Name>)` is a class subclassing `pydantic.BaseModel`;\n   - a subscript `List[X]` or `list[X]` of such a name;\n   - the constant `None`, which rule 3 judges.\n   Anything else is reported: a missing annotation, a dictionary, `JsonValue`, `JSONResponse`, `Response`, a local class, or a module that cannot be imported.\n2. `endpoints_building_a_response`: the endpoint's body holds a call whose callee name (`Name.id` or `Attribute.attr`) is `Response` or ends with `Response`.\n3. `none_returns_without_no_content`: the return annotation is `None` and the route decorator has no `status_code` keyword equal to the constant `NO_CONTENT` or to an attribute named `NO_CONTENT_NAME`.\n\nTests: `tests/conventions/responses/test_response_scanner.py` (class `TestResponseScanner`, fixtures under `tmp_path`) and `tests/conventions/responses/test_responses.py` (class `TestResponses`, one parametrized test asserting each of the three rules returns `[]` on `ROOT`).",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Vulnerability-case endpoints return their models",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py"
    ],
    "brief": "In `backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py`, make the ten endpoints return the service's models as they are, instead of `model_dump(mode=\"json\")` dictionaries, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):\n- `create_case`, `case`, `change`, `confirm`, `close`, `send_report`, `record_fix` and `disclose` return `VulnerabilityCaseItem`;\n- `list_cases` returns `ListPage`;\n- `history` returns `List[VulnerabilityCase]`.\n\nKeep every path, decorator, role guard, parameter, log line and `Raises:` section. Change only the return annotations, the returned expressions, the imports and each docstring's `Returns:`. Remove the `JsonValue` import only if nothing else uses it: the bodies still are `Dict[str, JsonValue]`. The JSON bodies must stay identical, and the existing tests in `backend/devops/tests/api/v1/github/vulnerability_case/` pin them: do not change them. Do not touch `openapi-before.json` (K18 regenerates it). If a test fails because of another task's file, report it in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/github -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/vulnerability-cases` path (the snapshot test waits for K18). `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.",
    "interface": "Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Agent-run endpoints return their models",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/agent/devops_agent.py"
    ],
    "brief": "In `backend/devops/src/erp_devops/api/v1/agent/devops_agent.py`, convert four endpoints, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):\n- `record_run` returns `DevOpsAgentRun`, keeping `status_code=status.HTTP_201_CREATED` on the decorator.\n- `list_runs` returns `List[DevOpsAgentRun]`.\n- `get_run` returns `DevOpsAgentRun`.\n- `authorise_read` takes an injected `response: Response` (`from fastapi import Response`), sets `response.status_code` to 403 when the entry is refused, and returns the `AuditEntry`. Its decorator lists 403 in `responses=`, as D587 says (\"the other codes are listed in the decorator's responses=\").\n\nRemove the `JSONResponse` import. Keep every log line, the budget evaluation of `record_run`, `change_right` and `list_rights` as they are. Update each docstring's `Returns:`. The JSON bodies and status codes must stay identical, as the tests in `backend/devops/tests/api/v1/agent/devops_agent/` pin them: do not change those tests. Do not touch `openapi-before.json`.\n\nInterface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/agent/devops_agent -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/agent-runs` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.",
    "interface": "Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "wave": 2
  },
  {
    "id": "K12",
    "title": "Copy endpoints return their models",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/copy/copy.py"
    ],
    "brief": "In `backend/devops/src/erp_devops/api/v1/copy/copy.py`, make the endpoints return models instead of `JSONResponse`s, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):\n- `refresh` and `status` return the `CopySummary` they build.\n- `mcp_config` returns the `McpConfig` it builds, with `response_model_by_alias=True` on its decorator. That keeps the `mcpServers` key that `claude --mcp-config` reads, which D587 asks to keep.\n\nRemove the `JSONResponse` import. Keep the error paths, logs and status codes. Update each docstring's `Returns:`. The JSON bodies must stay identical, as the tests in `backend/devops/tests/api/v1/copy/` pin them: do not change them. Do not touch `openapi-before.json`.\n\nInterface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/copy -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/copies` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.",
    "interface": "Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "wave": 2
  },
  {
    "id": "K13",
    "title": "Request-status endpoints return their models",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/request/status.py"
    ],
    "brief": "In `backend/devops/src/erp_devops/api/v1/request/status.py`, convert two endpoints, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):\n- `record_event` returns `List[RequestStatus]`, the service's changes as they are.\n- `offer_factory` returns `List[RequestNotice]`, keeping `status_code=status.HTTP_201_CREATED` on its decorator.\n\nRemove the `JSONResponse` import. Leave the other endpoints of the file unchanged. Update each docstring's `Returns:`. The JSON bodies and status codes must stay identical, as the tests in `backend/devops/tests/api/v1/request/status/` pin them: do not change them. Do not touch `openapi-before.json`.\n\nInterface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/request/status -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/request-statuses` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.",
    "interface": "Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "wave": 2
  },
  {
    "id": "K14",
    "title": "Vote endpoints return a model or nothing",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K08"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/request/vote.py"
    ],
    "brief": "In `backend/devops/src/erp_devops/api/v1/request/vote.py`, convert two endpoints, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):\n- `cast` returns `RequestVoteReceipt.from_vote(vote)`, keeping `status_code=status.HTTP_201_CREATED` on its decorator.\n- `withdraw` is annotated `-> None` with `status_code=status.HTTP_204_NO_CONTENT` on its decorator, and its body returns nothing. This is the one exception D587 allows.\n\nRemove the `JSONResponse` and `Response` imports. Keep the body validation, the logs and `company_votes` and `public` as they are. Update each docstring's `Returns:`, and drop the `Returns:` of `withdraw`. The JSON bodies and status codes must stay identical, as the tests in `backend/devops/tests/api/v1/request/vote/` pin them: do not change them. Do not touch `openapi-before.json`.\n\nInterface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/request/vote -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/request-votes` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.",
    "interface": "Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Quality endpoint returns QualitySummary",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K08"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/agent/quality.py"
    ],
    "brief": "In `backend/devops/src/erp_devops/api/v1/agent/quality.py`, make `report` return `QualitySummary.from_report(result)` instead of a hand-built dictionary, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md). The JSON keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message` through the model's aliases. Keep the UTC handling of naive dates, the logs and the role guard. Remove the `JsonValue` and `Dict` imports if nothing else uses them. Update the docstring's `Returns:`. The JSON body must stay identical, as the tests in `backend/devops/tests/api/v1/agent/quality/` pin it (S-F25-19): do not change them. Do not touch `openapi-before.json`.\n\nInterface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/agent/quality -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names `/v1/quality` or `QualitySummary`. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.",
    "interface": "Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "wave": 3
  },
  {
    "id": "K16",
    "title": "Budget endpoints return their models",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K06"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/spend/budget.py"
    ],
    "brief": "In `backend/devops/src/erp_devops/api/v1/spend/budget.py`, make the four endpoints return the new spend models instead of renamed dictionaries, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):\n- `set_budget` returns `BudgetVersion.from_budget(saved)`.\n- `budget` returns `RequestBudgetStatus.from_status(...)`.\n- `run_admission` returns `RequestRunAdmission.from_admission(admission)`.\n- `notices` returns a `BudgetNoticePage` of `BudgetNoticeItem.from_notice(...)`, with the same slicing, page, size and total as today.\n\nKeep the body validation of `set_budget`, its exceptions, the role guards and the logs. Remove the dictionary-renaming code and any `JsonValue` import that nothing uses any more: `payload` keeps `Dict[str, JsonValue]`. Update each docstring's `Returns:`. The JSON bodies must stay identical, as the tests in `backend/devops/tests/api/v1/spend/budget/` pin them: do not change them. If a model of K06 serialises a value differently, report it in `blocked_by` (TKT-19) rather than working around it. Do not touch `openapi-before.json`.\n\nInterface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/spend/budget -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/requests/{request_id}/budget`, `/run-admission` or `/v1/budget-notices` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.",
    "interface": "Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "wave": 3
  },
  {
    "id": "K17",
    "title": "Cost endpoints return their models",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K07"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/spend/cost.py"
    ],
    "brief": "In `backend/devops/src/erp_devops/api/v1/spend/cost.py`, make the two endpoints return models instead of hand-built dictionaries, as D587 requires (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; endpoint shape D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md):\n- `page` returns `CostsPage.from_costs_page(result)`.\n- `request_costs` returns `RequestCostsItem.from_request_costs(found)`.\n\nKeep the query bounds, the role guard and the logs. Remove the `JsonValue` and `Dict` imports if nothing uses them. Update each docstring's `Returns:`. The JSON bodies must stay identical, money included: `str(Decimal)` today. The tests in `backend/devops/tests/api/v1/spend/cost/` pin them: do not change them. If a model of K07 serialises a value differently, report it in `blocked_by` (TKT-19). Do not touch `openapi-before.json`.\n\nInterface (the tests and the code meet on it): Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/v1/spend/cost -n 2` passes. In `uv run --package devops pytest backend/devops/tests/api/test_openapi.py -n 2`, no failing case names a `/v1/costs` path. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing.",
    "interface": "Package `erp_devops.api.v1` (`backend/devops/src/erp_devops/api/v1/`) after T1.49 (D587). Every path, method, tag, summary, role guard, parameter, status code, JSON key and JSON value stays as it is. Only the return annotation, the lines that build the answer and the docstring's `Returns:` change. No endpoint imports or calls `JSONResponse` or `Response(...)`. The one `Response` left is the injected parameter of `authorise_read` (`from fastapi import Response`).\n\nReturn types, by router:\n- `github/vulnerability_case.py`: each endpoint returns the service's model as it is.\n  - `create_case -> VulnerabilityCaseItem` (the decorator keeps `status_code=201`)\n  - `list_cases -> ListPage`\n  - `case -> VulnerabilityCaseItem`\n  - `history -> List[VulnerabilityCase]`\n  - `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose -> VulnerabilityCaseItem`\n- `spend/budget.py`:\n  - `set_budget -> BudgetVersion` (`BudgetVersion.from_budget(saved)`)\n  - `budget -> RequestBudgetStatus` (`RequestBudgetStatus.from_status(await budgets.status(request_id))`)\n  - `run_admission -> RequestRunAdmission` (`RequestRunAdmission.from_admission(admission)`)\n  - `notices -> BudgetNoticePage` (`BudgetNoticePage(items=[BudgetNoticeItem.from_notice(notice) for notice in every[start : start + size]], page=page, size=size, total=len(every))`)\n- `spend/cost.py`:\n  - `page -> CostsPage` (`CostsPage.from_costs_page(result)`)\n  - `request_costs -> RequestCostsItem` (`RequestCostsItem.from_request_costs(found)`)\n- `agent/devops_agent.py`:\n  - `record_run -> DevOpsAgentRun` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `list_runs -> List[DevOpsAgentRun]`\n  - `get_run -> DevOpsAgentRun`\n  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description=\"The read an agent asks to make.\")], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`. It sets `response.status_code = status.HTTP_403_FORBIDDEN` when `entry.decision is AuditDecision.REFUSED`, leaves 200 otherwise, and returns the entry. Its decorator gains `responses={403: {\"model\": AuditEntry, \"description\": \"The read is refused: its audit entry.\"}}`.\n  - `change_right` and `list_rights` are unchanged.\n- `agent/quality.py`: `report -> QualitySummary` (`QualitySummary.from_report(result)`). The body keeps the keys `from`, `to`, `figures`, `kinds`, `enough` and `message`.\n- `request/status.py`:\n  - `record_event -> List[RequestStatus]`\n  - `offer_factory -> List[RequestNotice]` (the decorator keeps `status_code=status.HTTP_201_CREATED`)\n- `request/vote.py`:\n  - `cast -> RequestVoteReceipt` (`RequestVoteReceipt.from_vote(vote)`; the decorator keeps `status_code=status.HTTP_201_CREATED`)\n  - `withdraw -> None` (the decorator keeps `status_code=status.HTTP_204_NO_CONTENT`, and the body returns nothing)\n- `copy/copy.py`:\n  - `refresh -> CopySummary`\n  - `status -> CopySummary`\n  - `mcp_config -> McpConfig`, with `response_model_by_alias=True` on its decorator, so the body keeps the key `mcpServers`\n\nExisting models and their modules:\n- `VulnerabilityCaseItem`: `erp_models.schema.responses.github.vulnerability_case.item`\n- `VulnerabilityCase`: `erp_models.records.github.vulnerability_case.vulnerability_case`\n- `ListPage`: `erp_models.paging.list_page.list_page`\n- `DevOpsAgentRun`: `erp_models.records.agent.devops_agent_run.devops_agent_run`\n- `AuditEntry`: `erp_models.records.platform.audit_entry.audit_entry`\n- `AuditDecision`: `erp_models.records.platform.audit_entry.enums`\n- `RequestStatus`: `erp_models.records.request.status`\n- `RequestNotice`: `erp_models.records.request.notice.notice`\n- `CopySummary`: `erp_models.schema.responses.copy.summary.summary`\n- `McpConfig`: `erp_models.configuration.agent.mcp_config.mcp_config`\n\nNew models of T1.49 (`S` stands for `erp_models.schema.responses`):\n- `BudgetVersion`: `S.spend.budget_version.budget_version`\n- `RequestBudgetStatus`: `S.spend.request_budget_status.request_budget_status`\n- `RequestRunAdmission`: `S.spend.request_run_admission.request_run_admission`\n- `BudgetNoticeItem`: `S.spend.budget_notice_item.budget_notice_item`\n- `BudgetNoticePage`: `S.spend.budget_notice_page.budget_notice_page`\n- `KindCostItem`: `S.spend.kind_cost_item.kind_cost_item`\n- `RunCostItem`: `S.spend.run_cost_item.run_cost_item`\n- `RequestCostsItem`: `S.spend.request_costs_item.request_costs_item`\n- `CostsPage`: `S.spend.costs_page.costs_page`\n- `QualitySummary`: `S.agent.quality_summary.quality_summary`\n- `RequestVoteReceipt`: `S.request.vote_receipt.vote_receipt`\n\nOpenAPI checks in `backend/devops/tests/api/test_openapi.py` (class `TestOpenapi`, document `AppFactory(DevOpsConfig()).build().openapi()`). The success response at `paths[path][method].responses[status].content[\"application/json\"].schema` is either `{\"$ref\": ...}` or, for a list, `{\"type\": \"array\", \"items\": {\"$ref\": ...}}`. The `$ref`'s last segment, with a `-Output` suffix removed, ends with the model name. The expected responses are these:\n- `POST /v1/vulnerability-cases` 201: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases` 200: ListPage\n- `GET /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `GET /v1/vulnerability-cases/{advisory}/history` 200: array of VulnerabilityCase\n- `PATCH /v1/vulnerability-cases/{advisory}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/confirmation` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/closure` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/fix` 200: VulnerabilityCaseItem\n- `POST /v1/vulnerability-cases/{advisory}/disclosure` 200: VulnerabilityCaseItem\n- `PUT /v1/requests/{request_id}/budget` 200: BudgetVersion\n- `GET /v1/requests/{request_id}/budget` 200: RequestBudgetStatus\n- `GET /v1/requests/{request_id}/run-admission` 200: RequestRunAdmission\n- `GET /v1/budget-notices` 200: BudgetNoticePage\n- `GET /v1/costs/requests` 200: CostsPage\n- `GET /v1/costs/requests/{request_id}` 200: RequestCostsItem\n- `POST /v1/agent-runs` 201: DevOpsAgentRun\n- `GET /v1/agent-runs` 200: array of DevOpsAgentRun\n- `POST /v1/agent-runs/reads` 200: AuditEntry, and 403: AuditEntry\n- `GET /v1/agent-runs/{run_id}` 200: DevOpsAgentRun\n- `GET /v1/quality` 200: QualitySummary\n- `POST /v1/request-statuses/github-events` 200: array of RequestStatus\n- `POST /v1/request-statuses/{request_id}/factory-offer` 201: array of RequestNotice\n- `POST /v1/request-votes` 201: RequestVoteReceipt\n- `DELETE /v1/request-votes/{request_id}` 204: no `content`\n- `POST /v1/copies` 200: CopySummary\n- `GET /v1/copies/{run_id}` 200: CopySummary\n- `GET /v1/copies/{run_id}/mcp-config` 200: McpConfig\n\nThe component schema of each of these models has exactly these `properties`:\n- BudgetVersion: {request_id, amount_eur, set_by, set_at}\n- RequestBudgetStatus: {request_id, amount_eur, spent_eur, share_pct, state, thresholds_reached}\n- RequestRunAdmission: {request_id, kind, decision, turn_limit, status}\n- BudgetNoticePage: {items, page, size, total}\n- BudgetNoticeItem: {request_id, kind, threshold_pct, spent_eur, amount_eur, raised_at, recipients}\n- CostsPage: {items, page, size, total}\n- RequestCostsItem: {request_id, total_eur, kinds, runs}\n- KindCostItem: {kind, cost_eur, run_count}\n- RunCostItem: {run_id, request_id, kind, cost_eur, turns}\n- QualitySummary: {from, to, figures, kinds, enough, message}\n- RequestVoteReceipt: {request_id, state, voted_at}\n- McpConfig: {mcpServers}\n\nNo 2xx response of any operation, but a 204, has a schema that is neither a `$ref` nor an array of `$ref`.",
    "wave": 3
  },
  {
    "id": "K19",
    "title": "AGENT.md and the conventions page state D587",
    "agent": "doc-writer",
    "depends_on": [
      "K09"
    ],
    "files": [
      "AGENT.md",
      "docs/technical/architecture/conventions.md"
    ],
    "brief": "Write D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md) into the two documents it names, as the decision's Consequences ask.\n\n(1) `AGENT.md`, \"Layout\": under the bullet \"Every endpoint follows the FastAPI standard\" (D585, docs/specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md), add that every endpoint returns a Pydantic model of `erp_models`, or a `List` of one. That model comes from `schema/responses/<domain>/`, or is an existing model of `records/` or `outputs/` that is the whole answer, and its return annotation names it. An endpoint never returns a dictionary, a `JsonValue`, a `JSONResponse` or another `Response`. A fixed status code goes on the decorator, and one that depends on the outcome on an injected `response: Response`, with the other codes in `responses=`. A `204` endpoint returns `None` with `status_code=204`. The exception handlers and the A2A and MCP endpoints are left out.\n\n(2) `AGENT.md`, \"Rules a test enforces\": name `tests/conventions/responses/` beside the router, tag and mirror tests.\n\n(3) `docs/technical/architecture/conventions.md`: add the rule entry in the shape of the D586 tag entry. It names the three breaches the test catches and the exemptions, and links D587 and `tests/conventions/responses/`.\n\nWrite plain British English, with no em dashes. Change nothing else in either file. The specifications of `docs/specs/` are read-only.",
    "done_when": "`AGENT.md` and `docs/technical/architecture/conventions.md` state the D587 rule with its link and name `tests/conventions/responses/`, and `git diff --stat` shows only these two files changed by this task.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K21",
    "title": "README and graph of the models library",
    "agent": "doc-writer",
    "depends_on": [
      "K06",
      "K07",
      "K08"
    ],
    "files": [
      "backend/models/README.md",
      "backend/models/.graphify/graph.svg",
      "backend/models/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update `backend/models/README.md` for the new response models of `schema/responses/` (TKT-29, the `readme` skill in `.claude/skills/readme/`): the spend answers `BudgetVersion`, `RequestBudgetStatus`, `RequestRunAdmission`, `BudgetNoticeItem`, `BudgetNoticePage`, `KindCostItem`, `RunCostItem`, `RequestCostsItem` and `CostsPage`, plus `agent/QualitySummary` and `request/RequestVoteReceipt`. Explain that they exist because every endpoint returns a Pydantic model (D587, docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md; the `schema/responses/<domain>/` kind of docs/technical/architecture/repository-layout.md). Keep the README in the shape of the root one. Then redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. Do not edit `backend/models/importers.yaml` or `backend/README.md`: integration regenerates them.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K18",
    "title": "Regenerate the devops OpenAPI snapshot",
    "agent": "implementer",
    "depends_on": [
      "K09",
      "K10",
      "K11",
      "K12",
      "K13",
      "K14",
      "K15",
      "K16",
      "K17"
    ],
    "files": [
      "backend/devops/tests/api/openapi-before.json"
    ],
    "brief": "Once every router is converted, regenerate `backend/devops/tests/api/openapi-before.json` from `AppFactory(DevOpsConfig()).build().openapi()`. Write it as `json.dumps(document, indent=2, sort_keys=True)` plus a final newline, as `test_openapi.py` checks. Use a one-off `uv run --package devops python -c ...` in your worktree, and leave no script or file behind (TKT-27). D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md) allows only the response schemas to change. Before you hand off, compare the old and new documents with a throwaway snippet. Only `responses` entries of operations and `components.schemas` may differ, plus the 403 entry of `POST /v1/agent-runs/reads`. Every path, method, parameter, request body, tag, summary, `operationId` and status code must be the same. If anything else changed, do not regenerate over it: report the router and the difference in `blocked_by` (TKT-19). Then run the whole devops suite and the conventions tests, which now include `tests/conventions/responses/`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes, `uv run pytest tests/conventions -n 2` passes (with `tests/conventions/responses/test_responses.py`), and the old and new documents differ only in operation `responses` and `components.schemas`.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K20",
    "title": "README and graph of devops",
    "agent": "doc-writer",
    "depends_on": [
      "K18"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update `backend/devops/README.md` for T1.49 (TKT-29, the `readme` skill in `.claude/skills/readme/`). Its API section must say that every endpoint returns a Pydantic model of `erp_models` (D587, docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). It must also say that the response schemas of the OpenAPI document are now typed, that `withdraw` answers 204 with no body, and that `authorise_read` sets 403 on an injected response. Keep the README in the shape of the root one, with its Mermaid diagram. Then redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Do not edit `backend/README.md`: it is a container README, and integration redraws it.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 5
  }
]
```

</details>
