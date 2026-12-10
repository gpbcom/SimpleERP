🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D590 No JSON dictionary in a public signature: every public method and endpoint takes and returns models

# 📜 D590 No JSON dictionary in a public signature: every public method and endpoint takes and returns models

**Status:** ✅ decided

## Context

[D587](d587-endpoints-return-pydantic-models.md) made every endpoint return a Pydantic model. It said nothing of what
an endpoint takes, nor of the other public methods. [D577](d577-no-any-and-no-object-in-type-annotations.md) banned
`Any` and `object`, and `Dict[str, JsonValue]` took their place wherever a value was a JSON object.

An AST scan of `backend/`, `plugins/` and `sdk/` on `origin/develop`, on 9 December 2026, finds 49 public signatures
that take or return `Dict[str, JsonValue]`, alone or inside `Optional`, `List` or `Union`. Each is a public method of
a class (a name without a leading underscore) or a FastAPI endpoint, in the `src/` folders:

| What | Where | Sites |
| --- | --- | --- |
| Endpoints that take their body as a dictionary and validate it inside | `api/v1/agent/devops_agent.py`: `record_run`, `authorise_read`, `change_right`; `api/v1/copy/copy.py`: `refresh`; `api/v1/github/vulnerability_case.py`: `create_case`, `change`, `confirm`, `record_fix`; `api/v1/request/status.py`: `record_event`, `choose_factory_offer`, `add_comment`, `rate`; `api/v1/request/vote.py`: `cast`; `api/v1/spend/budget.py`: `set_budget` | 14 |
| Endpoints that only return a dictionary, which T1.49 converts under D587 | `list_runs`, `report`, `list_cases`, `case`, `history`, `close`, `send_report`, `disclose`, `budget`, `run_admission`, `notices`, `page`, `request_costs` | 13 |
| Repositories whose record is a dictionary: `create`, `read`, `update` and `list` of each | `ConfigurationRepository` (`devops`, `storage/platform/`), `CompanySourceRepository` (`devops`, `storage/copy/`), `ContractRepository` (`platform`, `storage/contract/`) | 12 |
| A service whose resource is a dictionary: `create`, `get` and `update` | `LogService` (`devops`, `service/platform/`) | 3 |
| The MCP tool calls, `call_tool(name, arguments)` | `McpServer`, `AssistantMcpServer`, `CopyMcpServer` (`devops`, `api/`) | 3 |
| Protocol documents built for a caller | `A2aAgent.card` (the A2A agent card), `ToolRunner.input_schema` (the JSON Schema of a tool's arguments) | 2 |
| The OpenAPI document a service generates, checked against the committed one | `ContractService.check(generated)` (`platform`) | 1 |
| The raw configuration, before it is validated | `EnvironmentOverrides.apply(data)` (`erp_config`) | 1 |
| **Total** | 27 endpoints and 16 methods in `devops`, 5 methods in `platform`, 1 in `erp_config` | **49** |

Six of the 14 endpoints that take a dictionary also return one (`create_case`, `change`, `confirm`, `record_fix`,
`record_event`, `set_budget`). The same scan of the main checkout, which holds T1.49's uncommitted changes, finds 36
sites: the 14 endpoints that take a dictionary and the 22 methods, the 13 return-only endpoints being already
converted. **T1.51 recounts the sites on its own base** before it plans.

A dictionary in a signature hides its fields from the type checker, the reader and the OpenAPI document. An endpoint
that takes its body as a dictionary checks its keys by hand (`set_budget` reads `payload.get("amount_eur")` and
compares `sorted(payload)`), so the request schema of `openapi.json` says only "an object", and the generated API
client of the front ends does not know the fields.

## Options

- **Keep the dictionaries.** Nothing changes. The 49 signatures stay untyped, and each endpoint keeps checking its body
  by hand.
- **Replace every site with a Pydantic model of `erp_models`.** A body, a row or a result with known fields becomes a
  model with those fields. A free-form JSON document (the raw configuration before validation, an OpenAPI document, a
  JSON Schema, the arguments of an MCP tool call) becomes a named `RootModel`, so the signature names what the document
  is, and the dictionary stays inside the model.
- **Replace only the endpoints.** The request bodies gain their schemas in `openapi.json`, but the services, the
  repositories and the protocol classes keep their dictionaries, and the rule has to say which public method may keep
  one.

## Choice

**Replace every site with a Pydantic model of `erp_models`**:

- **The rule.** No public method (a name without a leading underscore) of any class in `backend/`, `plugins/` or
  `sdk/`, and no FastAPI endpoint, takes a parameter or returns a value annotated with `Dict[str, JsonValue]`, alone or
  inside `Optional`, `List`, `Union` or another generic. The type argument of a generic base class is covered too
  (`BaseRepository[Dict[str, JsonValue], ...]`), since it types the inherited methods. Each one takes or returns a
  Pydantic model of `erp_models` instead, created where none exists.
- **Request bodies.** An endpoint takes its body as a typed parameter, `payload: Annotated[<Model>, Body(...)]`, and
  FastAPI validates it before the endpoint runs. The checks the endpoint made by hand move into the model's validators.
  The model is in `schema/requests/<domain>/`, or is the existing model the endpoint validates today when it already is
  the whole body.
- **Repository rows.** A repository's record is a model of `records/<domain>/`.
- **Free-form JSON documents.** A document whose shape the service does not own is a named `RootModel` whose `root`
  is the dictionary: the raw configuration, the logging configuration, the OpenAPI document, the JSON Schema of a
  tool's arguments, the MCP tool arguments, and a company's live data read by `CompanySourceRepository`. The
  `RootModel` has one `root` field with its description and its validator. `extra="forbid"` does not apply to it:
  Pydantic refuses that setting on a `RootModel`.
- **Where the models go**, in the kinds of [AGENT.md](../../../../AGENT.md)'s Models library and in the tree of
  [D588](d588-erp-models-grouped-by-entity.md) (kind, domain, entity): the request bodies in
  `schema/requests/<domain>/`, the repository rows in `records/<domain>/`, the raw and the logging configuration in
  `configuration/`, and the other protocol documents as the assumption below says.
- **The HTTP contract does not change**: every path, method, role, status code, problem code, field name and value,
  summary, tag, `operationId` and response schema stays. Only the request schemas are added to `openapi.json`.

## Decided by

The owner, on 9 December 2026, during phase P1, while T1.49 was in its review, in these words: "Remove ALL
Dict[str, JsonValue] of EVERY publicly exposed methods AND FastAPI endpoint. Place them by Pydantic models. Create new
Pydantic models if needed." A new ticket applies it:
[T1.51](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-51).

**Widened by the owner on 10 December 2026**: no plain dictionary in a public method, whatever its types. The owner
named `Dict[str, str]` as an example of what to remove.
[T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53) applies it.

## Consequences

- **Extends [D587](d587-endpoints-return-pydantic-models.md)** from the endpoints' answers to their request bodies and
  to every public method. **Completes [D577](d577-no-any-and-no-object-in-type-annotations.md)**: a JSON object in a
  signature is a model, never a dictionary of `JsonValue`. **Keeps [D585](d585-endpoints-follow-the-fastapi-standard.md)**:
  an endpoint keeps its shape, and its body parameter is now a model.
- **A refused body is still answered 422 through the problem handler.** Today, in `devops`,
  [`ProblemHandler`](../../../../backend/devops/src/erp_devops/api/exception_handlers/problem.py) lists
  `RequestValidationError` in its `INVALID_REQUESTS` and answers it in `handle_invalid` with the status 422 and the
  code `DEVOPS-REQUEST-01`, in `application/problem+json`, never quoting the error. `RunProblemHandler`, the handler the
  application registers, adds Pydantic's `ValidationError` and the models' own `SE` exceptions, and names the fields at
  fault, but for the customer bodies of `UNNAMED_BODIES`. With a typed body, FastAPI validates first: a Pydantic error
  reaches `handle_invalid` as a `RequestValidationError`, and a model's own `SE` exception, which is no `ValueError`,
  passes through Pydantic to its handler, as today. The handlers name the fields of a `RequestValidationError` as they
  name those of a `ValidationError` today, so the status, the code and the fields of every refused body stay as they
  are, and the tests of `backend/devops/tests/api/` prove it.
- **The request schemas appear in `openapi.json`**: each body gains its fields, and the generated API client of the
  front ends gains the types. `backend/devops/tests/api/openapi-before.json` is regenerated for the request schemas
  only, and so is the committed document of `platform` if one of its endpoints changes.
- **A test of `tests/conventions/`** fails, each on a fixture of its breach, on a public method or an endpoint that
  takes or returns `Dict[str, JsonValue]`, alone or nested, and on a generic base class whose type argument is one. It
  passes on the repository. Its allow-list is only `FORCED_ANNOTATIONS` of
  [`tests/conventions/helpers.py`](../../../../tests/conventions/helpers.py), for a signature that a third-party base
  class forces. On 9 December 2026, no site of the table above is forced: the three `call_tool` methods override the
  service's own `McpServer`, and the MCP SDK is called, not overridden.
- **New models in `erp_models`**, one file per model, each with a `Field(description=...)` per field, its validators
  and its exceptions, and its `Test<Model>` with the six tests of `AGENT.md`. `backend/models/importers.yaml` is
  regenerated.
- **`AGENT.md`'s Typing and Pydantic models, and [the conventions page](../../../technical/architecture/conventions.md),
  are updated by T1.51**, not with this decision, as for D587 and D589.
- **T1.50 waits for T1.51**, so that its `INFO` logs wrap the final signatures, and T1.29, T1.30 and T1.31, which wait
  for T1.50, come after T1.51 too.
- **Since 10 December 2026, a dictionary of any type is refused the same way.** Seven public methods and fields of
  `devops` and its models still had one: `VulnerabilityCaseService.deadlines`, `RequestService.rank`, and the `filters` of
  `PageFilter`, `IssueFilter`, `RequestFilter`, `RequestStatusQuery` and `RequestVoteQuery`. T1.53 gives each one a
  model, and widens the test of `tests/conventions/signatures/` and `AGENT.md`. The typed options of a repository
  ([D602](d602-repositories-have-five-operations-only.md)) are named arguments, not a dictionary.
- Rules out: a public method or an endpoint that takes or returns a plain dictionary, an endpoint that reads
  its body as a dictionary and checks its keys by hand, and a repository or service typed on a dictionary.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - **Private methods are not covered**: a method whose name starts with `_` may still take or return a dictionary,
    as `ProblemHandler._respond` builds its problem body. A local variable is no signature either.
  - **The harness is not covered**: `.claude/` and `.github/` use the standard library and `yaml` only, with no
    Pydantic, as `AGENT.md`'s Harness code states.
  - **The validators of `erp_models` are not covered**: a `validate_<field>` takes the raw `JsonValue` before
    validation, as `AGENT.md`'s Pydantic models states, and the `root` of a `RootModel` holds its free-form document.
  - **The rule covers the `src/` folders**, as the scan does. The tests' helpers are not covered.
  - **The rule names `Dict[str, JsonValue]`** and the spellings of the same type: `Mapping[str, JsonValue]` and a
    type alias of either. Since 10 December 2026, it also covers a dictionary of any other type, such as
    `Dict[str, str]` or `Dict[int, Decimal]`.
  - **No kind of `erp_models` is named for a protocol document**, neither in `AGENT.md` nor in D588. No new kind is
    created: each document goes in the kind of the way it travels. The A2A agent card and the JSON Schema of a tool's
    arguments, which a service answers, are in `schema/responses/<domain>/`. The MCP tool arguments, which a service
    receives, are in `schema/requests/<domain>/`. The generated OpenAPI document, which `ContractService.check` and
    `ContractRepository` handle, is in `outputs/contract/`, beside `ContractReport`. The owner can name a kind for
    them.
  - **The A2A and MCP endpoints keep the JSON-RPC envelope** that D587 leaves out of its rule. Their public methods
    (`card`, `call_tool`) are covered: they are public methods of a class.

## Related

- [D587 Every endpoint returns a Pydantic model](d587-endpoints-return-pydantic-models.md): the answers, which D590
  extends to the request bodies and the public methods.
- [D577 No `Any` and no `object` in type annotations](d577-no-any-and-no-object-in-type-annotations.md): the rule that
  the dictionaries of `JsonValue` worked around.
- [D585 Every endpoint follows the FastAPI standard, and a router class lives in `api/v1/routers/`](d585-endpoints-follow-the-fastapi-standard.md):
  the shape of an endpoint, kept.
- [D588 `erp_models` is grouped by domain and entity, as the service layer, with one model per entity](d588-erp-models-grouped-by-entity.md):
  the tree the new models go in.
- [D576 Repository layout after the mega-trends](d576-repository-layout-after-mega-trends.md): the layers and the
  models library.
- [D589 Every endpoint, service and repository entry, and every case, logs at INFO, with the request's context](d589-logs-trace-every-entry-and-case.md):
  the ticket after.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D589 Every endpoint, service and repository entry, and every case, logs at INFO, with the request's context](d589-logs-trace-every-entry-and-case.md) · ⬆️ [Up](README.md)
