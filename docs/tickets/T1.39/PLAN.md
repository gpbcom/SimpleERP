# PLAN: T1.39 The entities library and its rules

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [One abstract generic base per layer](../../technical/architecture/repository-layout.md#the-layout)
- [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [🏗️ Back end](../../technical/architecture/backend.md)
<!-- /ticket:specs -->

## Summary

T1.39 builds the shared library erp-entities (abstract generic async BaseRepository and BaseService in PEP 695 syntax), NoPayload and SEOperationNotSupportedError in erp_models, the 405 problem+json handler in erp_context, and two new conventions rules in tests/conventions/: the entity layer rules (entities/) and the shared-name rule scoped to one layer (shared_names/). tests/conventions/ already holds 5 of 5 files, so both rules get their own sub-folders. Wave 1 is five test-writer tasks. Wave 2 builds the erp_models pieces and the two conventions scanners. Wave 3 builds the erp-entities package (with uv.lock and the COPY line in the devops Dockerfile) and the erp_context handler. Wave 4 is the documents: AGENT.md and the READMEs with their graphs for backend/shared/entities, backend/models and backend/shared/context. No task touches a file T1.19 holds. The container READMEs (backend/, backend/shared/) and importers.yaml go to no task: `ticket_tree.py integrate` redraws them (TKT-29).

## Assumptions

- The roadmap row names no use case, business rule, entity or flow: D576 and the design pages are the sources, and the acceptance criteria cite D576 only.
- Until T1.37 merges, the services are in backend/<service>/; the ticket's paths follow the roadmap row.
- .github/dependabot.yml changes only if it lists the libraries one by one, as the roadmap row says.
- The layer rules skip the packages of the transition list of tests/conventions/ (D576), so platform and devops do not fail before T1.40 and T1.43.
- The ticket touches no screen and no budget of docs/specs/05-non-functional/: none is given by the roadmap row or the specifications.
- Not run: check_ticket.py (no shell tool was available), so the ticket is unchecked.
- D576 gives `SEOperationNotSupportedError` no code. It takes `CODE = "OPERATION-NOT-SUPPORTED-01"`, with an entry of the same name in `backend/models/conf/catalogs/error_codes.yaml` (keys `errors.operation_not_supported_01.title`, `.why` and `.action`), following the pattern of the existing codes.
- erp-models is still on the transition list, and its exceptions are grouped only with T1.41. So the error keeps one class per file, `erp_models/exceptions/errors/se_operation_not_supported_error.py`, re-exported by `exceptions/errors/__init__.py` and `exceptions/__init__.py`. That is the path TICKET.md names.
- The 405 handler builds its body from the D122 error catalogue of erp_models (`ErrorCatalog.resolve`), not from the refusal catalogue of erp_context, which keeps access refusals. An unknown code propagates after an ERROR log. Registering the handler in a service's app factory is left to T1.40 and T1.43, since no open service is converted in this ticket.
- `BaseService.list` returns `CursorPage[ResourceT]` and takes only the query: the cursor and the page size travel inside the entity's `QueryT`. D576 names `CursorPage` but no signature.
- Both bases provide a private sync helper `_not_supported(operation) -> NoReturn` that logs at ERROR and raises `SEOperationNotSupportedError`, so that each entity refuses an operation the same way. Their constructors take only an optional logger.
- The type parameters are named `RecordT`/`ResourceT`, `KeyT` (bound `collections.abc.Hashable`), `CreateT`, `ChangeT` and `QueryT`, after `CursorPage[ItemT]`. D576 fixes their meaning, not their names.
- A base counts as found when the entity class subclasses `BaseService`/`BaseRepository` imported from `erp_entities` or from a module of the service's own package. Where the closed `devops` service puts its copies is left to T1.40.
- The entity layer rules check only the micro-services of either layout that are not in `LAYOUT_PENDING`, never `backend/shared/`. The shared-name rule checks every package not in `LAYOUT_PENDING`, grouping classes by the first folder under the package. Both sit in new sub-folders (`tests/conventions/entities/`, `tests/conventions/shared_names/`) because `tests/conventions/` is at 5 of 5 files, and `helpers.py` does not change.
- The conventions scanners are test infrastructure in `tests/conventions/` and are given to the `implementer` agent, apart from the test-writer tasks that test them.
- TICKET.md lists the README of `backend/shared/`, but under TKT-29 it is a container README that `ticket_tree.py integrate` redraws, so no task owns it. The same holds for `backend/README.md` and `backend/models/importers.yaml`.
- `.github/dependabot.yml` lists the Docker folders by glob and no library one by one, so it does not change. The root `pyproject.toml` already takes `backend/shared/*` as members. `backend/platform/Dockerfile` copies `backend/shared/` whole. Only `backend/devops/Dockerfile` gains a COPY line.
- The devops README is not updated: in its folder only the Dockerfile gains one COPY line, and no code changes.
- The erp-entities test helper classes use plain `str` records rather than Pydantic models, because no Pydantic model may be defined outside the models library.
- AGENT.md is written by a doc-writer task, the only agent kind for root documents. `CLAUDE.md` and `docs/specs/` are not touched.
- `docs/technical/architecture/backend.md` and `repository-layout.md` already describe erp-entities as D576 sets it, so no task changes them. `docs/technical/delivery/ci-cd-and-stages.md` is held by T1.19 and is not needed.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05) | 5 of 5 |
| 2 | [K06](#k06), [K07](#k07), [K08](#k08) | 3 of 3 |
| 3 | [K09](#k09), [K10](#k10), [K11](#k11) | 3 of 3 |
| 4 | [K12](#k12), [K13](#k13), [K14](#k14) | 3 of 3 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of NoPayload and SEOperationNotSupportedError in erp_models | 🧪 test-writer | none | [K06](#k06) |
| 1 | [K02](#k02) Tests of BaseRepository and BaseService of erp-entities | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K03](#k03) Tests of the 405 problem+json handler of erp_context | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K04](#k04) Tests of the entity layer rules of tests/conventions | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K05](#k05) Tests of the shared-name rule scoped to one layer | 🧪 test-writer | none | [K08](#k08) |
| 2 | [K06](#k06) NoPayload, SEOperationNotSupportedError and its error code in erp_models | 🐍 implementer | [K01](#k01) | [K09](#k09), [K10](#k10), [K11](#k11) |
| 2 | [K07](#k07) The entity layer rules in tests/conventions/entities/ | 🐍 implementer | [K04](#k04) | [K12](#k12) |
| 2 | [K08](#k08) The shared-name rule in tests/conventions/shared_names/ | 🐍 implementer | [K05](#k05) | [K12](#k12) |
| 3 | [K09](#k09) The 405 problem+json handler of SEOperationNotSupportedError in erp_context | 🐍 implementer | [K03](#k03), [K06](#k06) | [K12](#k12), [K14](#k14) |
| 3 | [K10](#k10) README of backend/models and its graph | 📝 doc-writer | [K06](#k06) | none |
| 3 | [K11](#k11) The erp-entities library: BaseRepository, BaseService, workspace member and lock | 🐍 implementer | [K02](#k02), [K06](#k06) | [K12](#k12), [K13](#k13) |
| 4 | [K12](#k12) AGENT.md: the rules of the service and storage layers and their bases | 📝 doc-writer | [K07](#k07), [K08](#k08), [K11](#k11), [K09](#k09) | none |
| 4 | [K13](#k13) README of backend/shared/entities and its graph | 📝 doc-writer | [K11](#k11) | none |
| 4 | [K14](#k14) README of backend/shared/context and its graph | 📝 doc-writer | [K09](#k09) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of NoPayload and SEOperationNotSupportedError in erp_models"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of BaseRepository and BaseService of erp-entities"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the 405 problem+json handler of erp_context"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the entity layer rules of tests/conventions"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of the shared-name rule scoped to one layer"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K06["K06 · 🐍 implementer<br/>NoPayload, SEOperationNotSupportedError and its error code in erp_models"]:::implementer
    K07["K07 · 🐍 implementer<br/>The entity layer rules in tests/conventions/entities/"]:::implementer
    K08["K08 · 🐍 implementer<br/>The shared-name rule in tests/conventions/shared_names/"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K09["K09 · 🐍 implementer<br/>The 405 problem+json handler of SEOperationNotSupportedError in erp_context"]:::implementer
    K10["K10 · 📝 doc-writer<br/>README of backend/models and its graph"]:::doc_writer
    K11["K11 · 🐍 implementer<br/>The erp-entities library: BaseRepository, BaseService, workspace member and lock"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K12["K12 · 📝 doc-writer<br/>AGENT.md: the rules of the service and storage layers and their bases"]:::doc_writer
    K13["K13 · 📝 doc-writer<br/>README of backend/shared/entities and its graph"]:::doc_writer
    K14["K14 · 📝 doc-writer<br/>README of backend/shared/context and its graph"]:::doc_writer
  end
  K01 --> K06
  K04 --> K07
  K05 --> K08
  K03 --> K09
  K06 --> K09
  K06 --> K10
  K02 --> K11
  K06 --> K11
  K07 --> K12
  K08 --> K12
  K11 --> K12
  K09 --> K12
  K11 --> K13
  K09 --> K14
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of NoPayload and SEOperationNotSupportedError in erp_models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/base/test_no_payload.py`
- `backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/models/tests/base/test_no_payload.py backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py` reports no error but the imports of the not-yet-written `erp_models.base.no_payload` and `erp_models.exceptions.errors`.

**Brief:**

Write the tests for the two new shared contracts of D576 in erp_models: `NoPayload`, the empty frozen model that stands for a payload or a query an entity never takes, and `SEOperationNotSupportedError`, the error an entity raises for an operation it does not support. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (Choice: Models library, One abstract generic base per layer), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Back end](docs/technical/architecture/backend.md), [Repository layout](docs/technical/architecture/repository-layout.md).

- `backend/models/tests/base/test_no_payload.py`, class `TestNoPayload`. NoPayload has no field, so the usual model tests reduce to these: it builds with no argument; `model_dump() == {}`; `NoPayload.model_validate({}) == NoPayload()`; an unknown key raises `pydantic.ValidationError` (extra forbidden); it is frozen and hashable (two instances are equal and have the same hash); a round trip through `model_dump_json` / `model_validate_json` gives an equal instance; it subclasses `FrozenErpModel`.
- `backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py`, class `TestSEOperationNotSupportedError`. It subclasses `SEError`. Its `CODE` is `OPERATION-NOT-SUPPORTED-01` and matches `ErrorCatalog.CODE_PATTERN`. It keeps its message. It imports from `erp_models.exceptions.errors` and from `erp_models.exceptions`. The committed catalogue `backend/models/conf/catalogs/error_codes.yaml`, loaded with `ErrorCatalog.load(path)` and the path built from `Path(__file__).resolve().parents[...]`, resolves `SEOperationNotSupportedError.CODE` to an entry whose `reference` equals the code.

Follow AGENT.md, Tests: one `Test<Subject>` class per file, test names written as sentences, no `__init__.py`, no mocks, `pytest.mark.parametrize` for cases of one behaviour. Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4). The only expected error is an import of the pinned modules, which do not exist yet: report it.

Interface (the tests and the code meet on it): Module backend/models/src/erp_models/base/no_payload.py
  class NoPayload(FrozenErpModel)   # FrozenErpModel from erp_models.base.frozen_erp_model
    - no field; model_config inherited from FrozenErpModel (extra="forbid", frozen=True)
    - NoPayload() builds; NoPayload(x=1) raises pydantic.ValidationError; model_dump() == {}; instances are equal and hashable
  (imported by its full path: from erp_models.base.no_payload import NoPayload; erp_models/base/__init__.py stays empty)

Module backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py
  class SEOperationNotSupportedError(SEError)   # SEError from erp_models.exceptions.se_error
    CODE: ClassVar[str] = "OPERATION-NOT-SUPPORTED-01"
    constructor inherited: SEOperationNotSupportedError(message: str)
  Package backend/models/src/erp_models/exceptions/errors/__init__.py: __all__ = ["SEOperationNotSupportedError"]
  Package backend/models/src/erp_models/exceptions/__init__.py also re-exports it: __all__ = ["SEError", "SEException", "SEInvalidModelException", "SEOperationNotSupportedError"]

Catalogue backend/models/conf/catalogs/error_codes.yaml gains the code
  OPERATION-NOT-SUPPORTED-01:
    title: errors.operation_not_supported_01.title
    why: errors.operation_not_supported_01.why
    action: errors.operation_not_supported_01.action
    reference: OPERATION-NOT-SUPPORTED-01
  so ErrorCatalog.load(path).resolve(SEOperationNotSupportedError.CODE) returns that ErrorCodeEntry (ErrorCatalog from erp_models.errors.catalogs.error_catalog).

### <a id="k02"></a>K02: Tests of BaseRepository and BaseService of erp-entities

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/tests/test_package.py`
- `backend/shared/entities/tests/storage/test_base.py`
- `backend/shared/entities/tests/storage/note.py`
- `backend/shared/entities/tests/service/test_base.py`
- `backend/shared/entities/tests/service/note.py`
- `backend/shared/entities/tests/service/settings.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/entities/tests` reports no error but the imports of the not-yet-written `erp_entities` package (and of `erp_models.base.no_payload` / `erp_models.exceptions.errors` if K06 is not integrated yet).

**Brief:**

Write the tests of the new shared library `erp-entities` (`backend/shared/entities/`, import `erp_entities`). It holds the abstract, generic, async bases every `<Entity>Repository` and `<Entity>Service` subclass. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One abstract generic base per layer), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) (AGPL boundary: the library is AGPL-3.0-only), [Repository layout](docs/technical/architecture/repository-layout.md), [Back end](docs/technical/architecture/backend.md). These tests cover acceptance criteria 1 and 3 of TICKET.md.

Helper classes, each in its own file (AGENT.md, Tests: a helper class gets its own file). Their records are plain `str`, not Pydantic models, since no Pydantic model may be defined outside the models library:
- `tests/storage/note_repository.py`: `NoteRepository(BaseRepository[str, int, str, str, NoPayload])`, an in-memory dict of notes. `create`, `read`, `update` and `list` work. `delete` is unsupported and calls `self._not_supported("delete")`.
- `tests/service/note_service.py`: `NoteService(BaseService[str, int, str, str, NoPayload])`, in memory, whose `list` returns a `CursorPage[str]` of every note in order. `delete` is unsupported and calls `self._not_supported("delete")`.
- `tests/service/settings_service.py`: `SettingsService(BaseService[str, None, NoPayload, str, NoPayload])`, a single resource that answers `get(None)`. `create`, `delete` and `list` are unsupported.

Tests:
- `tests/storage/test_base_repository.py`, class `TestBaseRepository`:
  - BaseRepository cannot be instantiated (TypeError), and neither can a subclass that leaves one of the five methods abstract.
  - The five operations of NoteRepository work, and `read` of a missing key returns None.
  - `list` returns every matching record in order.
  - An unsupported operation logs at ERROR (caplog) and raises `SEOperationNotSupportedError` (`pytest.raises`).
  - The type parameters are `[p.__name__ for p in BaseRepository.__type_params__] == ["RecordT", "KeyT", "CreateT", "ChangeT", "QueryT"]`, and the bound of `KeyT` is `collections.abc.Hashable`.
  - The five methods are coroutine functions (`inspect.iscoroutinefunction`).
  - The logger defaults to one of the module and takes a given one.
- `tests/service/test_base_service.py`, class `TestBaseService`: the same set for BaseService and NoteService (`get` instead of `read`, `list` returning a `CursorPage`), plus `SettingsService.get(None)` returning the resource, and each of its unsupported operations raising `SEOperationNotSupportedError` after an ERROR log.
- `tests/test_package.py`, class `TestPackage`: it reads `backend/shared/entities/pyproject.toml` with `tomllib` and checks that the project name is `erp-entities`, the licence `AGPL-3.0-only`, and the dependencies exactly `["erp-models"]` (acceptance criterion 1).

Async tests need no marker. Use no mocks. Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4). The only expected error is an import of `erp_entities`, which does not exist yet: report it.

Interface (the tests and the code meet on it): Package erp-entities, folder backend/shared/entities/: pyproject.toml with name "erp-entities", license "AGPL-3.0-only", requires-python ">=3.13,&lt;3.14", dependencies exactly ["erp-models"], [tool.uv.sources] erp-models = { workspace = true }, uv_build backend with module-name "erp_entities", [tool.pytest.ini_options] pythonpath = ["."], asyncio_mode = "auto" (same shape as backend/shared/context/pyproject.toml).

Module backend/shared/entities/src/erp_entities/storage/base.py
  class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)   # Hashable from collections.abc, ABC/abstractmethod from abc
    def __init__(self, logger: Optional[Logger] = None) -> None        # self.logger = logger if logger else getLogger(__name__)
    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR (operation and type(self).__name__), then raises SEOperationNotSupportedError
    @abstractmethod async def create(self, payload: CreateT) -> RecordT
    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]   # every matching record, in order

Module backend/shared/entities/src/erp_entities/service/base.py
  class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)
    def __init__(self, logger: Optional[Logger] = None) -> None
    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR, then raises SEOperationNotSupportedError
    @abstractmethod async def create(self, payload: CreateT) -> ResourceT
    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]   # None is answered 404 by the router; a single resource answers get(None)
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]   # CursorPage from erp_models.paging.cursor_pages.cursor_page

Prerequisite contracts used (from task K06):
  erp_models.base.no_payload.NoPayload(FrozenErpModel)
  erp_models.exceptions.errors.SEOperationNotSupportedError(SEError), CODE = "OPERATION-NOT-SUPPORTED-01"

Packages backend/shared/entities/src/erp_entities/__init__.py, storage/__init__.py and service/__init__.py are empty: import the bases by their full path.

### <a id="k03"></a>K03: Tests of the 405 problem+json handler of erp_context

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/shared/context/tests/api/operation_not_supported_handlers/test_operation_not_supported_handler.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/context/tests/api/operation_not_supported_handlers/test_operation_not_supported_handler.py` reports no error but the imports of the not-yet-written `erp_context.api.operation_not_supported_handlers.operation_not_supported_handler` and `erp_models.exceptions.errors`.

**Brief:**

Write the tests of `OperationNotSupportedHandler`, the global exception handler of erp_context that answers `SEOperationNotSupportedError` with 405 problem+json (acceptance criterion 3 of TICKET.md). Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) ("which a global problem+json handler answers 405; its route is not exposed"), [Back end](docs/technical/architecture/backend.md), [Repository layout](docs/technical/architecture/repository-layout.md).

`backend/shared/context/tests/api/operation_not_supported_handlers/test_operation_not_supported_handler.py`, class `TestOperationNotSupportedHandler`. Follow the style of `test_refusal_handler.py` in the same folder, and reuse the fixtures of that folder's conftest if it has any; this task owns no conftest. Build an in-memory `ErrorCatalog(codes={...})` that holds `SEOperationNotSupportedError.CODE`, a real `CompanyContextService(RequestContextStore())`, and the handler. Test that:
- the response is a `ProblemResponse` with status 405 and the problem+json media type;
- its body has `status == 405`, `code == SEOperationNotSupportedError.CODE`, and `title`, `detail`, `action` and `reference` taken from the catalogue entry (`title`, `why`, `action`, `reference`);
- `instance` is the request id when a `RequestContext` is bound, and None when none is;
- the error's message (put a secret-looking text in it) never appears in the body;
- an answer is logged at INFO (caplog);
- a catalogue without the code makes the call raise `SEErrorCatalogUnknownCode` (from `erp_models.errors.catalogs.exceptions`) after an ERROR log;
- end to end, a small FastAPI app with `app.add_exception_handler(SEOperationNotSupportedError, handler)` and a route that raises it answers 405 problem+json through `fastapi.testclient.TestClient` (httpx is a dev dependency of erp-context).

Use no mocks, and write the async tests without a marker. Prove the file loads with `uv run --all-packages pytest --collect-only -q <file>` (TKT-4). The expected errors are the imports of the new handler and of `erp_models.exceptions.errors`: report them.

Interface (the tests and the code meet on it): Module backend/shared/context/src/erp_context/api/operation_not_supported_handlers/operation_not_supported_handler.py
  class OperationNotSupportedHandler
    STATUS: ClassVar[int] = 405
    def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None
        # ErrorCatalog from erp_models.errors.catalogs.error_catalog; CompanyContextService from erp_context.service.company_contexts.company_context
    async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse
        # Request from starlette.requests; SEOperationNotSupportedError from erp_models.exceptions.errors; ProblemResponse from erp_context.api.problems.problem
        - entry = catalog.resolve(error.CODE)
        - problem = Problem(title=entry.title, status=STATUS, detail=entry.why, code=error.CODE, action=entry.action, reference=entry.reference, instance=&lt;request_id of context.peek(), or None>)   # Problem from erp_models.schema.responses.problems.problem
        - returns ProblemResponse.of(problem); logs at INFO that it answered an unsupported operation with its code
        - the error's message never reaches the body
        - a code missing from the catalogue: logs at ERROR, and SEErrorCatalogUnknownCode (erp_models.errors.catalogs.exceptions) propagates
  Registered by a service with app.add_exception_handler(SEOperationNotSupportedError, handler).

Prerequisite contracts used: erp_models.exceptions.errors.SEOperationNotSupportedError(SEError) with CODE = "OPERATION-NOT-SUPPORTED-01" (task K06); ErrorCatalog(codes: Dict[str, ErrorCodeEntry]).resolve(code: str) -> ErrorCodeEntry with fields title, why, action, reference; CompanyContextService(store: RequestContextStore, logger=None).bind(context: RequestContext) / peek() -> Optional[RequestContext]; RequestContext(user: UserContext, request_id: str); ProblemResponse.of(problem: Problem) -> ProblemResponse.

### <a id="k04"></a>K04: Tests of the entity layer rules of tests/conventions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entities/test_entity_layer_scanner.py`
- `tests/conventions/entities/test_entity_layers.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/entities` reports no error but the import of the not-yet-written `tests.conventions.entities.entity_layer_scanner`.

**Brief:**

Write the tests of the new conventions rules for a micro-service's `service/` and `storage/` layers (acceptance criteria 2 and 4 of TICKET.md). `tests/conventions/` already holds 5 of 5 Python files, so the rules get the new sub-folder `tests/conventions/entities/`. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One service and one repository per entity, strict; One abstract generic base per layer; Consequences: the transition list), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) (the closed service's own copies of the bases), [Repository layout](docs/technical/architecture/repository-layout.md).

- `tests/conventions/entities/test_entity_layer_scanner.py`, class `TestEntityLayerScanner`. Write small trees in `tmp_path` with a `write(root, files)` method of the class, as `tests/conventions/layouts/test_new_layout_services.py` does. The conforming fixture is a service `backend/sales/` with a `Dockerfile`, a `pyproject.toml` named `sales`, `src/erp_sales/{api,service,storage}/__init__.py`, `service/customer/customer_service.py` holding `class CustomerService(BaseService[...])` with `from erp_entities.service.base import BaseService`, `storage/customer/customer_repository.py` holding `class CustomerRepository(BaseRepository[...])` with only the five public methods, and files under `service/exceptions/`, `service/factories/imports/`, `service/jobs/` and `storage/customer/exceptions/`. Test that:
  - the conforming service passes all four rules, from the folders alone, with no list of names (criterion 4);
  - each broken fixture fails its rule exactly once, with an offender starting with the posix path of the file relative to the root (parametrize): a helper file `service/customer/customer_validator.py`, a helper file `service/pricing.py`, a helper file `storage/customer/customer_cache.py`, a second class in `customer_service.py`, a misnamed class `ClientService` in `customer_service.py`, an empty entity file, a service off `BaseService`, a repository off `BaseRepository`, a base imported from a foreign package, and a repository with an extra public method `find_by_name`;
  - a base imported from the service's own package (`from erp_sales.service.base_service import BaseService`, the closed service's copies of D388) is accepted;
  - private methods of a repository are accepted;
  - a service of the old layout `backend/<name>/` is checked too;
  - a broken service whose `pyproject.toml` name is in `LAYOUT_PENDING` (such as `platform`) is skipped;
  - `backend/shared/` libraries are not checked.
- `tests/conventions/entities/test_entity_layers.py`, class `TestEntityLayers`: each of the four rules returns `[]` on `tests.conventions.helpers.ROOT`.

Tests need no docstrings or import comments, and there are no `__init__.py` files. Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4). The expected error is the import of `tests.conventions.entities.entity_layer_scanner`: report it.

Interface (the tests and the code meet on it): Module tests/conventions/entities/entity_layer_scanner.py
  class EntityLayerScanner
    SERVICE_LAYER: ClassVar[str] = "service"
    STORAGE_LAYER: ClassVar[str] = "storage"
    SERVICE_BASE: ClassVar[str] = "BaseService"
    REPOSITORY_BASE: ClassVar[str] = "BaseRepository"
    BASES_PACKAGE: ClassVar[str] = "erp_entities"
    SERVICE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions", "factories", "jobs"})
    STORAGE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions"})
    REPOSITORY_METHODS: ClassVar[FrozenSet[str]] = frozenset({"create", "read", "update", "delete", "list"})
    def __init__(self, root: Path) -> None
    def stray_layer_files(self) -> List[str]
    def stray_entity_classes(self) -> List[str]
    def classes_off_their_base(self) -> List[str]
    def repositories_with_other_public_methods(self) -> List[str]

Scope: every service of tests.conventions.helpers.service_folders(root) (both layouts) for which tests.conventions.helpers.layout_pending(folder) is False; in it, every package folder src/&lt;pkg>/ and its layers &lt;pkg>/service/ and &lt;pkg>/storage/. backend/shared/, backend/models/, plugins/ and sdk/ are never checked. __init__.py and conftest.py are ignored everywhere.

Rules:
  - stray_layer_files: a .py file of service/ other than service/&lt;entity>/&lt;entity>_service.py, or anything under service/exceptions/, service/factories/, service/jobs/ or service/&lt;entity>/exceptions/; and a .py file of storage/ other than storage/&lt;entity>/&lt;entity>_repository.py, or anything under storage/exceptions/ or storage/&lt;entity>/exceptions/. &lt;entity> is a snake-case folder name. One offender per file.
  - stray_entity_classes: in each &lt;entity>_service.py (or &lt;entity>_repository.py), every top-level class but the one named &lt;Entity>Service (or &lt;Entity>Repository), &lt;Entity> being the PascalCase of the folder name (purchase_order -> PurchaseOrderService); and a file without that class. One offender per class or per file.
  - classes_off_their_base: an &lt;Entity>Service whose bases hold no BaseService (written BaseService, BaseService[...] or a.b.BaseService), or whose file does not import BaseService from a module of erp_entities or of the service's own package &lt;pkg>; the same for &lt;Entity>Repository and BaseRepository. One offender per class.
  - repositories_with_other_public_methods: in an &lt;Entity>Repository, each def or async def whose name does not start with "_" and is not in REPOSITORY_METHODS. One offender per method.

Offender text: starts with the file's path relative to root, in posix form ("backend/sales/src/erp_sales/service/pricing.py" or "backend/sales/src/erp_sales/storage/customer/customer_repository.py:12 ..."), then a short reason. Each method returns its offenders sorted.

Plan change approved by the person on 2026-11-29 (TKT-11): `tests/conventions/helpers.py` now holds `ENTITY_LAYERS_PENDING` (every package of `LAYOUT_PENDING`, and `devops` until T1.40 converts its services and repositories). The entity-layer rule of `tests/conventions/entities/` skips the packages of `ENTITY_LAYERS_PENDING`, not of `LAYOUT_PENDING`. Do not edit `tests/conventions/helpers.py`: the coordinator wrote that list.

### <a id="k05"></a>K05: Tests of the shared-name rule scoped to one layer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `tests/conventions/shared_names/test_shared_name_scanner.py`
- `tests/conventions/shared_names/test_shared_names.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/shared_names` reports no error but the import of the not-yet-written `tests.conventions.shared_names.shared_name_scanner`.

**Brief:**

Write the tests of the rule "classes of one layer that share a public method name share a base class" in its D576 form: scoped to one layer, with private methods free to repeat. `tests/conventions/` already holds 5 of 5 Python files, so the rule gets the new sub-folder `tests/conventions/shared_names/`. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One abstract generic base per layer, last bullet; Consequences: the transition list), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Repository layout](docs/technical/architecture/repository-layout.md).

- `tests/conventions/shared_names/test_shared_name_scanner.py`, class `TestSharedNameScanner`. Write small trees in `tmp_path` with a `write` method, using a library `backend/shared/newlib/src/erp_newlib/` (pyproject name `erp-newlib`, not pending) and a service `backend/sales/` (Dockerfile, pyproject name `sales`). Test that:
  - two classes of `service/` that share the public method `refresh` with no common base give exactly one offender, which starts with the layer folder's posix path and names both classes and the method;
  - the same pair with a common base class gives none;
  - a subclass that overrides its base's method gives none;
  - a base reached through another class of the same package gives none;
  - `ABC` or `object` as the only common base still gives one;
  - the same name in two layers (a class of `service/` and one of `storage/`, as `BaseService` and `BaseRepository` share `create`) gives none;
  - repeated private and dunder methods (`_load`, `__call__`) give none;
  - methods decorated with `field_validator` or `model_validator` are ignored;
  - three classes sharing one name with no base give one offender per pair;
  - a package whose pyproject name is in `LAYOUT_PENDING` (such as `platform`) is skipped;
  - test files are not read.
- `tests/conventions/shared_names/test_shared_names.py`, class `TestSharedNames`: `SharedNameScanner(ROOT).unrelated_shared_names() == []` on `tests.conventions.helpers.ROOT`.

Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4). The expected error is the import of `tests.conventions.shared_names.shared_name_scanner`: report it.

Interface (the tests and the code meet on it): Module tests/conventions/shared_names/shared_name_scanner.py
  class SharedNameScanner
    NEUTRAL_BASES: ClassVar[FrozenSet[str]] = frozenset({"object", "ABC", "Generic", "Protocol"})
    VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"field_validator", "model_validator"})
    def __init__(self, root: Path) -> None
    def unrelated_shared_names(self) -> List[str]

