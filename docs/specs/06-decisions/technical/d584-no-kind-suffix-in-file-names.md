🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D584 No kind suffix in file names, in every layer

# 📜 D584 No kind suffix in file names, in every layer

**Status:** ✅ decided

## Context

[D579](d579-product-file-names-name-the-entity-not-the-layer.md) took five suffixes out of the product's Python file
names (`_service`, `_repository`, `_store`, `_response`, `_request`): `CustomerService` lives in
`service/customers/customer.py`. It left out the `api` layer and the other kinds of class, so on 4 December 2026, after
T1.46, the file names of the layers were not uniform:

- **Routers**: 7 of `backend/devops` end in `_router` (`api/v1/audit/audit_router.py`, `api/v1/resource_router.py`),
  some in the plural (`api/v1/budget/budgets_router.py`, `api/v1/cost/costs_router.py`), and three others are in the
  plural without the suffix (`api/v1/request/requests.py`, `api/v1/user_feature/user_features.py`,
  `api/v1/user_ticket/user_tickets.py`), while the service and the repository of each entity are
  `service/<entity>/<entity>.py` and `storage/<entity>/<entity>.py`, in the singular.
- **Other kinds**: 8 files of `src/` end in `_handler` (`api/exception_handlers/run_problem_handler.py`,
  `erp_context/api/refusal_handler/refusal_handler.py`), 1 in `_middleware`
  (`erp_context/api/company_context/company_context_middleware.py`), 1 in `_lifespan` (`api/app_lifespan.py`) and 10
  in `_factory` (`api/app_factory.py`, `service/factories/runnable_factory.py`,
  `erp_outbox/service/factories/sqlite/sqlite_relay_factory.py`), each with its test.

The owner asked that the `_router` suffix go, and that the files be named the same way in every layer.

## Options

- **Routers only.** The `_router` suffix and the plural router files go. The handlers, the middleware, the lifespan and
  the factories keep their names.
- **Every kind suffix.** No file name ends in a word that names the layer or the kind of the class it holds: D579's five
  and `_router`, `_handler`, `_middleware`, `_lifespan` and `_factory`. `api/app_factory.py`, which `AGENT.md` and the
  uvicorn command of every image name, is renamed too.
- **Every kind suffix but `api/app_factory.py`**, so that the uvicorn command of the images does not change.

## Choice

**Every kind suffix**, extending D579 to every layer and every kind of class:

- **No layer or kind suffix.** No Python file name of `backend/`, `plugins/` or `sdk/`, in `src/` and in `tests/`, ends
  in `_service`, `_repository`, `_store`, `_response`, `_request`, `_router`, `_handler`, `_middleware`, `_lifespan` or
  `_factory` when that word names the layer or the kind of what the file holds. The folder says the layer and the kind
  (`api/v1/`, `exception_handlers/`, `factories/`).
- **A router is named like its entity's service and repository**: `api/v1/<entity>/<entity>.py`, in the singular.
  `api/v1/budget/budgets_router.py` becomes `api/v1/budget/budget.py`, `api/v1/request/requests.py` becomes
  `api/v1/request/request.py`, and `api/v1/resource_router.py` becomes `api/v1/resource.py`. A router module still holds
  its `router = APIRouter(...)` and the endpoints it decorates.
  [D586](d586-kebab-case-tags-and-api-mirrors-service.md) puts a router at its service's path, `api/v1/spend/budget.py`.
- **The other kinds drop the word, and their classes keep it**:
  `exception_handlers/run_problem_handler.py` holds `RunProblemHandler` as `exception_handlers/run_problem.py`;
  `company_context/company_context_middleware.py` holds `CompanyContextMiddleware` as `company_context/company_context.py`;
  `factories/runnable_factory.py` holds `RunnableFactory` as `factories/runnable.py`, and
  `factories/sqlite/sqlite_relay_factory.py` holds `SqliteRelayFactory` as `factories/sqlite/sqlite_relay.py`.
  [D600](d600-one-layout-for-the-api-layer.md) shortens the first two again, to `exception_handlers/run.py` and `middlewares/company.py`.
- **The application factory**: `api/app_factory.py` becomes `api/app.py`, still holding `AppFactory`, and every image
  serves `uvicorn --factory <service_pkg>.api.app:AppFactory.create`.
- **The rest of D579 holds**: class names keep their suffix, an entity whose own name ends in the word keeps it (listed
  by path in `tests/conventions/helpers.py`), the structural names stay (`<model>_exceptions.py`, `<domain>_errors.py`,
  `enums.py`, `__init__.py`, `conftest.py`, `helpers.py`), and a test file follows its renamed source
  (`test_budget.py`).

## Decided by

The owner, on 4 December 2026, during phase P1, choosing every kind suffix, to be applied by
[T1.47](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-47) together with
[D582](d582-folders-grouped-by-domain.md) and [D583](d583-hyphens-not-underscores-in-values-and-file-names.md), so that
one ticket renames the files once. The owner also chose that T1.47 runs before the later `devops` tickets (T1.26 to
T1.31, T1.35), which are planned again on its layout.

## Consequences

- **T1.47 renames** the files of `backend/devops`, `backend/platform`, `backend/models` and `backend/shared`, their
  tests and every import, the uvicorn command of the `devops` and `platform` Dockerfiles and their image tests, and the
  documents and READMEs that name a renamed file.
- **A test of `tests/conventions/`** fails on a file name that ends in one of the ten words outside the listed
  exceptions, and on a router file not named after its folder's entity, and passes on the repository. `AGENT.md`'s
  Layout, File shape and Rules a test enforces say the rule and give the new uvicorn command.
- **The paths of the HTTP API do not change**: only module names change, so the OpenAPI document of `devops` is the
  same.
- **The later `devops` tickets wait for T1.47** in the ticket graph, so that their new files are born with the names and
  folders of D582, D583 and D584 and nothing is moved twice.
- **The harness keeps its own naming** (`.claude/`, `.github/`), as under D579.
- Rules out: `budgets_router.py`, `run_problem_handler.py` and `app_factory.py` as file names.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - Two kinds of one entity that would drop to the same name in one folder are told apart by what each file is about:
    `api/app_factory.py` becomes `api/app.py` (`AppFactory`) and `api/app_lifespan.py` becomes `api/lifespan.py`
    (`AppLifespan`). The plan lists every such pair, and the owner approves it with the plan (TKT-3).
  - A file of `tests/` named after a stand-in kind (`stand_in_handler.py`, `stand_in_runnable_factory.py`) follows the
    same rule (`stand_in.py`, `stand_in_runnable.py`).
  - The front ends keep the naming of [D580](d580-one-folder-per-entity.md): D584 is about Python files.

## Related

- [D579 Product file names name the entity, not the layer](d579-product-file-names-name-the-entity-not-the-layer.md):
  the rule D584 extends.
- [D582 Folders grouped by domain in the service, storage and models layers](d582-folders-grouped-by-domain.md) and
  [D583 Hyphens, not underscores, in values and file names](d583-hyphens-not-underscores-in-values-and-file-names.md):
  applied by the same ticket.
- [D580 One folder per entity, in the back end and the front ends](d580-one-folder-per-entity.md)
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D583 Hyphens, not underscores, in values and file names](d583-hyphens-not-underscores-in-values-and-file-names.md) · ⬆️ [Up](README.md) · ➡️ [D585 Every endpoint follows the FastAPI standard, and a router class lives in `api/v1/routers/`](d585-endpoints-follow-the-fastapi-standard.md)
