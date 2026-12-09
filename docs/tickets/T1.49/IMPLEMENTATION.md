# T1.49: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Every endpoint returns a model of `erp_models` or a `List` of one, and only a `204` endpoint returns `None` ([D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md), [TICKET.md](TICKET.md)).
- Each former key stays a field under the same name, and the OpenAPI document changes only in its response schemas (criteria 3 and 7 of [TICKET.md](TICKET.md)).
- No `Any` and no `object` in annotations ([D577](../../specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md)), and one class per file with a `Test<Model>` of six tests ([`AGENT.md`](../../../AGENT.md)).
- The exception handlers and the A2A and MCP endpoints stay as they are (criterion 8).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the 11 renamed answers get their model | Rename the fields of the existing models (D588, rule 6) | New models in `schema/responses/` | `BudgetNotice` answers through serialisation aliases, to keep its stored keys |
| [D2](#d2) | How a new model is built from a record | A public `@classmethod` on each model | A shared base class or building in the router | Three distinct constructor names |
| [D3](#d3) | Keys that are Python keywords or aliased | Field aliases with `serialize_by_alias`, and `response_model_by_alias` for `mcpServers` | Rename the key | An inconsistent mechanism for the two aliased answers |
| [D4](#d4) | Where `McpConfig` lives | Returned from `configuration/` as it is | Copy it into `schema/responses/copy/` | The scanner does not check the kind of folder |
| [D5](#d5) | How the outcome-dependent status is documented | `response: Response` plus `responses=` | Build a `JSONResponse` | One OpenAPI addition outside the schemas |
| [D6](#d6) | What the devops README says about statuses | Claim only what the code does | Add the missing codes to OpenAPI | Other status codes are not described |
| [D7](#d7) | How the convention test judges a return | A syntax-tree scanner in `tests/conventions/responses/` | A runtime check of the OpenAPI document | A scanner to maintain |
| [D8](#d8) | Where the OpenAPI checks live | The existing `test_openapi.py` | Per-router test folders | One larger test file |

## <a id="d1"></a>D1: Where the 11 renamed answers get their model

**Chosen:** one model per entity: the existing models take the names the API answers, and only four answers get a new model · **Where:** [`status.py`](../../../backend/models/src/erp_models/schema/responses/spend/budget/status.py), [`run_admission.py`](../../../backend/models/src/erp_models/schema/responses/spend/budget/run_admission.py), [`cost/request.py`](../../../backend/models/src/erp_models/schema/responses/spend/cost/request.py), [`cost/kind.py`](../../../backend/models/src/erp_models/schema/responses/spend/cost/kind.py), [`records/spend/cost/run.py`](../../../backend/models/src/erp_models/records/spend/cost/run.py), [`records/spend/budget/notice.py:56-57`](../../../backend/models/src/erp_models/records/spend/budget/notice.py#L56-L57) · **Source:** [PLAN.md](PLAN.md), the owner's D588 layout, rule 6

| Option | For | Against |
| --- | --- | --- |
| ✅ Rename the fields of the existing models | One model per entity, no copy (D588, rule 6). The JSON keys stay the same, as D587 asks. | The services follow the rename: `request` to `request_id`, `work_kind` to `kind`, `runs` to `run_count`. |
| New response models beside them | The service and storage are untouched. | `BudgetStatus`, `RunAdmission`, `BudgetNotice`, `KindCost`, `RunCost`, `RequestCosts` and `RequestCostsPage` were copied in shape, seven near-copies. |

**Trade-off:** `BudgetNotice` is stored in the notice file under the keys `request` and `notice_kind`, which must not change: it keeps those field names and answers `request_id` and `kind` through `serialization_alias`, which FastAPI applies to every answer. The other models are never stored and take the names outright. `BudgetVersion`, `BudgetNoticePage`, `QualitySummary` and `RequestVoteReceipt` stay new models, since no existing model answers their keys. The devops health answer, `ServiceHealth`, was the same model as `HealthStatus` and is replaced by it.

**Revisit when:** a stored record's key must change: the stored lines then need a migration, and the alias goes.

## <a id="d2"></a>D2: How a new model is built from a record

**Chosen:** a public `@classmethod` constructor on each new model (`from_budget`, `from_report`, `from_vote`) · **Where:** [`budget.py:74`](../../../backend/devops/src/erp_devops/api/v1/spend/budget.py#L74) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ A classmethod on each model | [`AGENT.md`](../../../AGENT.md) allows `@classmethod` constructors. Each name is distinct, so no shared base class is needed. The endpoint stays one line. | Three names, none shared. |
| Build the model in the router | No new method. | The `api` layer holds field-copying logic, and the router grows. |

**Trade-off:** the copying sits in `erp_models`, beside the fields it renames.

**Revisit when:** two constructors share a name and meaning, which [`AGENT.md`](../../../AGENT.md) would then ask to share a base class.

## <a id="d3"></a>D3: Keys that are Python keywords or aliased

**Chosen:** `QualitySummary` aliases `from` and `to` with `validate_by_name`, `validate_by_alias` and `serialize_by_alias`, and `mcp_config` sets `response_model_by_alias=True` · **Where:** [`quality_summary.py:36-45`](../../../backend/models/src/erp_models/schema/responses/agent/quality/summary.py#L36-L45), [`copy.py:102-105`](../../../backend/devops/src/erp_devops/api/v1/copy/copy.py#L102-L105) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Aliases | The keys `from`, `to` and `mcpServers` do not change (criterion 4). | Two mechanisms: a model flag and a decorator flag. |
| Rename the keys | Plain Python names. | Breaks the contract that Claude and the callers read. |

**Trade-off:** the follow-ups note that `serialize_by_alias=True` on `McpConfig` would be a single mechanism, but D587 names the decorator flag.

**Revisit when:** a caller dumps `McpConfig` without the decorator.

## <a id="d4"></a>D4: Where `McpConfig` lives

**Chosen:** return `McpConfig` from `configuration/` as it is · **Where:** [`mcp_config.py`](../../../backend/models/src/erp_models/schema/responses/copy/mcp/config.py) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Return the existing model | D587 returns an existing record that is the whole answer, as it is. No copy. | It is not in `schema/responses/`. |
| Copy or alias it into `schema/responses/copy/` | One kind for every answer. | A second class for the same file. |

**Trade-off:** the scanner accepts any `erp_models` model and does not check the kind.

**Revisit when:** the review decides on the follow-up: move it, or record it as an accepted exception.

## <a id="d5"></a>D5: How the outcome-dependent status is documented

**Chosen:** `authorise_read` takes `response: Response`, sets `403` when refused, and lists `403` with `AuditEntry` in `responses=` · **Where:** [`devops_agent.py:92-124`](../../../backend/devops/src/erp_devops/api/v1/agent/devops_agent.py#L92-L124) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Injected `Response` and `responses=` | D587 says so. The return stays a model. | The OpenAPI document gains a `403` entry. |
| Build a `JSONResponse` | Status and body in one place. | Forbidden by D587 and the new test. |

**Trade-off:** one OpenAPI change outside the schemas, which documents behaviour that already existed.

**Revisit when:** another route's status depends on its outcome, and it must list the same entry.

## <a id="d6"></a>D6: What the devops README says about statuses

**Chosen:** reword the paragraph to claim only what the code does: `204` for withdraw, `403` on `POST /v1/agent-runs/reads`, and `404` and `409` from the handlers as `application/problem+json` · **Where:** [`README.md:924-931`](../../../backend/devops/README.md#L924-L931) · **Source:** K20 (round 1 finding)

| Option | For | Against |
| --- | --- | --- |
| ✅ Reword | The README matches the OpenAPI document as it is, and the review checked it against `devops_agent.py:95` and the handlers. | Other status codes are not described. |
| Add the missing codes to OpenAPI | The first claim would hold. | It changes the document beyond its schemas, against criterion 7. |
| Drop the paragraph | No false claim. | The README no longer explains the `204` and `403` cases. |

**Trade-off:** less detail to be accurate.

**Revisit when:** the other routes list their codes in `responses=`.

## <a id="d7"></a>D7: How the convention test judges a return

**Chosen:** `ResponseScanner` reads the syntax tree and resolves an annotation to an `erp_models` class · **Where:** [`response_scanner.py:105`](../../../tests/conventions/responses/response_scanner.py#L105) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Syntax-tree scanner | Same shape as the tag and router tests in `tests/conventions/`. It needs no running application and leaves out `api/a2a_agent/`, the `*_mcp_server/` folders and `api/exception_handlers/`. | It imports `erp_models` to check a name. |
| Check the OpenAPI document | Sees the final types. | It cannot see a built `JSONResponse` or a `None` return. It is an open point whether a runtime check was considered. |

**Trade-off:** a scanner to maintain, with a fixture for each breach.

**Revisit when:** a service other than `devops` uses a different annotation form.

## <a id="d8"></a>D8: Where the OpenAPI checks live

**Chosen:** the existing [`test_openapi.py`](../../../backend/devops/tests/api/test_openapi.py) · **Source:** [PLAN.md](PLAN.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ One existing file | Some per-router test folders are at the five-file limit, such as `tests/api/v1/github/vulnerability_case`. Endpoint tests already pin the bodies. | The file grows. |
| Per-router folders | Closer to each router. | Breaks the five-file limit. |

**Trade-off:** one place for the contract checks.

**Revisit when:** the file needs several test classes ([`AGENT.md`](../../../AGENT.md)).

## 📝 Assumptions behind the choices

None accepted by the reviewer.