Scope: every package folder of tests.conventions.helpers.package_folders(root) for which tests.conventions.helpers.layout_pending(folder) is False; only its src/&lt;pkg>/ files, never tests/.
Group (the layer): for a file at src/&lt;pkg>/&lt;parts...>, the first folder under &lt;pkg>/ when the file sits in a folder (api, service, storage, models, or any other top folder), else the package itself. Classes of different groups never clash.
Classes: the top-level ClassDef of each file of the group.
Public names of a class: the def and async def of its body whose name does not start with "_" and that carry no decorator named in VALIDATOR_DECORATORS (the decorator written as a Name, an Attribute or a Call of either).
Ancestors of a class: the names of its direct bases (Name.id, Attribute.attr, the value's name of a Subscript such as BaseService[...]) minus NEUTRAL_BASES, plus, for a base that is a class of the same package (by name), its own ancestors, transitively.
Related: two classes are related when one's name is among the other's ancestors, or when their ancestor sets intersect.
Offender: one per unordered pair of unrelated classes of one group and per public name they share, written f"{group}: {first} and {second} share {name} but no base class", where group is the posix path of the layer folder (or of the package folder) relative to root, and first &lt; second alphabetically. The list is returned sorted.

Plan change approved by the person on 2026-11-29 (TKT-11): the shared-names rule of `tests/conventions/shared_names/` skips the packages of `LAYOUT_PENDING` in `tests/conventions/helpers.py`, as the other new rules of D576 do, so that `devops` and `platform` are judged once T1.40 and T1.43 convert them and remove their names. Keep its fixtures failing on a breach in a package that is not on the list.

Plan change approved by the person on 2026-11-29 (TKT-11): `tests/conventions/helpers.py` now holds `ENTITY_LAYERS_PENDING` (every package of `LAYOUT_PENDING`, and `devops` until T1.40 converts its services and repositories). The shared-names rule of `tests/conventions/shared_names/` skips the packages of `ENTITY_LAYERS_PENDING`, not of `LAYOUT_PENDING`. Do not edit `tests/conventions/helpers.py`: the coordinator wrote that list.

### <a id="k06"></a>K06: NoPayload, SEOperationNotSupportedError and its error code in erp_models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K09](#k09), [K10](#k10), [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/base/no_payload.py`
- `backend/models/src/erp_models/exceptions/errors/__init__.py`
- `backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py`
- `backend/models/src/erp_models/exceptions/__init__.py`
- `backend/models/conf/catalogs/error_codes.yaml`

**Done when:** `uv run --package erp-models pytest backend/models/tests -n 2` passes (the tests of K01 included), `uv run mypy backend/models/src` and `uv run ruff check backend/models` pass, and `uv run pytest tests/conventions/exceptions tests/conventions/test_structure.py -n 2` passes.

**Brief:**

Add the two shared contracts D576 puts in erp_models, as the tests of K01 expect. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (Models library: `base/` holds `NoPayload`, `exceptions/errors/` the error families; One abstract generic base per layer: an unsupported operation raises `SEOperationNotSupportedError`, answered 405), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Back end](docs/technical/architecture/backend.md).

