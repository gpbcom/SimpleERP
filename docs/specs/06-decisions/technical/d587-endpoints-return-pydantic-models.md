🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D587 Every endpoint returns a Pydantic model

# 📜 D587 Every endpoint returns a Pydantic model

**Status:** ✅ decided

## Context

[D585](d585-endpoints-follow-the-fastapi-standard.md) set the shape of a router: a module-level `APIRouter`,
decorated `async def` endpoints and `Depends` providers. It did not say what an endpoint returns. On 9 December 2026,
the endpoints of `backend/devops` and `backend/platform` answered in four ways:

- **A Pydantic model of `erp_models`**, as `api/v1/request/request.py` (`IntakeReceipt`, `ListPage`, `RequestItem`),
  `api/v1/audit/audit.py` (`AuditPage`) and `api/v1/health/health.py` (`ServiceHealth`, `HealthStatus`). FastAPI
  validates the answer against the model and writes its schema in the OpenAPI document.
- **A dictionary.** 19 endpoints of `devops` return `Dict[str, JsonValue]` or `List[Dict[str, JsonValue]]`, built by
  hand from a record's `model_dump()`:

  | Router (path after [D586](d586-kebab-case-tags-and-api-mirrors-service.md)) | Endpoints |
  | --- | --- |
  | `api/v1/github/vulnerability_case.py` | 10: `create_case`, `list_cases`, `case`, `history`, `change`, `confirm`, `close`, `send_report`, `record_fix`, `disclose` |
  | `api/v1/spend/budget.py` | 4: `set_budget`, `budget`, `run_admission`, `notices` |
  | `api/v1/spend/cost.py` | 2: `page`, `request_costs` |
  | `api/v1/agent/devops_agent.py` | 1: `list_runs` |
  | `api/v1/agent/quality.py` | 1: `report` |
  | `api/v1/request/status.py` | 1: `record_event` |

- **A `JSONResponse` built by hand**, with a body, to choose the status code at run time: 8 endpoints of `devops`,
  `refresh`, `status` and `mcp_config` of `api/v1/copy/copy.py`, `record_run`, `authorise_read` and `get_run` of
  `api/v1/agent/devops_agent.py`, `cast` of `api/v1/request/vote.py` and `offer_factory` of
  `api/v1/request/status.py`.
- **A bare `Response`**, with no body: `withdraw` of `api/v1/request/vote.py`.

The dictionaries and the hand-built responses have an untyped OpenAPI response schema, so the generated API client and
a reader of the document do not know the fields, and nothing checks that the answer has them.

## Options

- **Keep the four ways.** Nothing changes, but 28 endpoints keep an untyped answer.
- **Declare `response_model=` on the decorator and keep the dictionaries and responses.** The schema is written, but
  the code still builds an untyped body, and a typo in a key is found only at run time.
- **Every endpoint returns a Pydantic model**, which is its return annotation, so the code, the validation and the
  OpenAPI schema have one source.

## Choice

**Every endpoint returns a Pydantic model**:

- **The rule.** Every FastAPI endpoint of `backend/` returns a Pydantic model of `erp_models`, defined in
  `schema/responses/<domain>/` (or an existing model of `records/` or `outputs/` that already is the whole answer), or
  a `List` of one. Its return annotation names that model, and FastAPI takes the response schema from it.
- **Never anything else.** An endpoint never returns `Dict[str, JsonValue]`, a list of dictionaries, a bare
  `JsonValue`, a `JSONResponse` or any other `Response` subclass, nor builds one in its body.
- **The status code.** A fixed status code is set on the decorator (`status_code=201`). A status code that depends on
  the outcome is set on an injected `response: Response` parameter (`response.status_code = ...`), and the endpoint
  still returns its model; the other codes are listed in the decorator's `responses=`.
- **One exception, the empty answer.** An endpoint that answers `204 No Content` returns `None`, with
  `status_code=204` on its decorator.
