# T1.40: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- One service and one repository per entity, on the bases, classes of a layer that share public names sharing a base ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), criterion 1).
- The closed service may not link or copy AGPL code, so it has its own bases ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md), criterion 3).
- `openapi.json` does not change (criterion 4).
- AGENT.md: no module-level code, one class per file, async methods after sync ones, five files at most per folder, docstrings and logging in every method ([AGENT.md](../../../AGENT.md)).
- `AppFactory.create` takes no argument and is sync, and uvicorn calls it inside a running loop ([`app_factory.py:100`](../../../backend/devops/src/erp_devops/api/app_factory.py#L100)).
- `tests/conventions/` belongs to T1.42 and is not edited here.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Where the shared operations live | One abstract `EntityOperations` parent | Move each base to its own top-level folder | One more generic parameter |
| [D2](#d2) | How the 16 services merge into 8 | Merge by entity, helpers become private methods | Keep helper classes | Large `RequestService` |
| [D3](#d3) | How the factory loads the async configuration | Private loop in a worker thread | Make the factory async | Heavy for a one-off read |
| [D4](#d4) | The status of an unsupported operation | 405 with the existing `DEVOPS-REQUEST-01` | A new error code | The code is shared with other errors |
| [D5](#d5) | Blocking file work in async repositories | `asyncio.to_thread` | Block the loop | Thread hop per call |
| [D6](#d6) | Operations beyond the five on repositories | Fold them into the five with query and change models | Keep named methods | More models |
| [D7](#d7) | The backend README graph sentence | Name the nine most connected nodes, without counts | Top three, or with counts | Longer sentence |

## <a id="d1"></a>D1: Where the shared operations live

**Chosen:** one abstract generic parent `EntityOperations[ResultT, KeyT, CreateT, ChangeT, QueryT, PageT]` · **Where:** [`entity_operations.py:12`](../../../backend/devops/src/erp_devops/entities/entity_operations.py#L12), [`base_service.py:13`](../../../backend/devops/src/erp_devops/entities/base_service.py#L13), [`base_repository.py:12`](../../../backend/devops/src/erp_devops/entities/base_repository.py#L12) · **Source:** K09, K01 and K20, after the review of round 2

| Option | For | Against |
| --- | --- | --- |
| ✅ Shared parent | Layout and import paths stay. The duplicated `_unsupported` is gone. The T1.39 scanners find nothing ([evidence](tests-evidences/entity-scanners-devops.txt)) | One more generic parameter, `PageT`, for `ListPage` against `List[RecordT]` |
| Each base in its own top-level folder, as `erp_entities` does | Also satisfies the scanner | Moves files that the API, the services and the tests import |

**Trade-off:** a slightly heavier generic signature for stable paths. The plan change that added the two files was approved under TKT-11.

**Revisit when:** T1.42 takes `devops` out of `ENTITY_LAYERS_PENDING` and the scanner rules change.

## <a id="d2"></a>D2: How the 16 services merge into 8

**Chosen:** merge by entity, each helper a private method of the class that uses it · **Where:** [`request_service.py:141-466`](../../../backend/devops/src/erp_devops/service/request/request_service.py#L141-L466) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Private methods | Matches the ticket ("every helper becomes a private method") and the roadmap's 8 and 4 | `RequestService` is long |
| Keep helper classes | Smaller classes | Contradicts the ticket and the five-file-per-folder rule would be harder to keep |

**Trade-off:** one big class for intake. **Revisit when:** a split is decided by a later ticket.

## <a id="d3"></a>D3: Loading the configuration at start-up

**Chosen:** `asyncio.run` in a one-worker thread pool · **Where:** [`app_factory.py:100-125`](../../../backend/devops/src/erp_devops/api/app_factory.py#L100-L125) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Private loop in a thread | `create()` stays sync and without argument, as AGENT.md requires. An invalid file still fails before the application exists | Heavy for a file read |
| An async factory | No thread | Breaks the rule that `AppFactory.create()` is a sync classmethod |

**Trade-off:** accepted complexity, listed as a follow-up. **Revisit when:** the configuration is read in the lifespan.

## <a id="d4"></a>D4: Status and code of an unsupported operation

**Chosen:** 405 with `DEVOPS-REQUEST-01` · **Where:** [`operation_problem_handler.py:12`](../../../backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py#L12) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Existing code | TKT-8: no code invented. The reads already reuse it with 404 | A code names several situations |
| A new catalogue code | Precise | No specification gives one |

**Trade-off:** imprecise code for no invented fact. **Revisit when:** the specifications name a code for the 405.

## <a id="d5"></a>D5: Blocking file work

**Chosen:** `asyncio.to_thread` · **Where:** [`request_repository.py:193`](../../../backend/devops/src/erp_devops/storage/request/request_repository.py#L193), [`configuration_repository.py:108`](../../../backend/devops/src/erp_devops/storage/configuration/configuration_repository.py#L108) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ `to_thread` | The async endpoints never hold the event loop | A thread hop per call |
| Direct blocking calls | Simpler | Blocks the loop in async endpoints |

**Trade-off:** a small overhead. **Revisit when:** the records move off the local disk.

## <a id="d6"></a>D6: Operations beyond the five

**Chosen:** the label search is `list(GithubIssueQuery)`, the sub-issue link is `update(number, GithubSubIssueLink)`, the recent order is `list(IntakeRecordQuery)` · **Where:** [`user_ticket_repository.py:444-476`](../../../backend/devops/src/erp_devops/storage/user_ticket/user_ticket_repository.py#L444-L476) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Five methods only | Repositories of a layer share names and a base (D576) | New query models. `update` now parses GitHub's body strictly (follow-up) |
| Named extra methods | No new models | Breaks the shared-name rule |

**Trade-off:** a stricter parse of GitHub's answer. **Revisit when:** the real answer shape is tested.

## <a id="d7"></a>D7: The Code graph sentence of the backend README

**Chosen:** name the top nine God Nodes in the report's order, without counts · **Where:** [`backend/README.md`](../../../backend/README.md) · **Source:** FIX-backend/README.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Nine nodes, no counts | Matches the redrawn graph. Counts would go stale at each redraw | Longer sentence |
| Top three only | Short | Does not match the graph |
| With counts | Precise | Stale at each redraw |

**Trade-off:** length for accuracy. **Revisit when:** the graph is redrawn with other top nodes.

## 📝 Assumptions behind the choices

- The plan change approved under TKT-11 (K09 owns `entity_operations.py` and its test): supports [D1](#d1).
- The scanners ran from outside `tests/conventions`, leaving `ENTITY_LAYERS_PENDING` to T1.42: supports [D1](#d1).