- `erp_models/base/no_payload.py`: `NoPayload(FrozenErpModel)`, with no field and a Google docstring that says it stands for a payload or a query an entity never takes. `base/__init__.py` stays empty.
- `erp_models/exceptions/errors/se_operation_not_supported_error.py`: `SEOperationNotSupportedError(SEError)`, whose `CODE` ClassVar is `OPERATION-NOT-SUPPORTED-01`. Docstring: `Raised when an entity is asked for an operation it does not support.`, with `CODE` under Attributes, and a Notes entry saying the problem+json handler of erp_context answers it 405. The file keeps one class: erp-models is still on the transition list, and grouped exception files come with T1.41.
- `erp_models/exceptions/errors/__init__.py` re-exports it through a sorted `__all__`. `erp_models/exceptions/__init__.py` re-exports it too, with `__all__` sorted. **Import `se_error` before the `errors` sub-package in that `__init__`**, so that importing `erp_models.exceptions.errors` cannot hit a circular import.
- `backend/models/conf/catalogs/error_codes.yaml`: add the entry of `OPERATION-NOT-SUPPORTED-01` with the keys of the interface. The catalogue holds keys only.

Follow AGENT.md (File shape, Imports, Docstrings, Exceptions, Pydantic models). Do not touch `backend/models/importers.yaml` or the README: other tasks own them.

Interface (the tests and the code meet on it): Module backend/models/src/erp_models/base/no_payload.py
  class NoPayload(FrozenErpModel)   # FrozenErpModel from erp_models.base.frozen_erp_model
    - no field; model_config inherited from FrozenErpModel (extra="forbid", frozen=True)
    - NoPayload() builds; NoPayload(x=1) raises pydantic.ValidationError; model_dump() == {}; instances are equal and hashable
  (imported by its full path: from erp_models.base.no_payload import NoPayload; erp_models/base/__init__.py stays empty)

Module backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py
  class SEOperationNotSupportedError(SEError)   # SEError from erp_models.exceptions.se_error
    CODE: ClassVar[str] = "OPERATION-NOT-SUPPORTED-01"
    constructor inherited: SEOperationNotSupportedError(message: str)
  Package backend/models/src/erp_models/exceptions/errors/__init__.py: __all__ = ["SEOperationNotSupportedError"]
  Package backend/models/src/erp_models/exceptions/__init__.py also re-exports it: __all__ = ["SEError", "SEException", "SEInvalidModelException", "SEOperationNotSupportedError"]

Catalogue backend/models/conf/catalogs/error_codes.yaml gains the code
  OPERATION-NOT-SUPPORTED-01:
    title: errors.operation_not_supported_01.title
    why: errors.operation_not_supported_01.why
    action: errors.operation_not_supported_01.action
    reference: OPERATION-NOT-SUPPORTED-01
  so ErrorCatalog.load(path).resolve(SEOperationNotSupportedError.CODE) returns that ErrorCodeEntry (ErrorCatalog from erp_models.errors.catalogs.error_catalog).

### <a id="k07"></a>K07: The entity layer rules in tests/conventions/entities/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entities/entity_layer_scanner.py`

**Done when:** `uv run pytest tests/conventions/entities -n 2` passes, and `uv run pytest tests/conventions -n 2` raises no new failure from this file (one class per file, folder limit, no nested function, no `|` union).

**Brief:**

Implement `EntityLayerScanner`, the conventions rules of a micro-service's `service/` and `storage/` layers, so that the tests of K04 pass (acceptance criteria 2 and 4). Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One service and one repository per entity, strict; One abstract generic base per layer; the transition list of the Consequences), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [Repository layout](docs/technical/architecture/repository-layout.md).

- Read the files with `ast`, as `tests/conventions/convention_scanner.py` and `tests/conventions/exceptions/exception_scanner.py` do.
- Find the services only through `service_folders` and `layout_pending` of `tests/conventions/helpers.py`, so that a new service needs no change to `tests/conventions/` (AGENT.md, Mono-repo). `platform` and `devops` stay skipped until T1.40 and T1.43 remove them from `LAYOUT_PENDING`.
- Keep every constant a `ClassVar` of the class.
- Do not change `tests/conventions/helpers.py`, `convention_scanner.py` or any other existing file.
- The file follows the shape of the other scanners of `tests/conventions/`: one class, the banners, sync methods before async ones, and a docstring for each rule saying what it refuses.

Interface (the tests and the code meet on it): Module tests/conventions/entities/entity_layer_scanner.py
  class EntityLayerScanner
    SERVICE_LAYER: ClassVar[str] = "service"
    STORAGE_LAYER: ClassVar[str] = "storage"
    SERVICE_BASE: ClassVar[str] = "BaseService"
    REPOSITORY_BASE: ClassVar[str] = "BaseRepository"
    BASES_PACKAGE: ClassVar[str] = "erp_entities"
    SERVICE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions", "factories", "jobs"})
    STORAGE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"exceptions"})
    REPOSITORY_METHODS: ClassVar[FrozenSet[str]] = frozenset({"create", "read", "update", "delete", "list"})
    def __init__(self, root: Path) -> None
    def stray_layer_files(self) -> List[str]
    def stray_entity_classes(self) -> List[str]
    def classes_off_their_base(self) -> List[str]
    def repositories_with_other_public_methods(self) -> List[str]

Scope: every service of tests.conventions.helpers.service_folders(root) (both layouts) for which tests.conventions.helpers.layout_pending(folder) is False; in it, every package folder src/&lt;pkg>/ and its layers &lt;pkg>/service/ and &lt;pkg>/storage/. backend/shared/, backend/models/, plugins/ and sdk/ are never checked. __init__.py and conftest.py are ignored everywhere.

Rules:
  - stray_layer_files: a .py file of service/ other than service/&lt;entity>/&lt;entity>_service.py, or anything under service/exceptions/, service/factories/, service/jobs/ or service/&lt;entity>/exceptions/; and a .py file of storage/ other than storage/&lt;entity>/&lt;entity>_repository.py, or anything under storage/exceptions/ or storage/&lt;entity>/exceptions/. &lt;entity> is a snake-case folder name. One offender per file.
  - stray_entity_classes: in each &lt;entity>_service.py (or &lt;entity>_repository.py), every top-level class but the one named &lt;Entity>Service (or &lt;Entity>Repository), &lt;Entity> being the PascalCase of the folder name (purchase_order -> PurchaseOrderService); and a file without that class. One offender per class or per file.
  - classes_off_their_base: an &lt;Entity>Service whose bases hold no BaseService (written BaseService, BaseService[...] or a.b.BaseService), or whose file does not import BaseService from a module of erp_entities or of the service's own package &lt;pkg>; the same for &lt;Entity>Repository and BaseRepository. One offender per class.
  - repositories_with_other_public_methods: in an &lt;Entity>Repository, each def or async def whose name does not start with "_" and is not in REPOSITORY_METHODS. One offender per method.

Offender text: starts with the file's path relative to root, in posix form ("backend/sales/src/erp_sales/service/pricing.py" or "backend/sales/src/erp_sales/storage/customer/customer_repository.py:12 ..."), then a short reason. Each method returns its offenders sorted.

### <a id="k08"></a>K08: The shared-name rule in tests/conventions/shared_names/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `tests/conventions/shared_names/shared_name_scanner.py`

**Done when:** `uv run pytest tests/conventions/shared_names -n 2` passes, and `uv run pytest tests/conventions -n 2` raises no new failure from this file.

**Brief:**

Implement `SharedNameScanner`, the rule "classes of one layer that share a public method name share a base class", scoped to one layer as D576 sets, so that the tests of K05 pass. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One abstract generic base per layer, last bullet; the transition list), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Repository layout](docs/technical/architecture/repository-layout.md).

- Read the files with `ast`, like the other scanners of `tests/conventions/`.
- Find the packages only through `package_folders` and `layout_pending` of `tests/conventions/helpers.py`, so that a new package needs no change to the tests.
- The packages still on `LAYOUT_PENDING` are skipped until their tickets convert them. On the repository today, that leaves erp-entities (whose `BaseRepository` and `BaseService` share `create`, `update`, `delete` and `list` across two layers, which this rule allows) and any non-pending plugin or SDK.
- Keep every constant a `ClassVar` of the class.
- Change no existing file of `tests/conventions/`.

Interface (the tests and the code meet on it): Module tests/conventions/shared_names/shared_name_scanner.py
  class SharedNameScanner
    NEUTRAL_BASES: ClassVar[FrozenSet[str]] = frozenset({"object", "ABC", "Generic", "Protocol"})
    VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({"field_validator", "model_validator"})
    def __init__(self, root: Path) -> None
    def unrelated_shared_names(self) -> List[str]

Scope: every package folder of tests.conventions.helpers.package_folders(root) for which tests.conventions.helpers.layout_pending(folder) is False; only its src/&lt;pkg>/ files, never tests/.
Group (the layer): for a file at src/&lt;pkg>/&lt;parts...>, the first folder under &lt;pkg>/ when the file sits in a folder (api, service, storage, models, or any other top folder), else the package itself. Classes of different groups never clash.
Classes: the top-level ClassDef of each file of the group.
Public names of a class: the def and async def of its body whose name does not start with "_" and that carry no decorator named in VALIDATOR_DECORATORS (the decorator written as a Name, an Attribute or a Call of either).
Ancestors of a class: the names of its direct bases (Name.id, Attribute.attr, the value's name of a Subscript such as BaseService[...]) minus NEUTRAL_BASES, plus, for a base that is a class of the same package (by name), its own ancestors, transitively.
Related: two classes are related when one's name is among the other's ancestors, or when their ancestor sets intersect.
Offender: one per unordered pair of unrelated classes of one group and per public name they share, written f"{group}: {first} and {second} share {name} but no base class", where group is the posix path of the layer folder (or of the package folder) relative to root, and first &lt; second alphabetically. The list is returned sorted.

### <a id="k09"></a>K09: The 405 problem+json handler of SEOperationNotSupportedError in erp_context

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K06](#k06) | [K12](#k12), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/shared/context/src/erp_context/api/operation_not_supported_handlers/operation_not_supported_handler.py`

**Done when:** `uv run --package erp-context pytest backend/shared/context/tests -n 2` passes (the tests of K03 included), and `uv run mypy backend/shared/context/src` and `uv run ruff check backend/shared/context` pass.

**Brief:**

Implement `OperationNotSupportedHandler` in `erp_context` (`backend/shared/context/`): the global problem+json handler that answers `SEOperationNotSupportedError` with 405, so that the tests of K03 pass (acceptance criterion 3). Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (an unsupported operation raises `SEOperationNotSupportedError`, which a global problem+json handler answers 405), [Back end](docs/technical/architecture/backend.md), [Repository layout](docs/technical/architecture/repository-layout.md).

- Model it on `refusal_handler.py` and `problem_builder.py` in the same folder.
- **The body is filled from the error catalogue of erp_models only** (`ErrorCatalog.resolve(error.CODE)`): never the error's message, so that no secret reaches the caller.
- The status is the `STATUS` ClassVar.
- Log at INFO when it answers. Log at ERROR before an unknown code's `SEErrorCatalogUnknownCode` propagates; catch that type only.
- A Google docstring with Attributes and Notes says how a service registers it (`app.add_exception_handler(SEOperationNotSupportedError, handler)`).
- The folder then holds 4 Python files.
- Registering the handler in a service's app factory is left to the tickets that convert the services (T1.40, T1.43). Do not touch the README: K14 owns it.

Interface (the tests and the code meet on it): Module backend/shared/context/src/erp_context/api/operation_not_supported_handlers/operation_not_supported_handler.py
  class OperationNotSupportedHandler
    STATUS: ClassVar[int] = 405
    def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None
        # ErrorCatalog from erp_models.errors.catalogs.error_catalog; CompanyContextService from erp_context.service.company_contexts.company_context
    async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse
        # Request from starlette.requests; SEOperationNotSupportedError from erp_models.exceptions.errors; ProblemResponse from erp_context.api.problems.problem
        - entry = catalog.resolve(error.CODE)
        - problem = Problem(title=entry.title, status=STATUS, detail=entry.why, code=error.CODE, action=entry.action, reference=entry.reference, instance=&lt;request_id of context.peek(), or None>)   # Problem from erp_models.schema.responses.problems.problem
        - returns ProblemResponse.of(problem); logs at INFO that it answered an unsupported operation with its code
        - the error's message never reaches the body
        - a code missing from the catalogue: logs at ERROR, and SEErrorCatalogUnknownCode (erp_models.errors.catalogs.exceptions) propagates
  Registered by a service with app.add_exception_handler(SEOperationNotSupportedError, handler).

Prerequisite contracts used: erp_models.exceptions.errors.SEOperationNotSupportedError(SEError) with CODE = "OPERATION-NOT-SUPPORTED-01" (task K06); ErrorCatalog(codes: Dict[str, ErrorCodeEntry]).resolve(code: str) -> ErrorCodeEntry with fields title, why, action, reference; CompanyContextService(store: RequestContextStore, logger=None).bind(context: RequestContext) / peek() -> Optional[RequestContext]; RequestContext(user: UserContext, request_id: str); ProblemResponse.of(problem: Problem) -> ProblemResponse.

### <a id="k10"></a>K10: README of backend/models and its graph

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K06](#k06) | none |

**Files** (only this task may change them in its wave):

- `backend/models/README.md`
- `backend/models/.graphify/graph.svg`
- `backend/models/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.

**Brief:**

Update the README of `backend/models/` (erp_models) for what this ticket adds, and redraw its graph (TKT-29, the `readme` skill). Add:
- `NoPayload` in `base/`;
- `SEOperationNotSupportedError` in `exceptions/errors/`, with its code `OPERATION-NOT-SUPPORTED-01` in `conf/catalogs/error_codes.yaml`, and why a company needs it: an operation an entity does not offer is refused plainly with 405, never half-done.

Put each in How it works, Business logic (linking [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) and the Structure tree, one comment per entry. Keep the shape of the root README. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Repository layout](docs/technical/architecture/repository-layout.md). Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. Do not touch `backend/models/importers.yaml` or the container READMEs (`backend/README.md`): `ticket_tree.py integrate` redraws them.

### <a id="k11"></a>K11: The erp-entities library: BaseRepository, BaseService, workspace member and lock

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K02](#k02), [K06](#k06) | [K12](#k12), [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/pyproject.toml`
- `backend/shared/entities/src/erp_entities/__init__.py`
- `backend/shared/entities/src/erp_entities/storage/__init__.py`
- `backend/shared/entities/src/erp_entities/storage/base.py`
- `backend/shared/entities/src/erp_entities/service/__init__.py`
- `backend/shared/entities/src/erp_entities/service/base.py`
- `uv.lock`
- `backend/devops/Dockerfile`

**Done when:** `uv run --package erp-entities pytest backend/shared/entities/tests -n 2` passes; `uv run mypy backend/shared/entities/src` and `uv run ruff check backend/shared/entities` pass; `uv lock --check` passes; `docker build -f backend/devops/Dockerfile .` and `docker build -f backend/platform/Dockerfile .` both build (or, without Docker, the COPY line is present and the lock check passes); `uv run pytest tests/conventions/test_structure.py tests/conventions/test_layers.py -n 2` passes.

**Brief:**

Create the shared library `erp-entities` (`backend/shared/entities/`, import `erp_entities`, AGPL-3.0-only, depending on `erp-models` only) with its two abstract, generic, async bases, so that the tests of K02 pass (acceptance criteria 1, 3 and 5). Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One abstract generic base per layer: PEP 695 syntax, no module-level `TypeVar`, the five operations, `SEOperationNotSupportedError`, `get(None)`, `NoPayload`, a repository's `list` in order and the service's `CursorPage`), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [Repository layout](docs/technical/architecture/repository-layout.md), [Back end](docs/technical/architecture/backend.md).