- **The HTTP contract does not change**: every path, method, role, status code, field name and value, problem,
  summary, tag and `operationId` stays as it is. Only the response schemas of the OpenAPI document gain their fields.

## Decided by

The owner, on 9 December 2026, during phase P1, in these words, while T1.48 was converting the routers: "All FastAPI
endpoint MUST return Pydantic models. Dict[str, JsonValue] is forbidden." The owner then added that an endpoint returns
no `JSONResponse` either: only Pydantic models. The owner chose that a new ticket, after T1.48, applies it:
[T1.49](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-49).

## Consequences

- **Refines [D585](d585-endpoints-follow-the-fastapi-standard.md)**: the endpoint of D585 keeps its shape, and its
  return annotation is now a model.
- **New response models** in `backend/models/src/erp_models/schema/responses/<domain>/`, one file per model, each with
  a `Field(description=...)` per field, its validators and its exceptions, `extra="forbid"` and `frozen=True`, and its
  `Test<Model>` with the six tests of `AGENT.md`. A dictionary's keys become the model's fields, under the same names.
  A body written with aliases today (`mcp_config` dumps `by_alias=True`) keeps them, through the model's
  `serialize_by_alias` or the decorator's `response_model_by_alias`.
- **A test of `tests/conventions/`** fails, each on a fixture of its breach, on an endpoint whose return annotation is
  not a `BaseModel` subclass or a `List` of one (a dictionary, a `JsonValue`, a `JSONResponse` or another `Response`),
  on an endpoint whose body builds and returns a `JSONResponse(...)`, and on a `None` return without
  `status_code=204`; it passes on the repository.
- **The exception handlers are no endpoints**: those of `api/exception_handlers/` (`problem.py`) keep their
  `JSONResponse`, which writes the `application/problem+json` body of an error.
- **The OpenAPI documents change only in their response schemas**: `backend/devops/tests/api/openapi-before.json` is
  regenerated, and the generated API client of the front ends gains the types.
- **`AGENT.md` and [the conventions page](../../../technical/architecture/conventions.md) are updated by T1.49, not
  with this decision**: on 9 December 2026, T1.48 is rewriting both in the main checkout, and a second change to them
  in parallel would conflict.
- **T1.29, T1.30 and T1.31 wait for T1.49** and are planned again after it, so that their new endpoints return models
  from the start.
- Rules out: an endpoint that returns a dictionary, a list of dictionaries, a bare JSON value, a `JSONResponse` or
  another `Response`, and a `response_model=` placed beside an untyped return.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - A `204 No Content` endpoint returns `None`: it has no body for a model to describe. The owner may forbid it, and
    such an endpoint would then return a model too, with another status code.
  - "All FastAPI endpoint" means every route of the services' `api/v1/` and every other route a service's FastAPI
    application declares with a decorator. The A2A and MCP endpoints (`api/a2a_agent/`, the `*_mcp_server/` modules)
    answer in the JSON-RPC envelope their protocol and its SDK write: they are out of the rule, and the conventions
    test names them. The owner can extend the rule to them. [D600](d600-one-layout-for-the-api-layer.md) groups them in `api/ai/`.
  - An existing model of `erp_models` that already is the whole answer (a record of `records/`) is returned as it is,
    rather than copied into `schema/responses/`.

## Related

- [D585 Every endpoint follows the FastAPI standard, and a router class lives in `api/v1/routers/`](d585-endpoints-follow-the-fastapi-standard.md):
  the shape of an endpoint, which D587 completes.
- [D586 Kebab-case router tags, and `api/v1/` mirrors `service/`](d586-kebab-case-tags-and-api-mirrors-service.md):
  the paths of the routers named above.
- [D577 No `Any` and no `object` in type annotations](d577-no-any-and-no-object-in-type-annotations.md): the rule that
  a dictionary of `JsonValue` worked around.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D586 Kebab-case router tags, and `api/v1/` mirrors `service/`](d586-kebab-case-tags-and-api-mirrors-service.md) · ⬆️ [Up](README.md)