- `pyproject.toml` takes the shape of `backend/shared/context/pyproject.toml`: no FastAPI and no direct pydantic dependency, only `erp-models`, and no console script. The root `pyproject.toml` already takes `backend/shared/*` as workspace members, so it does not change.
- `storage/base_repository.py` holds `BaseRepository` and `service/base_service.py` holds `BaseService`, each with:
  - a Google docstring with its type parameters described under Notes;
  - the five abstract async methods, each with Args, Returns and Raises (`SEOperationNotSupportedError` when the entity does not support it);
  - the sync helper `_not_supported` under "Internal Helpers Methods", which logs at ERROR with lazy arguments and raises `SEOperationNotSupportedError` with a two-sentence message (use the `exception-and-log-messages` skill), keeping no secret.
  The abstract methods go under "Publicly Exposed Methods", after any sync public method. The `__init__.py` files are empty.
- Run `uv lock` so that `uv.lock` holds the new member, then `uv lock --check`.
- `backend/devops/Dockerfile` lists every workspace member's `pyproject.toml`, because uv checks the lock against each one: add `COPY backend/shared/entities/pyproject.toml backend/shared/entities/` in its sorted place. `backend/platform/Dockerfile` already copies `backend/shared/` whole, and `.github/dependabot.yml` lists folders by glob, so neither changes.
- Do not write the README: K13 owns it.

Interface (the tests and the code meet on it): Package erp-entities, folder backend/shared/entities/: pyproject.toml with name "erp-entities", license "AGPL-3.0-only", requires-python ">=3.13,&lt;3.14", dependencies exactly ["erp-models"], [tool.uv.sources] erp-models = { workspace = true }, uv_build backend with module-name "erp_entities", [tool.pytest.ini_options] pythonpath = ["."], asyncio_mode = "auto" (same shape as backend/shared/context/pyproject.toml).

Module backend/shared/entities/src/erp_entities/storage/base.py
  class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)   # Hashable from collections.abc, ABC/abstractmethod from abc
    def __init__(self, logger: Optional[Logger] = None) -> None        # self.logger = logger if logger else getLogger(__name__)
    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR (operation and type(self).__name__), then raises SEOperationNotSupportedError
    @abstractmethod async def create(self, payload: CreateT) -> RecordT
    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]   # every matching record, in order

Module backend/shared/entities/src/erp_entities/service/base.py
  class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)
    def __init__(self, logger: Optional[Logger] = None) -> None
    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR, then raises SEOperationNotSupportedError
    @abstractmethod async def create(self, payload: CreateT) -> ResourceT
    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]   # None is answered 404 by the router; a single resource answers get(None)
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]   # CursorPage from erp_models.paging.cursor_pages.cursor_page

Prerequisite contracts used (from task K06):
  erp_models.base.no_payload.NoPayload(FrozenErpModel)
  erp_models.exceptions.errors.SEOperationNotSupportedError(SEError), CODE = "OPERATION-NOT-SUPPORTED-01"

Packages backend/shared/entities/src/erp_entities/__init__.py, storage/__init__.py and service/__init__.py are empty: import the bases by their full path.

### <a id="k12"></a>K12: AGENT.md: the rules of the service and storage layers and their bases

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K07](#k07), [K08](#k08), [K11](#k11), [K09](#k09) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`

**Done when:** AGENT.md names the entity layer rules, the two bases with their five methods, `SEOperationNotSupportedError` answered 405, `get(None)`, `NoPayload` and the shared-name rule scoped to one layer, each under its section; `uv run pytest tests/layout/test_repository_paths.py` passes (when the file exists) and every path AGENT.md names exists.

**Brief:**

Bring `AGENT.md` to the rules of the service and storage layers that this ticket enforces, as [Consequences of D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) assigns them to T1.39. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [Repository layout](docs/technical/architecture/repository-layout.md), [Back end](docs/technical/architecture/backend.md).

Write, in the house style (plain British English, no em dashes, short bullets):
- **Layout:** the rows of `service/` and `storage/` say one `service/<entity>/<entity>_service.py` with its `<Entity>Service` per entity (beside `exceptions/`, `factories/` and `jobs/`), and one `storage/<entity>/<entity>_repository.py` with its `<Entity>Repository` per entity with stored data (beside `exceptions/`). Helpers are private methods, and there is no collaborator class.
- **A new paragraph on the bases:** `BaseService` and `BaseRepository` of `erp-entities` (`erp_entities.service.base`, `erp_entities.storage.base`), abstract, generic in PEP 695 syntax, and async. Cover:
  - the five methods of each;
  - an unsupported operation logs at ERROR and raises `SEOperationNotSupportedError` (`erp_models.exceptions.errors`), which `OperationNotSupportedHandler` of `erp_context` answers 405 problem+json;
  - `get` answering `None` as 404, and `get(None)` for a single resource;
  - `NoPayload` (`erp_models.base.no_payload`);
  - a repository has no other public method;
  - a business command is a named public method of the service, listed in its docstring's Notes;
  - the closed `devops` service keeps its own copies of the bases.
- **Mono-repo:** the `backend/shared/<lib>/` row lists the entities library.
- **File shape:** "Classes that share a method name share a base class" is scoped to one layer, and private methods may repeat.
- **Rules a test enforces:** new bullets for the entity layer rules (`tests/conventions/entities/`) and the shared-name rule (`tests/conventions/shared_names/`), saying that they skip the packages of the transition list `LAYOUT_PENDING` of `tests/conventions/helpers.py` until their tickets convert them.

State only what D576 and the code of this ticket state (TKT-8). Do not touch `CLAUDE.md` (T1.44) or anything under `docs/specs/`.

### <a id="k13"></a>K13: README of backend/shared/entities and its graph

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K11](#k11) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/README.md`
- `backend/shared/entities/.graphify/graph.svg`
- `backend/shared/entities/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/entities` prints nothing.

**Brief:**

Write the README of the new library `backend/shared/entities/` (`erp-entities`) in the shape of the root README, following the `readme` skill and its template (TKT-29).
- **Header:** centred title, badges for what it really uses (Python 3.13, uv, pytest, AGPL-3.0), a pitch, and a status callout (built by T1.39; the services adopt it in T1.40 and T1.43).
- **Sections, in order:** Table of contents, Overview, Business logic, How it works, Code graph, Structure, Usage, Testing, Related documentation.
- **How it works:** a Mermaid diagram of an api router calling an `<Entity>Service` on `BaseService`, which calls an `<Entity>Repository` on `BaseRepository`, and of an unsupported operation going to `SEOperationNotSupportedError` and then to the 405 handler of `erp_context`. Explain step by step, each step linked to its file: the type parameters, the five methods of each base, `_not_supported`, `get(None)`, `NoPayload`, and `list` with its order and `CursorPage`.
- **Business logic:** every entity is called the same way, and an unsupported operation is refused plainly. Link [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), and [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) for the closed service's own copies.
- **Usage:** a short example of a subclass.

Other sources: [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Repository layout](docs/technical/architecture/repository-layout.md), [Back end](docs/technical/architecture/backend.md). Draw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/entities`. Do not touch `backend/shared/README.md`, a container README that `ticket_tree.py integrate` redraws.

### <a id="k14"></a>K14: README of backend/shared/context and its graph

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K09](#k09) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/context/README.md`
- `backend/shared/context/.graphify/graph.svg`
- `backend/shared/context/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/context` prints nothing.

**Brief:**

Update the README of `backend/shared/context/` (erp_context) for the new `OperationNotSupportedHandler` (`src/erp_context/api/problems/operation_not_supported_handler.py`), and redraw its graph (TKT-29, the `readme` skill). Cover:
- How it works: one step, linked to the file, saying that it answers `SEOperationNotSupportedError` with 405 problem+json from the error catalogue of erp_models (code `OPERATION-NOT-SUPPORTED-01`), and how a service registers it. Add it to the Mermaid diagram if the diagram shows the problem handlers.
- Business logic: a refused operation is answered plainly and never quotes the error. Link [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).
- Structure and Usage: one entry each.

Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), [Back end](docs/technical/architecture/backend.md), [Repository layout](docs/technical/architecture/repository-layout.md). Redraw with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/context`. Do not touch `backend/shared/README.md`, a container README.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of NoPayload and SEOperationNotSupportedError in erp_models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/base/test_no_payload.py",
      "backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py"
    ],
    "brief": "Write the tests for the two new shared contracts of D576 in erp_models: `NoPayload`, the empty frozen model that stands for a payload or a query an entity never takes, and `SEOperationNotSupportedError`, the error an entity raises for an operation it does not support. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (Choice: Models library, One abstract generic base per layer), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Back end](docs/technical/architecture/backend.md), [Repository layout](docs/technical/architecture/repository-layout.md).\n\n- `backend/models/tests/base/test_no_payload.py`, class `TestNoPayload`. NoPayload has no field, so the usual model tests reduce to these: it builds with no argument; `model_dump() == {}`; `NoPayload.model_validate({}) == NoPayload()`; an unknown key raises `pydantic.ValidationError` (extra forbidden); it is frozen and hashable (two instances are equal and have the same hash); a round trip through `model_dump_json` / `model_validate_json` gives an equal instance; it subclasses `FrozenErpModel`.\n- `backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py`, class `TestSEOperationNotSupportedError`. It subclasses `SEError`. Its `CODE` is `OPERATION-NOT-SUPPORTED-01` and matches `ErrorCatalog.CODE_PATTERN`. It keeps its message. It imports from `erp_models.exceptions.errors` and from `erp_models.exceptions`. The committed catalogue `backend/models/conf/catalogs/error_codes.yaml`, loaded with `ErrorCatalog.load(path)` and the path built from `Path(__file__).resolve().parents[...]`, resolves `SEOperationNotSupportedError.CODE` to an entry whose `reference` equals the code.\n\nFollow AGENT.md, Tests: one `Test<Subject>` class per file, test names written as sentences, no `__init__.py`, no mocks, `pytest.mark.parametrize` for cases of one behaviour. Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4). The only expected error is an import of the pinned modules, which do not exist yet: report it.\n\nInterface (the tests and the code meet on it): Module backend/models/src/erp_models/base/no_payload.py\n  class NoPayload(FrozenErpModel)   # FrozenErpModel from erp_models.base.frozen_erp_model\n    - no field; model_config inherited from FrozenErpModel (extra=\"forbid\", frozen=True)\n    - NoPayload() builds; NoPayload(x=1) raises pydantic.ValidationError; model_dump() == {}; instances are equal and hashable\n  (imported by its full path: from erp_models.base.no_payload import NoPayload; erp_models/base/__init__.py stays empty)\n\nModule backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py\n  class SEOperationNotSupportedError(SEError)   # SEError from erp_models.exceptions.se_error\n    CODE: ClassVar[str] = \"OPERATION-NOT-SUPPORTED-01\"\n    constructor inherited: SEOperationNotSupportedError(message: str)\n  Package backend/models/src/erp_models/exceptions/errors/__init__.py: __all__ = [\"SEOperationNotSupportedError\"]\n  Package backend/models/src/erp_models/exceptions/__init__.py also re-exports it: __all__ = [\"SEError\", \"SEException\", \"SEInvalidModelException\", \"SEOperationNotSupportedError\"]\n\nCatalogue backend/models/conf/catalogs/error_codes.yaml gains the code\n  OPERATION-NOT-SUPPORTED-01:\n    title: errors.operation_not_supported_01.title\n    why: errors.operation_not_supported_01.why\n    action: errors.operation_not_supported_01.action\n    reference: OPERATION-NOT-SUPPORTED-01\n  so ErrorCatalog.load(path).resolve(SEOperationNotSupportedError.CODE) returns that ErrorCodeEntry (ErrorCatalog from erp_models.errors.catalogs.error_catalog).",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/models/tests/base/test_no_payload.py backend/models/tests/exceptions/errors/test_se_operation_not_supported_error.py` reports no error but the imports of the not-yet-written `erp_models.base.no_payload` and `erp_models.exceptions.errors`.",
    "interface": "Module backend/models/src/erp_models/base/no_payload.py\n  class NoPayload(FrozenErpModel)   # FrozenErpModel from erp_models.base.frozen_erp_model\n    - no field; model_config inherited from FrozenErpModel (extra=\"forbid\", frozen=True)\n    - NoPayload() builds; NoPayload(x=1) raises pydantic.ValidationError; model_dump() == {}; instances are equal and hashable\n  (imported by its full path: from erp_models.base.no_payload import NoPayload; erp_models/base/__init__.py stays empty)\n\nModule backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py\n  class SEOperationNotSupportedError(SEError)   # SEError from erp_models.exceptions.se_error\n    CODE: ClassVar[str] = \"OPERATION-NOT-SUPPORTED-01\"\n    constructor inherited: SEOperationNotSupportedError(message: str)\n  Package backend/models/src/erp_models/exceptions/errors/__init__.py: __all__ = [\"SEOperationNotSupportedError\"]\n  Package backend/models/src/erp_models/exceptions/__init__.py also re-exports it: __all__ = [\"SEError\", \"SEException\", \"SEInvalidModelException\", \"SEOperationNotSupportedError\"]\n\nCatalogue backend/models/conf/catalogs/error_codes.yaml gains the code\n  OPERATION-NOT-SUPPORTED-01:\n    title: errors.operation_not_supported_01.title\n    why: errors.operation_not_supported_01.why\n    action: errors.operation_not_supported_01.action\n    reference: OPERATION-NOT-SUPPORTED-01\n  so ErrorCatalog.load(path).resolve(SEOperationNotSupportedError.CODE) returns that ErrorCodeEntry (ErrorCatalog from erp_models.errors.catalogs.error_catalog).",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of BaseRepository and BaseService of erp-entities",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/entities/tests/test_package.py",
      "backend/shared/entities/tests/storage/test_base.py",
      "backend/shared/entities/tests/storage/note.py",
      "backend/shared/entities/tests/service/test_base.py",
      "backend/shared/entities/tests/service/note.py",
      "backend/shared/entities/tests/service/settings.py"
    ],
    "brief": "Write the tests of the new shared library `erp-entities` (`backend/shared/entities/`, import `erp_entities`). It holds the abstract, generic, async bases every `<Entity>Repository` and `<Entity>Service` subclass. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One abstract generic base per layer), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) (AGPL boundary: the library is AGPL-3.0-only), [Repository layout](docs/technical/architecture/repository-layout.md), [Back end](docs/technical/architecture/backend.md). These tests cover acceptance criteria 1 and 3 of TICKET.md.\n\nHelper classes, each in its own file (AGENT.md, Tests: a helper class gets its own file). Their records are plain `str`, not Pydantic models, since no Pydantic model may be defined outside the models library:\n- `tests/storage/note_repository.py`: `NoteRepository(BaseRepository[str, int, str, str, NoPayload])`, an in-memory dict of notes. `create`, `read`, `update` and `list` work. `delete` is unsupported and calls `self._not_supported(\"delete\")`.\n- `tests/service/note_service.py`: `NoteService(BaseService[str, int, str, str, NoPayload])`, in memory, whose `list` returns a `CursorPage[str]` of every note in order. `delete` is unsupported and calls `self._not_supported(\"delete\")`.\n- `tests/service/settings_service.py`: `SettingsService(BaseService[str, None, NoPayload, str, NoPayload])`, a single resource that answers `get(None)`. `create`, `delete` and `list` are unsupported.\n\nTests:\n- `tests/storage/test_base_repository.py`, class `TestBaseRepository`:\n  - BaseRepository cannot be instantiated (TypeError), and neither can a subclass that leaves one of the five methods abstract.\n  - The five operations of NoteRepository work, and `read` of a missing key returns None.\n  - `list` returns every matching record in order.\n  - An unsupported operation logs at ERROR (caplog) and raises `SEOperationNotSupportedError` (`pytest.raises`).\n  - The type parameters are `[p.__name__ for p in BaseRepository.__type_params__] == [\"RecordT\", \"KeyT\", \"CreateT\", \"ChangeT\", \"QueryT\"]`, and the bound of `KeyT` is `collections.abc.Hashable`.\n  - The five methods are coroutine functions (`inspect.iscoroutinefunction`).\n  - The logger defaults to one of the module and takes a given one.\n- `tests/service/test_base_service.py`, class `TestBaseService`: the same set for BaseService and NoteService (`get` instead of `read`, `list` returning a `CursorPage`), plus `SettingsService.get(None)` returning the resource, and each of its unsupported operations raising `SEOperationNotSupportedError` after an ERROR log.\n- `tests/test_package.py`, class `TestPackage`: it reads `backend/shared/entities/pyproject.toml` with `tomllib` and checks that the project name is `erp-entities`, the licence `AGPL-3.0-only`, and the dependencies exactly `[\"erp-models\"]` (acceptance criterion 1).\n\nAsync tests need no marker. Use no mocks. Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4). The only expected error is an import of `erp_entities`, which does not exist yet: report it.\n\nInterface (the tests and the code meet on it): Package erp-entities, folder backend/shared/entities/: pyproject.toml with name \"erp-entities\", license \"AGPL-3.0-only\", requires-python \">=3.13,<3.14\", dependencies exactly [\"erp-models\"], [tool.uv.sources] erp-models = { workspace = true }, uv_build backend with module-name \"erp_entities\", [tool.pytest.ini_options] pythonpath = [\".\"], asyncio_mode = \"auto\" (same shape as backend/shared/context/pyproject.toml).\n\nModule backend/shared/entities/src/erp_entities/storage/base.py\n  class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)   # Hashable from collections.abc, ABC/abstractmethod from abc\n    def __init__(self, logger: Optional[Logger] = None) -> None        # self.logger = logger if logger else getLogger(__name__)\n    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR (operation and type(self).__name__), then raises SEOperationNotSupportedError\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]   # every matching record, in order\n\nModule backend/shared/entities/src/erp_entities/service/base.py\n  class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR, then raises SEOperationNotSupportedError\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]   # None is answered 404 by the router; a single resource answers get(None)\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]   # CursorPage from erp_models.paging.cursor_pages.cursor_page\n\nPrerequisite contracts used (from task K06):\n  erp_models.base.no_payload.NoPayload(FrozenErpModel)\n  erp_models.exceptions.errors.SEOperationNotSupportedError(SEError), CODE = \"OPERATION-NOT-SUPPORTED-01\"\n\nPackages backend/shared/entities/src/erp_entities/__init__.py, storage/__init__.py and service/__init__.py are empty: import the bases by their full path.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/entities/tests` reports no error but the imports of the not-yet-written `erp_entities` package (and of `erp_models.base.no_payload` / `erp_models.exceptions.errors` if K06 is not integrated yet).",
    "interface": "Package erp-entities, folder backend/shared/entities/: pyproject.toml with name \"erp-entities\", license \"AGPL-3.0-only\", requires-python \">=3.13,<3.14\", dependencies exactly [\"erp-models\"], [tool.uv.sources] erp-models = { workspace = true }, uv_build backend with module-name \"erp_entities\", [tool.pytest.ini_options] pythonpath = [\".\"], asyncio_mode = \"auto\" (same shape as backend/shared/context/pyproject.toml).\n\nModule backend/shared/entities/src/erp_entities/storage/base.py\n  class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)   # Hashable from collections.abc, ABC/abstractmethod from abc\n    def __init__(self, logger: Optional[Logger] = None) -> None        # self.logger = logger if logger else getLogger(__name__)\n    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR (operation and type(self).__name__), then raises SEOperationNotSupportedError\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]   # every matching record, in order\n\nModule backend/shared/entities/src/erp_entities/service/base.py\n  class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR, then raises SEOperationNotSupportedError\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]   # None is answered 404 by the router; a single resource answers get(None)\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]   # CursorPage from erp_models.paging.cursor_pages.cursor_page\n\nPrerequisite contracts used (from task K06):\n  erp_models.base.no_payload.NoPayload(FrozenErpModel)\n  erp_models.exceptions.errors.SEOperationNotSupportedError(SEError), CODE = \"OPERATION-NOT-SUPPORTED-01\"\n\nPackages backend/shared/entities/src/erp_entities/__init__.py, storage/__init__.py and service/__init__.py are empty: import the bases by their full path.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the 405 problem+json handler of erp_context",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/context/tests/api/operation_not_supported_handlers/test_operation_not_supported_handler.py"
    ],
    "brief": "Write the tests of `OperationNotSupportedHandler`, the global exception handler of erp_context that answers `SEOperationNotSupportedError` with 405 problem+json (acceptance criterion 3 of TICKET.md). Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (\"which a global problem+json handler answers 405; its route is not exposed\"), [Back end](docs/technical/architecture/backend.md), [Repository layout](docs/technical/architecture/repository-layout.md).\n\n`backend/shared/context/tests/api/operation_not_supported_handlers/test_operation_not_supported_handler.py`, class `TestOperationNotSupportedHandler`. Follow the style of `test_refusal_handler.py` in the same folder, and reuse the fixtures of that folder's conftest if it has any; this task owns no conftest. Build an in-memory `ErrorCatalog(codes={...})` that holds `SEOperationNotSupportedError.CODE`, a real `CompanyContextService(RequestContextStore())`, and the handler. Test that:\n- the response is a `ProblemResponse` with status 405 and the problem+json media type;\n- its body has `status == 405`, `code == SEOperationNotSupportedError.CODE`, and `title`, `detail`, `action` and `reference` taken from the catalogue entry (`title`, `why`, `action`, `reference`);\n- `instance` is the request id when a `RequestContext` is bound, and None when none is;\n- the error's message (put a secret-looking text in it) never appears in the body;\n- an answer is logged at INFO (caplog);\n- a catalogue without the code makes the call raise `SEErrorCatalogUnknownCode` (from `erp_models.errors.catalogs.exceptions`) after an ERROR log;\n- end to end, a small FastAPI app with `app.add_exception_handler(SEOperationNotSupportedError, handler)` and a route that raises it answers 405 problem+json through `fastapi.testclient.TestClient` (httpx is a dev dependency of erp-context).\n\nUse no mocks, and write the async tests without a marker. Prove the file loads with `uv run --all-packages pytest --collect-only -q <file>` (TKT-4). The expected errors are the imports of the new handler and of `erp_models.exceptions.errors`: report them.\n\nInterface (the tests and the code meet on it): Module backend/shared/context/src/erp_context/api/operation_not_supported_handlers/operation_not_supported_handler.py\n  class OperationNotSupportedHandler\n    STATUS: ClassVar[int] = 405\n    def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None\n        # ErrorCatalog from erp_models.errors.catalogs.error_catalog; CompanyContextService from erp_context.service.company_contexts.company_context\n    async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n        # Request from starlette.requests; SEOperationNotSupportedError from erp_models.exceptions.errors; ProblemResponse from erp_context.api.problems.problem\n        - entry = catalog.resolve(error.CODE)\n        - problem = Problem(title=entry.title, status=STATUS, detail=entry.why, code=error.CODE, action=entry.action, reference=entry.reference, instance=<request_id of context.peek(), or None>)   # Problem from erp_models.schema.responses.problems.problem\n        - returns ProblemResponse.of(problem); logs at INFO that it answered an unsupported operation with its code\n        - the error's message never reaches the body\n        - a code missing from the catalogue: logs at ERROR, and SEErrorCatalogUnknownCode (erp_models.errors.catalogs.exceptions) propagates\n  Registered by a service with app.add_exception_handler(SEOperationNotSupportedError, handler).\n\nPrerequisite contracts used: erp_models.exceptions.errors.SEOperationNotSupportedError(SEError) with CODE = \"OPERATION-NOT-SUPPORTED-01\" (task K06); ErrorCatalog(codes: Dict[str, ErrorCodeEntry]).resolve(code: str) -> ErrorCodeEntry with fields title, why, action, reference; CompanyContextService(store: RequestContextStore, logger=None).bind(context: RequestContext) / peek() -> Optional[RequestContext]; RequestContext(user: UserContext, request_id: str); ProblemResponse.of(problem: Problem) -> ProblemResponse.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/context/tests/api/operation_not_supported_handlers/test_operation_not_supported_handler.py` reports no error but the imports of the not-yet-written `erp_context.api.operation_not_supported_handlers.operation_not_supported_handler` and `erp_models.exceptions.errors`.",
    "interface": "Module backend/shared/context/src/erp_context/api/operation_not_supported_handlers/operation_not_supported_handler.py\n  class OperationNotSupportedHandler\n    STATUS: ClassVar[int] = 405\n    def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None\n        # ErrorCatalog from erp_models.errors.catalogs.error_catalog; CompanyContextService from erp_context.service.company_contexts.company_context\n    async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n        # Request from starlette.requests; SEOperationNotSupportedError from erp_models.exceptions.errors; ProblemResponse from erp_context.api.problems.problem\n        - entry = catalog.resolve(error.CODE)\n        - problem = Problem(title=entry.title, status=STATUS, detail=entry.why, code=error.CODE, action=entry.action, reference=entry.reference, instance=<request_id of context.peek(), or None>)   # Problem from erp_models.schema.responses.problems.problem\n        - returns ProblemResponse.of(problem); logs at INFO that it answered an unsupported operation with its code\n        - the error's message never reaches the body\n        - a code missing from the catalogue: logs at ERROR, and SEErrorCatalogUnknownCode (erp_models.errors.catalogs.exceptions) propagates\n  Registered by a service with app.add_exception_handler(SEOperationNotSupportedError, handler).\n\nPrerequisite contracts used: erp_models.exceptions.errors.SEOperationNotSupportedError(SEError) with CODE = \"OPERATION-NOT-SUPPORTED-01\" (task K06); ErrorCatalog(codes: Dict[str, ErrorCodeEntry]).resolve(code: str) -> ErrorCodeEntry with fields title, why, action, reference; CompanyContextService(store: RequestContextStore, logger=None).bind(context: RequestContext) / peek() -> Optional[RequestContext]; RequestContext(user: UserContext, request_id: str); ProblemResponse.of(problem: Problem) -> ProblemResponse.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the entity layer rules of tests/conventions",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/entities/test_entity_layer_scanner.py",
      "tests/conventions/entities/test_entity_layers.py"
    ],
    "brief": "Write the tests of the new conventions rules for a micro-service's `service/` and `storage/` layers (acceptance criteria 2 and 4 of TICKET.md). `tests/conventions/` already holds 5 of 5 Python files, so the rules get the new sub-folder `tests/conventions/entities/`. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One service and one repository per entity, strict; One abstract generic base per layer; Consequences: the transition list), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) (the closed service's own copies of the bases), [Repository layout](docs/technical/architecture/repository-layout.md).\n\n- `tests/conventions/entities/test_entity_layer_scanner.py`, class `TestEntityLayerScanner`. Write small trees in `tmp_path` with a `write(root, files)` method of the class, as `tests/conventions/layouts/test_new_layout_services.py` does. The conforming fixture is a service `backend/sales/` with a `Dockerfile`, a `pyproject.toml` named `sales`, `src/erp_sales/{api,service,storage}/__init__.py`, `service/customer/customer_service.py` holding `class CustomerService(BaseService[...])` with `from erp_entities.service.base import BaseService`, `storage/customer/customer_repository.py` holding `class CustomerRepository(BaseRepository[...])` with only the five public methods, and files under `service/exceptions/`, `service/factories/imports/`, `service/jobs/` and `storage/customer/exceptions/`. Test that:\n  - the conforming service passes all four rules, from the folders alone, with no list of names (criterion 4);\n  - each broken fixture fails its rule exactly once, with an offender starting with the posix path of the file relative to the root (parametrize): a helper file `service/customer/customer_validator.py`, a helper file `service/pricing.py`, a helper file `storage/customer/customer_cache.py`, a second class in `customer_service.py`, a misnamed class `ClientService` in `customer_service.py`, an empty entity file, a service off `BaseService`, a repository off `BaseRepository`, a base imported from a foreign package, and a repository with an extra public method `find_by_name`;\n  - a base imported from the service's own package (`from erp_sales.service.base_service import BaseService`, the closed service's copies of D388) is accepted;\n  - private methods of a repository are accepted;\n  - a service of the old layout `backend/<name>/` is checked too;\n  - a broken service whose `pyproject.toml` name is in `LAYOUT_PENDING` (such as `platform`) is skipped;\n  - `backend/shared/` libraries are not checked.\n- `tests/conventions/entities/test_entity_layers.py`, class `TestEntityLayers`: each of the four rules returns `[]` on `tests.conventions.helpers.ROOT`.\n\nTests need no docstrings or import comments, and there are no `__init__.py` files. Prove the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4). The expected error is the import of `tests.conventions.entities.entity_layer_scanner`: report it.\n\nInterface (the tests and the code meet on it): Module tests/conventions/entities/entity_layer_scanner.py\n  class EntityLayerScanner\n    SERVICE_LAYER: ClassVar[str] = \"service\"\n    STORAGE_LAYER: ClassVar[str] = \"storage\"\n    SERVICE_BASE: ClassVar[str] = \"BaseService\"\n    REPOSITORY_BASE: ClassVar[str] = \"BaseRepository\"\n    BASES_PACKAGE: ClassVar[str] = \"erp_entities\"\n    SERVICE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\", \"factories\", \"jobs\"})\n    STORAGE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\"})\n    REPOSITORY_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"create\", \"read\", \"update\", \"delete\", \"list\"})\n    def __init__(self, root: Path) -> None\n    def stray_layer_files(self) -> List[str]\n    def stray_entity_classes(self) -> List[str]\n    def classes_off_their_base(self) -> List[str]\n    def repositories_with_other_public_methods(self) -> List[str]\n\nScope: every service of tests.conventions.helpers.service_folders(root) (both layouts) for which tests.conventions.helpers.layout_pending(folder) is False; in it, every package folder src/<pkg>/ and its layers <pkg>/service/ and <pkg>/storage/. backend/shared/, backend/models/, plugins/ and sdk/ are never checked. __init__.py and conftest.py are ignored everywhere.\n\nRules:\n  - stray_layer_files: a .py file of service/ other than service/<entity>/<entity>_service.py, or anything under service/exceptions/, service/factories/, service/jobs/ or service/<entity>/exceptions/; and a .py file of storage/ other than storage/<entity>/<entity>_repository.py, or anything under storage/exceptions/ or storage/<entity>/exceptions/. <entity> is a snake-case folder name. One offender per file.\n  - stray_entity_classes: in each <entity>_service.py (or <entity>_repository.py), every top-level class but the one named <Entity>Service (or <Entity>Repository), <Entity> being the PascalCase of the folder name (purchase_order -> PurchaseOrderService); and a file without that class. One offender per class or per file.\n  - classes_off_their_base: an <Entity>Service whose bases hold no BaseService (written BaseService, BaseService[...] or a.b.BaseService), or whose file does not import BaseService from a module of erp_entities or of the service's own package <pkg>; the same for <Entity>Repository and BaseRepository. One offender per class.\n  - repositories_with_other_public_methods: in an <Entity>Repository, each def or async def whose name does not start with \"_\" and is not in REPOSITORY_METHODS. One offender per method.\n\nOffender text: starts with the file's path relative to root, in posix form (\"backend/sales/src/erp_sales/service/pricing.py\" or \"backend/sales/src/erp_sales/storage/customer/customer_repository.py:12 ...\"), then a short reason. Each method returns its offenders sorted.\n\nPlan change approved by the person on 2026-11-29 (TKT-11): `tests/conventions/helpers.py` now holds `ENTITY_LAYERS_PENDING` (every package of `LAYOUT_PENDING`, and `devops` until T1.40 converts its services and repositories). The entity-layer rule of `tests/conventions/entities/` skips the packages of `ENTITY_LAYERS_PENDING`, not of `LAYOUT_PENDING`. Do not edit `tests/conventions/helpers.py`: the coordinator wrote that list.",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/entities` reports no error but the import of the not-yet-written `tests.conventions.entities.entity_layer_scanner`.",
    "interface": "Module tests/conventions/entities/entity_layer_scanner.py\n  class EntityLayerScanner\n    SERVICE_LAYER: ClassVar[str] = \"service\"\n    STORAGE_LAYER: ClassVar[str] = \"storage\"\n    SERVICE_BASE: ClassVar[str] = \"BaseService\"\n    REPOSITORY_BASE: ClassVar[str] = \"BaseRepository\"\n    BASES_PACKAGE: ClassVar[str] = \"erp_entities\"\n    SERVICE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\", \"factories\", \"jobs\"})\n    STORAGE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\"})\n    REPOSITORY_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"create\", \"read\", \"update\", \"delete\", \"list\"})\n    def __init__(self, root: Path) -> None\n    def stray_layer_files(self) -> List[str]\n    def stray_entity_classes(self) -> List[str]\n    def classes_off_their_base(self) -> List[str]\n    def repositories_with_other_public_methods(self) -> List[str]\n\nScope: every service of tests.conventions.helpers.service_folders(root) (both layouts) for which tests.conventions.helpers.layout_pending(folder) is False; in it, every package folder src/<pkg>/ and its layers <pkg>/service/ and <pkg>/storage/. backend/shared/, backend/models/, plugins/ and sdk/ are never checked. __init__.py and conftest.py are ignored everywhere.\n\nRules:\n  - stray_layer_files: a .py file of service/ other than service/<entity>/<entity>_service.py, or anything under service/exceptions/, service/factories/, service/jobs/ or service/<entity>/exceptions/; and a .py file of storage/ other than storage/<entity>/<entity>_repository.py, or anything under storage/exceptions/ or storage/<entity>/exceptions/. <entity> is a snake-case folder name. One offender per file.\n  - stray_entity_classes: in each <entity>_service.py (or <entity>_repository.py), every top-level class but the one named <Entity>Service (or <Entity>Repository), <Entity> being the PascalCase of the folder name (purchase_order -> PurchaseOrderService); and a file without that class. One offender per class or per file.\n  - classes_off_their_base: an <Entity>Service whose bases hold no BaseService (written BaseService, BaseService[...] or a.b.BaseService), or whose file does not import BaseService from a module of erp_entities or of the service's own package <pkg>; the same for <Entity>Repository and BaseRepository. One offender per class.\n  - repositories_with_other_public_methods: in an <Entity>Repository, each def or async def whose name does not start with \"_\" and is not in REPOSITORY_METHODS. One offender per method.\n\nOffender text: starts with the file's path relative to root, in posix form (\"backend/sales/src/erp_sales/service/pricing.py\" or \"backend/sales/src/erp_sales/storage/customer/customer_repository.py:12 ...\"), then a short reason. Each method returns its offenders sorted.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of the shared-name rule scoped to one layer",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/shared_names/test_shared_name_scanner.py",
      "tests/conventions/shared_names/test_shared_names.py"
    ],
    "brief": "Write the tests of the rule \"classes of one layer that share a public method name share a base class\" in its D576 form: scoped to one layer, with private methods free to repeat. `tests/conventions/` already holds 5 of 5 Python files, so the rule gets the new sub-folder `tests/conventions/shared_names/`. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One abstract generic base per layer, last bullet; Consequences: the transition list), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Repository layout](docs/technical/architecture/repository-layout.md).\n\n- `tests/conventions/shared_names/test_shared_name_scanner.py`, class `TestSharedNameScanner`. Write small trees in `tmp_path` with a `write` method, using a library `backend/shared/newlib/src/erp_newlib/` (pyproject name `erp-newlib`, not pending) and a service `backend/sales/` (Dockerfile, pyproject name `sales`). Test that:\n  - two classes of `service/` that share the public method `refresh` with no common base give exactly one offender, which starts with the layer folder's posix path and names both classes and the method;\n  - the same pair with a common base class gives none;\n  - a subclass that overrides its base's method gives none;\n  - a base reached through another class of the same package gives none;\n  - `ABC` or `object` as the only common base still gives one;\n  - the same name in two layers (a class of `service/` and one of `storage/`, as `BaseService` and `BaseRepository` share `create`) gives none;\n  - repeated private and dunder methods (`_load`, `__call__`) give none;\n  - methods decorated with `field_validator` or `model_validator` are ignored;\n  - three classes sharing one name with no base give one offender per pair;\n  - a package whose pyproject name is in `LAYOUT_PENDING` (such as `platform`) is skipped;\n  - test files are not read.\n- `tests/conventions/shared_names/test_shared_names.py`, class `TestSharedNames`: `SharedNameScanner(ROOT).unrelated_shared_names() == []` on `tests.conventions.helpers.ROOT`.\n\nProve the files load with `uv run --all-packages pytest --collect-only -q <files>` (TKT-4). The expected error is the import of `tests.conventions.shared_names.shared_name_scanner`: report it.\n\nInterface (the tests and the code meet on it): Module tests/conventions/shared_names/shared_name_scanner.py\n  class SharedNameScanner\n    NEUTRAL_BASES: ClassVar[FrozenSet[str]] = frozenset({\"object\", \"ABC\", \"Generic\", \"Protocol\"})\n    VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"field_validator\", \"model_validator\"})\n    def __init__(self, root: Path) -> None\n    def unrelated_shared_names(self) -> List[str]\n\nScope: every package folder of tests.conventions.helpers.package_folders(root) for which tests.conventions.helpers.layout_pending(folder) is False; only its src/<pkg>/ files, never tests/.\nGroup (the layer): for a file at src/<pkg>/<parts...>, the first folder under <pkg>/ when the file sits in a folder (api, service, storage, models, or any other top folder), else the package itself. Classes of different groups never clash.\nClasses: the top-level ClassDef of each file of the group.\nPublic names of a class: the def and async def of its body whose name does not start with \"_\" and that carry no decorator named in VALIDATOR_DECORATORS (the decorator written as a Name, an Attribute or a Call of either).\nAncestors of a class: the names of its direct bases (Name.id, Attribute.attr, the value's name of a Subscript such as BaseService[...]) minus NEUTRAL_BASES, plus, for a base that is a class of the same package (by name), its own ancestors, transitively.\nRelated: two classes are related when one's name is among the other's ancestors, or when their ancestor sets intersect.\nOffender: one per unordered pair of unrelated classes of one group and per public name they share, written f\"{group}: {first} and {second} share {name} but no base class\", where group is the posix path of the layer folder (or of the package folder) relative to root, and first < second alphabetically. The list is returned sorted.\n\nPlan change approved by the person on 2026-11-29 (TKT-11): the shared-names rule of `tests/conventions/shared_names/` skips the packages of `LAYOUT_PENDING` in `tests/conventions/helpers.py`, as the other new rules of D576 do, so that `devops` and `platform` are judged once T1.40 and T1.43 convert them and remove their names. Keep its fixtures failing on a breach in a package that is not on the list.\n\nPlan change approved by the person on 2026-11-29 (TKT-11): `tests/conventions/helpers.py` now holds `ENTITY_LAYERS_PENDING` (every package of `LAYOUT_PENDING`, and `devops` until T1.40 converts its services and repositories). The shared-names rule of `tests/conventions/shared_names/` skips the packages of `ENTITY_LAYERS_PENDING`, not of `LAYOUT_PENDING`. Do not edit `tests/conventions/helpers.py`: the coordinator wrote that list.",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/shared_names` reports no error but the import of the not-yet-written `tests.conventions.shared_names.shared_name_scanner`.",
    "interface": "Module tests/conventions/shared_names/shared_name_scanner.py\n  class SharedNameScanner\n    NEUTRAL_BASES: ClassVar[FrozenSet[str]] = frozenset({\"object\", \"ABC\", \"Generic\", \"Protocol\"})\n    VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"field_validator\", \"model_validator\"})\n    def __init__(self, root: Path) -> None\n    def unrelated_shared_names(self) -> List[str]\n\nScope: every package folder of tests.conventions.helpers.package_folders(root) for which tests.conventions.helpers.layout_pending(folder) is False; only its src/<pkg>/ files, never tests/.\nGroup (the layer): for a file at src/<pkg>/<parts...>, the first folder under <pkg>/ when the file sits in a folder (api, service, storage, models, or any other top folder), else the package itself. Classes of different groups never clash.\nClasses: the top-level ClassDef of each file of the group.\nPublic names of a class: the def and async def of its body whose name does not start with \"_\" and that carry no decorator named in VALIDATOR_DECORATORS (the decorator written as a Name, an Attribute or a Call of either).\nAncestors of a class: the names of its direct bases (Name.id, Attribute.attr, the value's name of a Subscript such as BaseService[...]) minus NEUTRAL_BASES, plus, for a base that is a class of the same package (by name), its own ancestors, transitively.\nRelated: two classes are related when one's name is among the other's ancestors, or when their ancestor sets intersect.\nOffender: one per unordered pair of unrelated classes of one group and per public name they share, written f\"{group}: {first} and {second} share {name} but no base class\", where group is the posix path of the layer folder (or of the package folder) relative to root, and first < second alphabetically. The list is returned sorted.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "NoPayload, SEOperationNotSupportedError and its error code in erp_models",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/models/src/erp_models/base/no_payload.py",
      "backend/models/src/erp_models/exceptions/errors/__init__.py",
      "backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py",
      "backend/models/src/erp_models/exceptions/__init__.py",
      "backend/models/conf/catalogs/error_codes.yaml"
    ],
    "brief": "Add the two shared contracts D576 puts in erp_models, as the tests of K01 expect. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (Models library: `base/` holds `NoPayload`, `exceptions/errors/` the error families; One abstract generic base per layer: an unsupported operation raises `SEOperationNotSupportedError`, answered 405), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Back end](docs/technical/architecture/backend.md).\n\n- `erp_models/base/no_payload.py`: `NoPayload(FrozenErpModel)`, with no field and a Google docstring that says it stands for a payload or a query an entity never takes. `base/__init__.py` stays empty.\n- `erp_models/exceptions/errors/se_operation_not_supported_error.py`: `SEOperationNotSupportedError(SEError)`, whose `CODE` ClassVar is `OPERATION-NOT-SUPPORTED-01`. Docstring: `Raised when an entity is asked for an operation it does not support.`, with `CODE` under Attributes, and a Notes entry saying the problem+json handler of erp_context answers it 405. The file keeps one class: erp-models is still on the transition list, and grouped exception files come with T1.41.\n- `erp_models/exceptions/errors/__init__.py` re-exports it through a sorted `__all__`. `erp_models/exceptions/__init__.py` re-exports it too, with `__all__` sorted. **Import `se_error` before the `errors` sub-package in that `__init__`**, so that importing `erp_models.exceptions.errors` cannot hit a circular import.\n- `backend/models/conf/catalogs/error_codes.yaml`: add the entry of `OPERATION-NOT-SUPPORTED-01` with the keys of the interface. The catalogue holds keys only.\n\nFollow AGENT.md (File shape, Imports, Docstrings, Exceptions, Pydantic models). Do not touch `backend/models/importers.yaml` or the README: other tasks own them.\n\nInterface (the tests and the code meet on it): Module backend/models/src/erp_models/base/no_payload.py\n  class NoPayload(FrozenErpModel)   # FrozenErpModel from erp_models.base.frozen_erp_model\n    - no field; model_config inherited from FrozenErpModel (extra=\"forbid\", frozen=True)\n    - NoPayload() builds; NoPayload(x=1) raises pydantic.ValidationError; model_dump() == {}; instances are equal and hashable\n  (imported by its full path: from erp_models.base.no_payload import NoPayload; erp_models/base/__init__.py stays empty)\n\nModule backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py\n  class SEOperationNotSupportedError(SEError)   # SEError from erp_models.exceptions.se_error\n    CODE: ClassVar[str] = \"OPERATION-NOT-SUPPORTED-01\"\n    constructor inherited: SEOperationNotSupportedError(message: str)\n  Package backend/models/src/erp_models/exceptions/errors/__init__.py: __all__ = [\"SEOperationNotSupportedError\"]\n  Package backend/models/src/erp_models/exceptions/__init__.py also re-exports it: __all__ = [\"SEError\", \"SEException\", \"SEInvalidModelException\", \"SEOperationNotSupportedError\"]\n\nCatalogue backend/models/conf/catalogs/error_codes.yaml gains the code\n  OPERATION-NOT-SUPPORTED-01:\n    title: errors.operation_not_supported_01.title\n    why: errors.operation_not_supported_01.why\n    action: errors.operation_not_supported_01.action\n    reference: OPERATION-NOT-SUPPORTED-01\n  so ErrorCatalog.load(path).resolve(SEOperationNotSupportedError.CODE) returns that ErrorCodeEntry (ErrorCatalog from erp_models.errors.catalogs.error_catalog).",
    "done_when": "`uv run --package erp-models pytest backend/models/tests -n 2` passes (the tests of K01 included), `uv run mypy backend/models/src` and `uv run ruff check backend/models` pass, and `uv run pytest tests/conventions/exceptions tests/conventions/test_structure.py -n 2` passes.",
    "interface": "Module backend/models/src/erp_models/base/no_payload.py\n  class NoPayload(FrozenErpModel)   # FrozenErpModel from erp_models.base.frozen_erp_model\n    - no field; model_config inherited from FrozenErpModel (extra=\"forbid\", frozen=True)\n    - NoPayload() builds; NoPayload(x=1) raises pydantic.ValidationError; model_dump() == {}; instances are equal and hashable\n  (imported by its full path: from erp_models.base.no_payload import NoPayload; erp_models/base/__init__.py stays empty)\n\nModule backend/models/src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py\n  class SEOperationNotSupportedError(SEError)   # SEError from erp_models.exceptions.se_error\n    CODE: ClassVar[str] = \"OPERATION-NOT-SUPPORTED-01\"\n    constructor inherited: SEOperationNotSupportedError(message: str)\n  Package backend/models/src/erp_models/exceptions/errors/__init__.py: __all__ = [\"SEOperationNotSupportedError\"]\n  Package backend/models/src/erp_models/exceptions/__init__.py also re-exports it: __all__ = [\"SEError\", \"SEException\", \"SEInvalidModelException\", \"SEOperationNotSupportedError\"]\n\nCatalogue backend/models/conf/catalogs/error_codes.yaml gains the code\n  OPERATION-NOT-SUPPORTED-01:\n    title: errors.operation_not_supported_01.title\n    why: errors.operation_not_supported_01.why\n    action: errors.operation_not_supported_01.action\n    reference: OPERATION-NOT-SUPPORTED-01\n  so ErrorCatalog.load(path).resolve(SEOperationNotSupportedError.CODE) returns that ErrorCodeEntry (ErrorCatalog from erp_models.errors.catalogs.error_catalog).",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "The entity layer rules in tests/conventions/entities/",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "tests/conventions/entities/entity_layer_scanner.py"
    ],
    "brief": "Implement `EntityLayerScanner`, the conventions rules of a micro-service's `service/` and `storage/` layers, so that the tests of K04 pass (acceptance criteria 2 and 4). Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One service and one repository per entity, strict; One abstract generic base per layer; the transition list of the Consequences), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [Repository layout](docs/technical/architecture/repository-layout.md).\n\n- Read the files with `ast`, as `tests/conventions/convention_scanner.py` and `tests/conventions/exceptions/exception_scanner.py` do.\n- Find the services only through `service_folders` and `layout_pending` of `tests/conventions/helpers.py`, so that a new service needs no change to `tests/conventions/` (AGENT.md, Mono-repo). `platform` and `devops` stay skipped until T1.40 and T1.43 remove them from `LAYOUT_PENDING`.\n- Keep every constant a `ClassVar` of the class.\n- Do not change `tests/conventions/helpers.py`, `convention_scanner.py` or any other existing file.\n- The file follows the shape of the other scanners of `tests/conventions/`: one class, the banners, sync methods before async ones, and a docstring for each rule saying what it refuses.\n\nInterface (the tests and the code meet on it): Module tests/conventions/entities/entity_layer_scanner.py\n  class EntityLayerScanner\n    SERVICE_LAYER: ClassVar[str] = \"service\"\n    STORAGE_LAYER: ClassVar[str] = \"storage\"\n    SERVICE_BASE: ClassVar[str] = \"BaseService\"\n    REPOSITORY_BASE: ClassVar[str] = \"BaseRepository\"\n    BASES_PACKAGE: ClassVar[str] = \"erp_entities\"\n    SERVICE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\", \"factories\", \"jobs\"})\n    STORAGE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\"})\n    REPOSITORY_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"create\", \"read\", \"update\", \"delete\", \"list\"})\n    def __init__(self, root: Path) -> None\n    def stray_layer_files(self) -> List[str]\n    def stray_entity_classes(self) -> List[str]\n    def classes_off_their_base(self) -> List[str]\n    def repositories_with_other_public_methods(self) -> List[str]\n\nScope: every service of tests.conventions.helpers.service_folders(root) (both layouts) for which tests.conventions.helpers.layout_pending(folder) is False; in it, every package folder src/<pkg>/ and its layers <pkg>/service/ and <pkg>/storage/. backend/shared/, backend/models/, plugins/ and sdk/ are never checked. __init__.py and conftest.py are ignored everywhere.\n\nRules:\n  - stray_layer_files: a .py file of service/ other than service/<entity>/<entity>_service.py, or anything under service/exceptions/, service/factories/, service/jobs/ or service/<entity>/exceptions/; and a .py file of storage/ other than storage/<entity>/<entity>_repository.py, or anything under storage/exceptions/ or storage/<entity>/exceptions/. <entity> is a snake-case folder name. One offender per file.\n  - stray_entity_classes: in each <entity>_service.py (or <entity>_repository.py), every top-level class but the one named <Entity>Service (or <Entity>Repository), <Entity> being the PascalCase of the folder name (purchase_order -> PurchaseOrderService); and a file without that class. One offender per class or per file.\n  - classes_off_their_base: an <Entity>Service whose bases hold no BaseService (written BaseService, BaseService[...] or a.b.BaseService), or whose file does not import BaseService from a module of erp_entities or of the service's own package <pkg>; the same for <Entity>Repository and BaseRepository. One offender per class.\n  - repositories_with_other_public_methods: in an <Entity>Repository, each def or async def whose name does not start with \"_\" and is not in REPOSITORY_METHODS. One offender per method.\n\nOffender text: starts with the file's path relative to root, in posix form (\"backend/sales/src/erp_sales/service/pricing.py\" or \"backend/sales/src/erp_sales/storage/customer/customer_repository.py:12 ...\"), then a short reason. Each method returns its offenders sorted.",
    "done_when": "`uv run pytest tests/conventions/entities -n 2` passes, and `uv run pytest tests/conventions -n 2` raises no new failure from this file (one class per file, folder limit, no nested function, no `|` union).",
    "interface": "Module tests/conventions/entities/entity_layer_scanner.py\n  class EntityLayerScanner\n    SERVICE_LAYER: ClassVar[str] = \"service\"\n    STORAGE_LAYER: ClassVar[str] = \"storage\"\n    SERVICE_BASE: ClassVar[str] = \"BaseService\"\n    REPOSITORY_BASE: ClassVar[str] = \"BaseRepository\"\n    BASES_PACKAGE: ClassVar[str] = \"erp_entities\"\n    SERVICE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\", \"factories\", \"jobs\"})\n    STORAGE_EXTRA_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"exceptions\"})\n    REPOSITORY_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"create\", \"read\", \"update\", \"delete\", \"list\"})\n    def __init__(self, root: Path) -> None\n    def stray_layer_files(self) -> List[str]\n    def stray_entity_classes(self) -> List[str]\n    def classes_off_their_base(self) -> List[str]\n    def repositories_with_other_public_methods(self) -> List[str]\n\nScope: every service of tests.conventions.helpers.service_folders(root) (both layouts) for which tests.conventions.helpers.layout_pending(folder) is False; in it, every package folder src/<pkg>/ and its layers <pkg>/service/ and <pkg>/storage/. backend/shared/, backend/models/, plugins/ and sdk/ are never checked. __init__.py and conftest.py are ignored everywhere.\n\nRules:\n  - stray_layer_files: a .py file of service/ other than service/<entity>/<entity>_service.py, or anything under service/exceptions/, service/factories/, service/jobs/ or service/<entity>/exceptions/; and a .py file of storage/ other than storage/<entity>/<entity>_repository.py, or anything under storage/exceptions/ or storage/<entity>/exceptions/. <entity> is a snake-case folder name. One offender per file.\n  - stray_entity_classes: in each <entity>_service.py (or <entity>_repository.py), every top-level class but the one named <Entity>Service (or <Entity>Repository), <Entity> being the PascalCase of the folder name (purchase_order -> PurchaseOrderService); and a file without that class. One offender per class or per file.\n  - classes_off_their_base: an <Entity>Service whose bases hold no BaseService (written BaseService, BaseService[...] or a.b.BaseService), or whose file does not import BaseService from a module of erp_entities or of the service's own package <pkg>; the same for <Entity>Repository and BaseRepository. One offender per class.\n  - repositories_with_other_public_methods: in an <Entity>Repository, each def or async def whose name does not start with \"_\" and is not in REPOSITORY_METHODS. One offender per method.\n\nOffender text: starts with the file's path relative to root, in posix form (\"backend/sales/src/erp_sales/service/pricing.py\" or \"backend/sales/src/erp_sales/storage/customer/customer_repository.py:12 ...\"), then a short reason. Each method returns its offenders sorted.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "The shared-name rule in tests/conventions/shared_names/",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "tests/conventions/shared_names/shared_name_scanner.py"
    ],
    "brief": "Implement `SharedNameScanner`, the rule \"classes of one layer that share a public method name share a base class\", scoped to one layer as D576 sets, so that the tests of K05 pass. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One abstract generic base per layer, last bullet; the transition list), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Repository layout](docs/technical/architecture/repository-layout.md).\n\n- Read the files with `ast`, like the other scanners of `tests/conventions/`.\n- Find the packages only through `package_folders` and `layout_pending` of `tests/conventions/helpers.py`, so that a new package needs no change to the tests.\n- The packages still on `LAYOUT_PENDING` are skipped until their tickets convert them. On the repository today, that leaves erp-entities (whose `BaseRepository` and `BaseService` share `create`, `update`, `delete` and `list` across two layers, which this rule allows) and any non-pending plugin or SDK.\n- Keep every constant a `ClassVar` of the class.\n- Change no existing file of `tests/conventions/`.\n\nInterface (the tests and the code meet on it): Module tests/conventions/shared_names/shared_name_scanner.py\n  class SharedNameScanner\n    NEUTRAL_BASES: ClassVar[FrozenSet[str]] = frozenset({\"object\", \"ABC\", \"Generic\", \"Protocol\"})\n    VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"field_validator\", \"model_validator\"})\n    def __init__(self, root: Path) -> None\n    def unrelated_shared_names(self) -> List[str]\n\nScope: every package folder of tests.conventions.helpers.package_folders(root) for which tests.conventions.helpers.layout_pending(folder) is False; only its src/<pkg>/ files, never tests/.\nGroup (the layer): for a file at src/<pkg>/<parts...>, the first folder under <pkg>/ when the file sits in a folder (api, service, storage, models, or any other top folder), else the package itself. Classes of different groups never clash.\nClasses: the top-level ClassDef of each file of the group.\nPublic names of a class: the def and async def of its body whose name does not start with \"_\" and that carry no decorator named in VALIDATOR_DECORATORS (the decorator written as a Name, an Attribute or a Call of either).\nAncestors of a class: the names of its direct bases (Name.id, Attribute.attr, the value's name of a Subscript such as BaseService[...]) minus NEUTRAL_BASES, plus, for a base that is a class of the same package (by name), its own ancestors, transitively.\nRelated: two classes are related when one's name is among the other's ancestors, or when their ancestor sets intersect.\nOffender: one per unordered pair of unrelated classes of one group and per public name they share, written f\"{group}: {first} and {second} share {name} but no base class\", where group is the posix path of the layer folder (or of the package folder) relative to root, and first < second alphabetically. The list is returned sorted.",
    "done_when": "`uv run pytest tests/conventions/shared_names -n 2` passes, and `uv run pytest tests/conventions -n 2` raises no new failure from this file.",
    "interface": "Module tests/conventions/shared_names/shared_name_scanner.py\n  class SharedNameScanner\n    NEUTRAL_BASES: ClassVar[FrozenSet[str]] = frozenset({\"object\", \"ABC\", \"Generic\", \"Protocol\"})\n    VALIDATOR_DECORATORS: ClassVar[FrozenSet[str]] = frozenset({\"field_validator\", \"model_validator\"})\n    def __init__(self, root: Path) -> None\n    def unrelated_shared_names(self) -> List[str]\n\nScope: every package folder of tests.conventions.helpers.package_folders(root) for which tests.conventions.helpers.layout_pending(folder) is False; only its src/<pkg>/ files, never tests/.\nGroup (the layer): for a file at src/<pkg>/<parts...>, the first folder under <pkg>/ when the file sits in a folder (api, service, storage, models, or any other top folder), else the package itself. Classes of different groups never clash.\nClasses: the top-level ClassDef of each file of the group.\nPublic names of a class: the def and async def of its body whose name does not start with \"_\" and that carry no decorator named in VALIDATOR_DECORATORS (the decorator written as a Name, an Attribute or a Call of either).\nAncestors of a class: the names of its direct bases (Name.id, Attribute.attr, the value's name of a Subscript such as BaseService[...]) minus NEUTRAL_BASES, plus, for a base that is a class of the same package (by name), its own ancestors, transitively.\nRelated: two classes are related when one's name is among the other's ancestors, or when their ancestor sets intersect.\nOffender: one per unordered pair of unrelated classes of one group and per public name they share, written f\"{group}: {first} and {second} share {name} but no base class\", where group is the posix path of the layer folder (or of the package folder) relative to root, and first < second alphabetically. The list is returned sorted.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "The 405 problem+json handler of SEOperationNotSupportedError in erp_context",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K06"
    ],
    "files": [
      "backend/shared/context/src/erp_context/api/operation_not_supported_handlers/operation_not_supported_handler.py"
    ],
    "brief": "Implement `OperationNotSupportedHandler` in `erp_context` (`backend/shared/context/`): the global problem+json handler that answers `SEOperationNotSupportedError` with 405, so that the tests of K03 pass (acceptance criterion 3). Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (an unsupported operation raises `SEOperationNotSupportedError`, which a global problem+json handler answers 405), [Back end](docs/technical/architecture/backend.md), [Repository layout](docs/technical/architecture/repository-layout.md).\n\n- Model it on `refusal_handler.py` and `problem_builder.py` in the same folder.\n- **The body is filled from the error catalogue of erp_models only** (`ErrorCatalog.resolve(error.CODE)`): never the error's message, so that no secret reaches the caller.\n- The status is the `STATUS` ClassVar.\n- Log at INFO when it answers. Log at ERROR before an unknown code's `SEErrorCatalogUnknownCode` propagates; catch that type only.\n- A Google docstring with Attributes and Notes says how a service registers it (`app.add_exception_handler(SEOperationNotSupportedError, handler)`).\n- The folder then holds 4 Python files.\n- Registering the handler in a service's app factory is left to the tickets that convert the services (T1.40, T1.43). Do not touch the README: K14 owns it.\n\nInterface (the tests and the code meet on it): Module backend/shared/context/src/erp_context/api/operation_not_supported_handlers/operation_not_supported_handler.py\n  class OperationNotSupportedHandler\n    STATUS: ClassVar[int] = 405\n    def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None\n        # ErrorCatalog from erp_models.errors.catalogs.error_catalog; CompanyContextService from erp_context.service.company_contexts.company_context\n    async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n        # Request from starlette.requests; SEOperationNotSupportedError from erp_models.exceptions.errors; ProblemResponse from erp_context.api.problems.problem\n        - entry = catalog.resolve(error.CODE)\n        - problem = Problem(title=entry.title, status=STATUS, detail=entry.why, code=error.CODE, action=entry.action, reference=entry.reference, instance=<request_id of context.peek(), or None>)   # Problem from erp_models.schema.responses.problems.problem\n        - returns ProblemResponse.of(problem); logs at INFO that it answered an unsupported operation with its code\n        - the error's message never reaches the body\n        - a code missing from the catalogue: logs at ERROR, and SEErrorCatalogUnknownCode (erp_models.errors.catalogs.exceptions) propagates\n  Registered by a service with app.add_exception_handler(SEOperationNotSupportedError, handler).\n\nPrerequisite contracts used: erp_models.exceptions.errors.SEOperationNotSupportedError(SEError) with CODE = \"OPERATION-NOT-SUPPORTED-01\" (task K06); ErrorCatalog(codes: Dict[str, ErrorCodeEntry]).resolve(code: str) -> ErrorCodeEntry with fields title, why, action, reference; CompanyContextService(store: RequestContextStore, logger=None).bind(context: RequestContext) / peek() -> Optional[RequestContext]; RequestContext(user: UserContext, request_id: str); ProblemResponse.of(problem: Problem) -> ProblemResponse.",
    "done_when": "`uv run --package erp-context pytest backend/shared/context/tests -n 2` passes (the tests of K03 included), and `uv run mypy backend/shared/context/src` and `uv run ruff check backend/shared/context` pass.",
    "interface": "Module backend/shared/context/src/erp_context/api/operation_not_supported_handlers/operation_not_supported_handler.py\n  class OperationNotSupportedHandler\n    STATUS: ClassVar[int] = 405\n    def __init__(self, catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) -> None\n        # ErrorCatalog from erp_models.errors.catalogs.error_catalog; CompanyContextService from erp_context.service.company_contexts.company_context\n    async def __call__(self, request: Request, error: SEOperationNotSupportedError) -> ProblemResponse\n        # Request from starlette.requests; SEOperationNotSupportedError from erp_models.exceptions.errors; ProblemResponse from erp_context.api.problems.problem\n        - entry = catalog.resolve(error.CODE)\n        - problem = Problem(title=entry.title, status=STATUS, detail=entry.why, code=error.CODE, action=entry.action, reference=entry.reference, instance=<request_id of context.peek(), or None>)   # Problem from erp_models.schema.responses.problems.problem\n        - returns ProblemResponse.of(problem); logs at INFO that it answered an unsupported operation with its code\n        - the error's message never reaches the body\n        - a code missing from the catalogue: logs at ERROR, and SEErrorCatalogUnknownCode (erp_models.errors.catalogs.exceptions) propagates\n  Registered by a service with app.add_exception_handler(SEOperationNotSupportedError, handler).\n\nPrerequisite contracts used: erp_models.exceptions.errors.SEOperationNotSupportedError(SEError) with CODE = \"OPERATION-NOT-SUPPORTED-01\" (task K06); ErrorCatalog(codes: Dict[str, ErrorCodeEntry]).resolve(code: str) -> ErrorCodeEntry with fields title, why, action, reference; CompanyContextService(store: RequestContextStore, logger=None).bind(context: RequestContext) / peek() -> Optional[RequestContext]; RequestContext(user: UserContext, request_id: str); ProblemResponse.of(problem: Problem) -> ProblemResponse.",
    "wave": 3
  },
  {
    "id": "K10",
    "title": "README of backend/models and its graph",
    "agent": "doc-writer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "backend/models/README.md",
      "backend/models/.graphify/graph.svg",
      "backend/models/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update the README of `backend/models/` (erp_models) for what this ticket adds, and redraw its graph (TKT-29, the `readme` skill). Add:\n- `NoPayload` in `base/`;\n- `SEOperationNotSupportedError` in `exceptions/errors/`, with its code `OPERATION-NOT-SUPPORTED-01` in `conf/catalogs/error_codes.yaml`, and why a company needs it: an operation an entity does not offer is refused plainly with 405, never half-done.\n\nPut each in How it works, Business logic (linking [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) and the Structure tree, one comment per entry. Keep the shape of the root README. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Repository layout](docs/technical/architecture/repository-layout.md). Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. Do not touch `backend/models/importers.yaml` or the container READMEs (`backend/README.md`): `ticket_tree.py integrate` redraws them.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K11",
    "title": "The erp-entities library: BaseRepository, BaseService, workspace member and lock",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K06"
    ],
    "files": [
      "backend/shared/entities/pyproject.toml",
      "backend/shared/entities/src/erp_entities/__init__.py",
      "backend/shared/entities/src/erp_entities/storage/__init__.py",
      "backend/shared/entities/src/erp_entities/storage/base.py",
      "backend/shared/entities/src/erp_entities/service/__init__.py",
      "backend/shared/entities/src/erp_entities/service/base.py",
      "uv.lock",
      "backend/devops/Dockerfile"
    ],
    "brief": "Create the shared library `erp-entities` (`backend/shared/entities/`, import `erp_entities`, AGPL-3.0-only, depending on `erp-models` only) with its two abstract, generic, async bases, so that the tests of K02 pass (acceptance criteria 1, 3 and 5). Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (One abstract generic base per layer: PEP 695 syntax, no module-level `TypeVar`, the five operations, `SEOperationNotSupportedError`, `get(None)`, `NoPayload`, a repository's `list` in order and the service's `CursorPage`), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [Repository layout](docs/technical/architecture/repository-layout.md), [Back end](docs/technical/architecture/backend.md).\n\n- `pyproject.toml` takes the shape of `backend/shared/context/pyproject.toml`: no FastAPI and no direct pydantic dependency, only `erp-models`, and no console script. The root `pyproject.toml` already takes `backend/shared/*` as workspace members, so it does not change.\n- `storage/base_repository.py` holds `BaseRepository` and `service/base_service.py` holds `BaseService`, each with:\n  - a Google docstring with its type parameters described under Notes;\n  - the five abstract async methods, each with Args, Returns and Raises (`SEOperationNotSupportedError` when the entity does not support it);\n  - the sync helper `_not_supported` under \"Internal Helpers Methods\", which logs at ERROR with lazy arguments and raises `SEOperationNotSupportedError` with a two-sentence message (use the `exception-and-log-messages` skill), keeping no secret.\n  The abstract methods go under \"Publicly Exposed Methods\", after any sync public method. The `__init__.py` files are empty.\n- Run `uv lock` so that `uv.lock` holds the new member, then `uv lock --check`.\n- `backend/devops/Dockerfile` lists every workspace member's `pyproject.toml`, because uv checks the lock against each one: add `COPY backend/shared/entities/pyproject.toml backend/shared/entities/` in its sorted place. `backend/platform/Dockerfile` already copies `backend/shared/` whole, and `.github/dependabot.yml` lists folders by glob, so neither changes.\n- Do not write the README: K13 owns it.\n\nInterface (the tests and the code meet on it): Package erp-entities, folder backend/shared/entities/: pyproject.toml with name \"erp-entities\", license \"AGPL-3.0-only\", requires-python \">=3.13,<3.14\", dependencies exactly [\"erp-models\"], [tool.uv.sources] erp-models = { workspace = true }, uv_build backend with module-name \"erp_entities\", [tool.pytest.ini_options] pythonpath = [\".\"], asyncio_mode = \"auto\" (same shape as backend/shared/context/pyproject.toml).\n\nModule backend/shared/entities/src/erp_entities/storage/base.py\n  class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)   # Hashable from collections.abc, ABC/abstractmethod from abc\n    def __init__(self, logger: Optional[Logger] = None) -> None        # self.logger = logger if logger else getLogger(__name__)\n    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR (operation and type(self).__name__), then raises SEOperationNotSupportedError\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]   # every matching record, in order\n\nModule backend/shared/entities/src/erp_entities/service/base.py\n  class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR, then raises SEOperationNotSupportedError\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]   # None is answered 404 by the router; a single resource answers get(None)\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]   # CursorPage from erp_models.paging.cursor_pages.cursor_page\n\nPrerequisite contracts used (from task K06):\n  erp_models.base.no_payload.NoPayload(FrozenErpModel)\n  erp_models.exceptions.errors.SEOperationNotSupportedError(SEError), CODE = \"OPERATION-NOT-SUPPORTED-01\"\n\nPackages backend/shared/entities/src/erp_entities/__init__.py, storage/__init__.py and service/__init__.py are empty: import the bases by their full path.",
    "done_when": "`uv run --package erp-entities pytest backend/shared/entities/tests -n 2` passes; `uv run mypy backend/shared/entities/src` and `uv run ruff check backend/shared/entities` pass; `uv lock --check` passes; `docker build -f backend/devops/Dockerfile .` and `docker build -f backend/platform/Dockerfile .` both build (or, without Docker, the COPY line is present and the lock check passes); `uv run pytest tests/conventions/test_structure.py tests/conventions/test_layers.py -n 2` passes.",
    "interface": "Package erp-entities, folder backend/shared/entities/: pyproject.toml with name \"erp-entities\", license \"AGPL-3.0-only\", requires-python \">=3.13,<3.14\", dependencies exactly [\"erp-models\"], [tool.uv.sources] erp-models = { workspace = true }, uv_build backend with module-name \"erp_entities\", [tool.pytest.ini_options] pythonpath = [\".\"], asyncio_mode = \"auto\" (same shape as backend/shared/context/pyproject.toml).\n\nModule backend/shared/entities/src/erp_entities/storage/base.py\n  class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)   # Hashable from collections.abc, ABC/abstractmethod from abc\n    def __init__(self, logger: Optional[Logger] = None) -> None        # self.logger = logger if logger else getLogger(__name__)\n    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR (operation and type(self).__name__), then raises SEOperationNotSupportedError\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]   # every matching record, in order\n\nModule backend/shared/entities/src/erp_entities/service/base.py\n  class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def _not_supported(self, operation: str) -> NoReturn               # logs at ERROR, then raises SEOperationNotSupportedError\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]   # None is answered 404 by the router; a single resource answers get(None)\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]   # CursorPage from erp_models.paging.cursor_pages.cursor_page\n\nPrerequisite contracts used (from task K06):\n  erp_models.base.no_payload.NoPayload(FrozenErpModel)\n  erp_models.exceptions.errors.SEOperationNotSupportedError(SEError), CODE = \"OPERATION-NOT-SUPPORTED-01\"\n\nPackages backend/shared/entities/src/erp_entities/__init__.py, storage/__init__.py and service/__init__.py are empty: import the bases by their full path.",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "AGENT.md: the rules of the service and storage layers and their bases",
    "agent": "doc-writer",
    "depends_on": [
      "K07",
      "K08",
      "K11",
      "K09"
    ],
    "files": [
      "AGENT.md"
    ],
    "brief": "Bring `AGENT.md` to the rules of the service and storage layers that this ticket enforces, as [Consequences of D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) assigns them to T1.39. Sources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), [Repository layout](docs/technical/architecture/repository-layout.md), [Back end](docs/technical/architecture/backend.md).\n\nWrite, in the house style (plain British English, no em dashes, short bullets):\n- **Layout:** the rows of `service/` and `storage/` say one `service/<entity>/<entity>_service.py` with its `<Entity>Service` per entity (beside `exceptions/`, `factories/` and `jobs/`), and one `storage/<entity>/<entity>_repository.py` with its `<Entity>Repository` per entity with stored data (beside `exceptions/`). Helpers are private methods, and there is no collaborator class.\n- **A new paragraph on the bases:** `BaseService` and `BaseRepository` of `erp-entities` (`erp_entities.service.base`, `erp_entities.storage.base`), abstract, generic in PEP 695 syntax, and async. Cover:\n  - the five methods of each;\n  - an unsupported operation logs at ERROR and raises `SEOperationNotSupportedError` (`erp_models.exceptions.errors`), which `OperationNotSupportedHandler` of `erp_context` answers 405 problem+json;\n  - `get` answering `None` as 404, and `get(None)` for a single resource;\n  - `NoPayload` (`erp_models.base.no_payload`);\n  - a repository has no other public method;\n  - a business command is a named public method of the service, listed in its docstring's Notes;\n  - the closed `devops` service keeps its own copies of the bases.\n- **Mono-repo:** the `backend/shared/<lib>/` row lists the entities library.\n- **File shape:** \"Classes that share a method name share a base class\" is scoped to one layer, and private methods may repeat.\n- **Rules a test enforces:** new bullets for the entity layer rules (`tests/conventions/entities/`) and the shared-name rule (`tests/conventions/shared_names/`), saying that they skip the packages of the transition list `LAYOUT_PENDING` of `tests/conventions/helpers.py` until their tickets convert them.\n\nState only what D576 and the code of this ticket state (TKT-8). Do not touch `CLAUDE.md` (T1.44) or anything under `docs/specs/`.",
    "done_when": "AGENT.md names the entity layer rules, the two bases with their five methods, `SEOperationNotSupportedError` answered 405, `get(None)`, `NoPayload` and the shared-name rule scoped to one layer, each under its section; `uv run pytest tests/layout/test_repository_paths.py` passes (when the file exists) and every path AGENT.md names exists.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K13",
    "title": "README of backend/shared/entities and its graph",
    "agent": "doc-writer",
    "depends_on": [
      "K11"
    ],
    "files": [
      "backend/shared/entities/README.md",
      "backend/shared/entities/.graphify/graph.svg",
      "backend/shared/entities/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Write the README of the new library `backend/shared/entities/` (`erp-entities`) in the shape of the root README, following the `readme` skill and its template (TKT-29).\n- **Header:** centred title, badges for what it really uses (Python 3.13, uv, pytest, AGPL-3.0), a pitch, and a status callout (built by T1.39; the services adopt it in T1.40 and T1.43).\n- **Sections, in order:** Table of contents, Overview, Business logic, How it works, Code graph, Structure, Usage, Testing, Related documentation.\n- **How it works:** a Mermaid diagram of an api router calling an `<Entity>Service` on `BaseService`, which calls an `<Entity>Repository` on `BaseRepository`, and of an unsupported operation going to `SEOperationNotSupportedError` and then to the 405 handler of `erp_context`. Explain step by step, each step linked to its file: the type parameters, the five methods of each base, `_not_supported`, `get(None)`, `NoPayload`, and `list` with its order and `CursorPage`.\n- **Business logic:** every entity is called the same way, and an unsupported operation is refused plainly. Link [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), and [D388](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) for the closed service's own copies.\n- **Usage:** a short example of a subclass.\n\nOther sources: [D438](docs/specs/06-decisions/technical/d438-repository-layout.md), [Repository layout](docs/technical/architecture/repository-layout.md), [Back end](docs/technical/architecture/backend.md). Draw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/entities`. Do not touch `backend/shared/README.md`, a container README that `ticket_tree.py integrate` redraws.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/entities` prints nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K14",
    "title": "README of backend/shared/context and its graph",
    "agent": "doc-writer",
    "depends_on": [
      "K09"
    ],
    "files": [
      "backend/shared/context/README.md",
      "backend/shared/context/.graphify/graph.svg",
      "backend/shared/context/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update the README of `backend/shared/context/` (erp_context) for the new `OperationNotSupportedHandler` (`src/erp_context/api/problems/operation_not_supported_handler.py`), and redraw its graph (TKT-29, the `readme` skill). Cover:\n- How it works: one step, linked to the file, saying that it answers `SEOperationNotSupportedError` with 405 problem+json from the error catalogue of erp_models (code `OPERATION-NOT-SUPPORTED-01`), and how a service registers it. Add it to the Mermaid diagram if the diagram shows the problem handlers.\n- Business logic: a refused operation is answered plainly and never quotes the error. Link [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).\n- Structure and Usage: one entry each.\n\nSources: [D576](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), [Back end](docs/technical/architecture/backend.md), [Repository layout](docs/technical/architecture/repository-layout.md). Redraw with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/context`. Do not touch `backend/shared/README.md`, a container README.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/context` prints nothing.",
    "interface": "",
    "wave": 4
  }
]
```

</details>
