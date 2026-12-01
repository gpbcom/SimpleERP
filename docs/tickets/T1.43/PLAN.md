# T1.43 Platform services and repositories per entity

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)
- [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [API](../../technical/interfaces/api.md)
- [REQ-T05-03 problem+json errors](../../specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md)
- [The service and repository layers](../../technical/architecture/service-and-repository-layers.md)
- [🏗️ Back end](../../technical/architecture/backend.md#target-design-specified-in-gh-2-not-built-yet)
- [🏗️ API](../../technical/interfaces/api.md#how-a-service-is-served)
<!-- /ticket:specs -->

## Summary

T1.43 in 13 tasks over 6 waves. Wave 1 has six test-writer tasks: the erp-entities bases, the platform storage, the contract service, the health and problem services, the platform api, and the convention lists. Then the implementation runs in layer order: the erp-entities bases are aligned with the devops copies (D578), then the two platform repositories (contracts, problems), then the three platform services (contracts with the comparator folded in, health, problems), then the api (dependencies, the health router calling get(None), the 405 handler, the catalogue entry). Last come the doc-writer tasks for the erp-entities README, then the platform README and the API page (TKT-29). Each test-writer task and its implementer share the same pinned interface.

## Assumptions

- The roadmap names no use case, business rule, entity or flow for this ticket, so its criteria cite D578, D576 and the problem+json requirement.
- T1.37 to T1.40 and T1.41 to T1.42 are taken as merged when this ticket runs. Until T1.37 merges, platform is at backend/platform.
- The roadmap does not name the entities' resource paths beyond health. The contracts and problems services keep the routes and responses that openapi.json already has, since it must not change.
- The technical pages' 'Target design' headings are written as they are today ('specified in GH-2, not built yet'), and the anchors follow them.
- The design page on the service and repository layers still describes the raising _not_supported. D578 leaves its update to T1.44, so this ticket does not rewrite it.
- TICKET.md and PROGRESS.md already existed and were complete (the plan was approved), so both were kept unchanged.
- T1.42, a prerequisite, holds most of `backend/platform/src/`, `backend/platform/tests/`, `backend/platform/README.md`, `backend/shared/entities/README.md` and `tests/conventions/helpers.py`. Under the start rule (TKT-16), T1.43 runs only after T1.42 is done, so the plan gives these files to its own tasks. The erp_models import paths pinned in the interfaces are the ones in the working tree as T1.42 leaves it (`erp_models.schema.responses...`, `erp_models.errors.catalogs...`, `erp_models.outputs.contracts...`). If T1.42 lands them elsewhere, the tasks use its paths with the same names.
- The specifications give no key or payload for a contract check or a problem body. So `ContractService` (`check`) and `ProblemService` (`problem(code, status)`) keep their current behaviour as commands beyond the five operations, listed in `Notes:`, and all five of their operations are unsupported. `HealthService` answers `get(None)`.
- The problem repository's entity is the platform's error catalogue as a single resource (`read(None)`). The contract repository's key is the document's `Path`. Both still raise their current exceptions instead of returning `None`, so the contract check and the problem bodies behave as before.
- `ProblemService` no longer reads its catalogue in its constructor, because reading is now async through `asyncio.to_thread`. It reads the catalogue on the first `problem` call and keeps it. The application factory still reads the platform catalogue when it builds the app (`ErrorCatalog.load`, as it already does for the refusal catalogue) for the 405 handler, so a bad catalogue still stops the service before it serves.
- The 405 handler is `OperationNotSupportedHandler` of erp_context (T1.39), fed with the platform's own catalogue. That catalogue gets the `OPERATION-NOT-SUPPORTED-01` entry with the same keys as `backend/models/conf/catalogs/error_codes.yaml`, whose front-end texts T1.39 already added. The Dockerfile already copies `backend/platform/conf/`, so it does not change.
- `platform` comes off `LAYOUT_PENDING` in `tests/conventions/helpers.py`, if T1.42 has not already removed it, so that the T1.39 layer rules judge it (AC 4). The file's comment says that a ticket converting a package removes its name. `devops` stays on `ENTITY_LAYERS_PENDING` because T1.44 removes it.
- `docs/technical/interfaces/api.md` names none of the removed classes today. The doc task only updates its note on how `platform` is served. The design page `docs/technical/architecture/service-and-repository-layers.md` is not touched because D578 leaves it to T1.44.
- A repository's 'refused delete keeps the record' test (D578) means for these file-backed repositories: after the refused `delete`, the file still exists and `read` still returns it.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06) | 6 of 6 |
| 2 | [K07](#k07) | 1 of 1 |
| 3 | [K08](#k08), [K09](#k09) | 2 of 2 |
| 4 | [K10](#k10), [K11](#k11) | 2 of 2 |
| 5 | [K15](#k15) | 1 of 1 |
| 6 | [K14](#k14) | 1 of 1 |
| 7 | [K12](#k12) | 1 of 1 |
| 8 | [K13](#k13) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the aligned erp-entities bases (D578) | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K02](#k02) Tests of the platform repositories: contracts and problems | 🧪 test-writer | none | [K09](#k09), [K15](#k15) |
| 1 | [K03](#k03) Tests of the contract service with the comparator folded in | 🧪 test-writer | none | [K10](#k10), [K15](#k15) |
| 1 | [K04](#k04) Tests of the health and problem services | 🧪 test-writer | none | [K11](#k11), [K15](#k15) |
| 1 | [K05](#k05) Tests of the platform api: providers, health router, 405 handler | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K06](#k06) Take platform off the pending lists of the convention rules | 🧪 test-writer | none | [K12](#k12), [K14](#k14) |
| 2 | [K07](#k07) Align the erp-entities bases with the devops copies | 🐍 implementer | [K01](#k01) | [K08](#k08), [K09](#k09) |
| 3 | [K08](#k08) erp-entities README and graph after the alignment | 📝 doc-writer | [K07](#k07) | none |
| 3 | [K09](#k09) Platform storage: ContractRepository and ProblemRepository | 🐍 implementer | [K02](#k02), [K07](#k07) | [K10](#k10), [K11](#k11), [K15](#k15) |
| 4 | [K10](#k10) ContractService on BaseService, with the comparator as private methods | 🐍 implementer | [K03](#k03), [K09](#k09) | [K12](#k12), [K15](#k15) |
| 4 | [K11](#k11) HealthService and ProblemService on BaseService | 🐍 implementer | [K04](#k04), [K09](#k09) | [K12](#k12), [K15](#k15) |
| 7 | [K12](#k12) Platform api: one provider per service, get(None), the 405 handler | 🐍 implementer | [K05](#k05), [K06](#k06), [K10](#k10), [K11](#k11), [K14](#k14) | [K13](#k13) |
| 8 | [K13](#k13) platform README, graph and API page | 📝 doc-writer | [K12](#k12) | none |
| 6 | [K14](#k14) Convention tests use a package still pending its layout | 🐍 implementer | [K06](#k06), [K15](#k15) | [K12](#k12) |
| 5 | [K15](#k15) Platform entity folders named after their entity | 🐍 implementer | [K02](#k02), [K03](#k03), [K04](#k04), [K09](#k09), [K10](#k10), [K11](#k11) | [K14](#k14) |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the aligned erp-entities bases (D578)"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the platform repositories: contracts and problems"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the contract service with the comparator folded in"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the health and problem services"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of the platform api: providers, health router, 405 handler"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Take platform off the pending lists of the convention rules"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K07["K07 · 🐍 implementer<br/>Align the erp-entities bases with the devops copies"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K08["K08 · 📝 doc-writer<br/>erp-entities README and graph after the alignment"]:::doc_writer
    K09["K09 · 🐍 implementer<br/>Platform storage: ContractRepository and ProblemRepository"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K10["K10 · 🐍 implementer<br/>ContractService on BaseService, with the comparator as private methods"]:::implementer
    K11["K11 · 🐍 implementer<br/>HealthService and ProblemService on BaseService"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Platform entity folders named after their entity"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K14["K14 · 🐍 implementer<br/>Convention tests use a package still pending its layout"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K12["K12 · 🐍 implementer<br/>Platform api: one provider per service, get(None), the 405 handler"]:::implementer
  end
  subgraph W8["Wave 8"]
    direction TB
    K13["K13 · 📝 doc-writer<br/>platform README, graph and API page"]:::doc_writer
  end
  K01 --> K07
  K07 --> K08
  K02 --> K09
  K07 --> K09
  K03 --> K10
  K09 --> K10
  K04 --> K11
  K09 --> K11
  K05 --> K12
  K06 --> K12
  K10 --> K12
  K11 --> K12
  K14 --> K12
  K12 --> K13
  K06 --> K14
  K15 --> K14
  K02 --> K15
  K03 --> K15
  K04 --> K15
  K09 --> K15
  K10 --> K15
  K11 --> K15
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the aligned erp-entities bases (D578)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/tests/service/test_base_service.py`
- `backend/shared/entities/tests/service/note_service.py`
- `backend/shared/entities/tests/service/settings_service.py`
- `backend/shared/entities/tests/storage/test_base_repository.py`
- `backend/shared/entities/tests/storage/note_repository.py`
- `backend/shared/entities/tests/test_package.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/entities/tests` loads every file; `uv run --package erp-entities pytest backend/shared/entities/tests -n 2` fails only on the behaviours the bases do not have yet (no `_unsupported`, base `__init__` still present).

**Brief:**

Rewrite the tests of the erp-entities bases so that they pin the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), which aligns `BaseService` and `BaseRepository` of `erp_entities` with the devops copies (`backend/devops/src/erp_devops/entities/base_repository.py` is the reference; read it, do not change it). D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) gives the five operations.

What the tests must assert (see the pinned interface):
- Neither base defines `__init__` (`"__init__" not in BaseService.__dict__`, same for BaseRepository), and neither has `_not_supported` any more.
- `_unsupported(operation)` RETURNS (does not raise) an `SEOperationNotSupportedError` whose `str()` is exactly `Operation 'delete' is not supported. Not offered by NoteService.` (the class name of the subclass), and logs one `ERROR` record. Use caplog.
- An unsupported operation of a subclass, whose body is `raise self._unsupported("delete")`, raises `SEOperationNotSupportedError` and logs at ERROR.
- The logger is set by each subclass in its own constructor: `NoteService().logger.name` is the module of the helper class (no longer `BaseService.__module__`), and a given logger is kept.
- Keep the existing tests that still hold: abstract bases cannot be instantiated, a subclass leaving one of the five abstract cannot be instantiated, the type parameters are named and the key is `Hashable`, the five operations are coroutine functions, `list` of a service returns a `CursorPage` of erp_models and of a repository a `List`.
- Update the helper classes `NoteService`, `SettingsService` and `NoteRepository` to the new shape: their own `__init__(self, logger: Optional[Logger] = None)` setting `self.logger = logger if logger else getLogger(__name__)` (no `super().__init__`), and `raise self._unsupported("...")` for every unsupported operation. Touch `test_package.py` only if it asserts the old shape.

Rules: AGENT.md "Tests" (one Test class per file, sentence names, no mocks, `pytest.raises(SEOperationNotSupportedError)`), one class per file. Do not change `src/`.

Interface (the tests and the code meet on it): Module erp_entities.service.base_service (backend/shared/entities/src/erp_entities/service/base_service.py):
class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):
    logger: Logger  # class-level annotation only; the class defines NO __init__ ("__init__" not in BaseService.__dict__)
    def _unsupported(self, operation: str) -> SEOperationNotSupportedError
        # logs self.logger.error("Operation %s is not supported by %s.", operation, type(self).__name__)
        # RETURNS, never raises: SEOperationNotSupportedError(f"Operation {operation!r} is not supported. " f"Not offered by {type(self).__name__}.")
        # e.g. str(NoteService()._unsupported("delete")) == "Operation 'delete' is not supported. Not offered by NoteService."
    @abstractmethod async def create(self, payload: CreateT) -> ResourceT
    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]
    # no _not_supported attribute any more

Module erp_entities.storage.base_repository (backend/shared/entities/src/erp_entities/storage/base_repository.py):
class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):
    logger: Logger  # no __init__
    def _unsupported(self, operation: str) -> SEOperationNotSupportedError  # same log and message as above, with the repository's class name
    @abstractmethod async def create(self, payload: CreateT) -> RecordT
    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]

Imports kept by the open product: SEOperationNotSupportedError from erp_models.exceptions.errors; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload.
Each docstring of an operation lists `Raises: SEOperationNotSupportedError: If the entity does not support this operation.`; an unsupported operation of a subclass has `Raises: SEOperationNotSupportedError: Always.`

Test helpers (tests only, one class per file):
- tests/service/note_service.py: class NoteService(BaseService[str, int, str, str, NoPayload]) with def __init__(self, logger: Optional[Logger] = None) -> None (self.logger = logger if logger else getLogger(__name__); self.notes: Dict[int, str]); delete is `raise self._unsupported("delete")`.
- tests/service/settings_service.py: class SettingsService (single resource, get(None)), same constructor shape.
- tests/storage/note_repository.py: class NoteRepository(BaseRepository[str, int, str, str, NoPayload]), same constructor shape; delete is `raise self._unsupported("delete")`.

### <a id="k02"></a>K02: Tests of the platform repositories: contracts and problems

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/platform/tests/storage/contracts/test_open_api_document_repository.py`
- `backend/platform/tests/storage/contracts/contract_repository/test_contract_repository.py`
- `backend/platform/tests/storage/contracts/contract_repository/test_unsupported_operations.py`
- `backend/platform/tests/storage/catalogs/test_error_code_repository.py`
- `backend/platform/tests/storage/problems/problem_repository/test_problem_repository.py`
- `backend/platform/tests/storage/problems/problem_repository/test_unsupported_operations.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/platform/tests/storage` loads every file, the only error an import of `erp_platform.storage.contracts.contract_repository` or `erp_platform.storage.problems` not written yet; the two old test files are deleted.

**Brief:**

Write the tests of the two repositories that the platform storage becomes, one `<Entity>Repository` per entity on `BaseRepository` of erp-entities, as D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) set.

- Move the cases of `backend/platform/tests/storage/contracts/test_open_api_document_repository.py` (which you delete) to `contract_repository/test_contract_repository.py`, made async: `await ContractRepository().read(path)` reads a JSON object with its key order and raises `SEOpenApiDocumentUnreadableError` for a missing file, a non-UTF-8 or non-JSON file and a top level that is not an object; messages and logs never quote the file content. Assert `read` is a coroutine function.
- Move the cases of `backend/platform/tests/storage/catalogs/test_error_code_repository.py` (which you delete) to `problem_repository/test_problem_repository.py`, made async: `await ProblemRepository(path).read(None)` returns the validated `ErrorCatalog` of `backend/platform/conf/catalogs/error_codes.yaml`, and raises `SEErrorCodeCatalogUnreadableError` (imported from `erp_platform.storage.problems.exceptions`) for a missing or invalid file.
- Each repository gets one parametrised `test_unsupported_operations.py` (D578, Tests): for `create`, `update`, `delete`, `list` it asserts `pytest.raises(SEOperationNotSupportedError)` (from `erp_models.exceptions.errors`), an `ERROR` log record (caplog), and that a refused `delete` keeps the record: the JSON file in `tmp_path` still exists and `read` still returns it; the catalogue still reads after a refused `delete(None)`.
- Assert each constructor's last parameter is `logger: Optional[Logger] = None` and a given logger is kept.

Use real files in `tmp_path`, no mocks (AGENT.md, Tests). Do not change `src/`.

Interface (the tests and the code meet on it): Module erp_platform.storage.contracts.contract_repository (backend/platform/src/erp_platform/storage/contracts/contract_repository.py):
class ContractRepository(BaseRepository[Dict[str, JsonValue], Path, NoPayload, NoPayload, NoPayload]):  # BaseRepository of erp_entities.storage.base_repository
    def __init__(self, logger: Optional[Logger] = None) -> None  # self.logger = logger if logger else getLogger(__name__)
    def _read_file(self, path: Path) -> Dict[str, JsonValue]  # private sync blocking helper, behaviour and messages of the old OpenApiDocumentRepository.read
    async def create(self, payload: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported("create")
    async def read(self, key: Path) -> Optional[Dict[str, JsonValue]]  # return await asyncio.to_thread(self._read_file, key); never None; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when the file is missing, is not UTF-8 JSON or its top level is not an object
    async def update(self, key: Path, change: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported("update")
    async def delete(self, key: Path) -> None  # raise self._unsupported("delete"); the file is untouched
    async def list(self, query: NoPayload) -> List[Dict[str, JsonValue]]  # raise self._unsupported("list")
Removed: erp_platform.storage.contracts.open_api_document_repository.OpenApiDocumentRepository.

Module erp_platform.storage.problems.problem_repository (backend/platform/src/erp_platform/storage/problems/problem_repository.py):
class ProblemRepository(BaseRepository[ErrorCatalog, None, NoPayload, NoPayload, NoPayload]):
    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None  # attributes path (Path), logger (Logger)
    def _load(self) -> ErrorCatalog  # private sync: ErrorCatalog.load(self.path); on SEInvalidErrorCatalogException or pydantic ValidationError logs ERROR (type name only) and raises SEErrorCodeCatalogUnreadableError from error
    async def create(self, payload: NoPayload) -> ErrorCatalog  # raise self._unsupported("create")
    async def read(self, key: None) -> Optional[ErrorCatalog]  # return await asyncio.to_thread(self._load); raises SEErrorCodeCatalogUnreadableError
    async def update(self, key: None, change: NoPayload) -> ErrorCatalog  # unsupported
    async def delete(self, key: None) -> None  # unsupported
    async def list(self, query: NoPayload) -> List[ErrorCatalog]  # unsupported
Package erp_platform.storage.problems.exceptions (file error_code_storage_errors.py, re-exported by __init__.py): class SEErrorCodeStorageError(Exception); class SEErrorCodeCatalogUnreadableError(SEErrorCodeStorageError). Moved unchanged from erp_platform.storage.catalogs.exceptions; erp_platform.storage.catalogs is removed.

Other imports: ErrorCatalog from erp_models.errors.catalogs.error_catalog; SEInvalidErrorCatalogException from erp_models.errors.catalogs.exceptions; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.
Unsupported operations log at ERROR "Operation %s is not supported by %s." (from the base) and raise SEOperationNotSupportedError("Operation '&lt;op>' is not supported. Not offered by &lt;Class>.").

### <a id="k03"></a>K03: Tests of the contract service with the comparator folded in

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/platform/tests/service/contracts/contract_comparator/helpers.py`
- `backend/platform/tests/service/contracts/contract_comparator/test_contract_comparator.py`
- `backend/platform/tests/service/contracts/contract_service/conftest.py`
- `backend/platform/tests/service/contracts/contract_service/helpers.py`
- `backend/platform/tests/service/contracts/contract_service/test_contract_service.py`
- `backend/platform/tests/service/contracts/contract_service/test_comparison.py`
- `backend/platform/tests/service/contracts/contract_service/test_unsupported_operations.py`
- `backend/platform/tests/contracts/conftest.py`
- `backend/platform/tests/contracts/test_real_document_changes.py`
- `backend/platform/tests/contracts/test_contract_baseline.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/platform/tests/service/contracts backend/platform/tests/contracts` loads every file, the only error an import of `erp_platform.storage.contracts.contract_repository` not written yet; the `contract_comparator/` test folder is gone.

**Brief:**

The contract comparator becomes private methods of the contract service, with no collaborator class left (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), and the service takes the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md). Rewrite its tests:

- Move `contract_comparator/helpers.py` to `contract_service/helpers.py` and the cases of `contract_comparator/test_contract_comparator.py` to `contract_service/test_comparison.py` (class TestComparison), calling the pinned private helper `ContractService()._compare(baseline, current)` with the same expectations (additions pass, removals and type changes are reported, sorted by location, JSON pointer escaping). Delete the `contract_comparator/` test folder.
- `test_contract_service.py`: `await service.check(generated, document_path, baseline_path)` as before (stale document, no baseline, breaking changes against a baseline, unreadable document raises `SEOpenApiDocumentUnreadableError`); the default `contracts` attribute is a `ContractRepository`, a given one is kept, a given logger is kept and the constructor's last parameter is `logger`.
- `test_unsupported_operations.py`: one parametrised test over the five operations, each `pytest.raises(SEOperationNotSupportedError)`.
- Update the fixtures of `contract_service/conftest.py` and `backend/platform/tests/contracts/conftest.py` to `ContractService()`, and make `test_real_document_changes.py` and `test_contract_baseline.py` async, awaiting `check`. Keep the other fixtures (`app`, `document`, `committed_path`, `client`) unchanged.

AGENT.md Tests rules; no mocks. Do not change `src/`.

Interface (the tests and the code meet on it): Module erp_platform.service.contracts.contract_service (backend/platform/src/erp_platform/service/contracts/contract_service.py):
class ContractService(BaseService[ContractReport, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service
    PATHS, COMPONENTS, SCHEMAS, PROPERTIES, ITEMS, PARAMETERS: ClassVar[str]; TYPE_KEYWORDS, HTTP_METHODS: ClassVar[Tuple[str, ...]]  # moved from ContractComparator, same values
    def __init__(self, contracts: Optional[ContractRepository] = None, logger: Optional[Logger] = None) -> None
        # self.logger = logger if logger else getLogger(__name__); self.contracts = contracts if contracts else ContractRepository(self.logger)
    private sync helpers moved from ContractComparator, same bodies: _dict_of, _child, _pointer, _parameters_of, _compare_operation, _compare_path_item, _compare_paths, _compare_node, _compare_schemas, and
    def _compare(self, baseline: Dict[str, JsonValue], current: Dict[str, JsonValue]) -> List[ContractChange]  # was ContractComparator.compare: breaking changes sorted by (location, kind.value)
    async def create(self, payload: NoPayload) -> ContractReport  # raise self._unsupported("create")
    async def get(self, key: None) -> Optional[ContractReport]  # raise self._unsupported("get")
    async def update(self, key: None, change: NoPayload) -> ContractReport  # unsupported
    async def delete(self, key: None) -> None  # unsupported
    async def list(self, query: NoPayload) -> CursorPage[ContractReport]  # unsupported
    async def check(self, generated: Dict[str, JsonValue], document_path: Path, baseline_path: Optional[Path]) -> ContractReport
        # command beyond the five, listed in the class Notes; committed = await self.contracts.read(document_path); stale = committed != generated; breaking changes = self._compare(baseline, committed) when baseline_path is given; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when a document cannot be read (or read returns None)
Removed: erp_platform.service.contracts.contract_comparator.ContractComparator.

Used from K02: erp_platform.storage.contracts.contract_repository.ContractRepository(logger: Optional[Logger] = None), async read(key: Path) -> Optional[Dict[str, JsonValue]].
Models: ContractChange from erp_models.outputs.contracts.contract_change; ContractReport (stale, breaking_changes, passed) from erp_models.outputs.contracts.contract_report; ContractChangeKind from erp_models.outputs.contracts.enums; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.

### <a id="k04"></a>K04: Tests of the health and problem services

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/platform/tests/service/health/test_health_service.py`
- `backend/platform/tests/service/health/health_service/test_health_service.py`
- `backend/platform/tests/service/health/health_service/test_unsupported_operations.py`
- `backend/platform/tests/service/problems/test_problem_service.py`
- `backend/platform/tests/service/problems/problem_service/test_problem_service.py`
- `backend/platform/tests/service/problems/problem_service/test_unsupported_operations.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/platform/tests/service/health backend/platform/tests/service/problems` loads every file, the only error an import of `erp_platform.storage.problems` not written yet; the two old test files are deleted.

**Brief:**

Write the tests of the platform's health and problem services in the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), each one `<Entity>Service` on `BaseService` (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). Problem bodies stay problem+json (REQ-T05-03, docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md).

- Move `service/health/test_health_service.py` (delete it) to `health/health_service/test_health_service.py`: `await HealthService().get(None)` returns `HealthStatus(status=HealthState.OK)`; `get` is a coroutine function; a given logger is kept.
- `health/health_service/test_unsupported_operations.py`: parametrised over `create`, `update`, `delete`, `list`, `pytest.raises(SEOperationNotSupportedError)`.
- Move `service/problems/test_problem_service.py` (delete it) to `problems/problem_service/test_problem_service.py`: `await ProblemService(path).problem(code, status)` builds the `ProblemDetails` from the catalogue keys of `backend/platform/conf/catalogs/error_codes.yaml` (title, why as detail, code, status); an unknown code raises `SEProblemUnknownCodeError`; the constructor does no I/O (a service on a missing path builds, and its first `problem` raises `SEErrorCodeCatalogUnreadableError`); the catalogue is read once and kept in `catalog`; the default `problems` attribute is a `ProblemRepository`, a given one is kept; no free text reaches a body.
- `problems/problem_service/test_unsupported_operations.py`: parametrised over the five operations.

AGENT.md Tests rules; real files, no mocks. Do not change `src/`.

Interface (the tests and the code meet on it): Module erp_platform.service.health.health_service (backend/platform/src/erp_platform/service/health/health_service.py):
class HealthService(BaseService[HealthStatus, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service
    def __init__(self, logger: Optional[Logger] = None) -> None
    async def create(self, payload: NoPayload) -> HealthStatus  # raise self._unsupported("create")
    async def get(self, key: None) -> Optional[HealthStatus]  # HealthStatus(status=HealthState.OK), logs DEBUG; single resource answered by get(None)
    async def update(self, key: None, change: NoPayload) -> HealthStatus  # unsupported
    async def delete(self, key: None) -> None  # unsupported
    async def list(self, query: NoPayload) -> CursorPage[HealthStatus]  # unsupported
    # no check() method any more

Module erp_platform.service.problems.problem_service (backend/platform/src/erp_platform/service/problems/problem_service.py):
class ProblemService(BaseService[ProblemDetails, str, NoPayload, NoPayload, NoPayload]):
    def __init__(self, error_codes_path: Path, problems: Optional[ProblemRepository] = None, logger: Optional[Logger] = None) -> None
        # attributes: error_codes_path (Path); logger; problems = problems if problems else ProblemRepository(error_codes_path, self.logger); catalog: Optional[ErrorCatalog] = None. No I/O in the constructor.
    async def create(self, payload: NoPayload) -> ProblemDetails  # unsupported
    async def get(self, key: str) -> Optional[ProblemDetails]  # unsupported
    async def update(self, key: str, change: NoPayload) -> ProblemDetails  # unsupported
    async def delete(self, key: str) -> None  # unsupported
    async def list(self, query: NoPayload) -> CursorPage[ProblemDetails]  # unsupported
    async def problem(self, code: str, status: int) -> ProblemDetails
        # command beyond the five, listed in Notes; loads the catalogue once (self.catalog = await self.problems.read(None)) and keeps it; returns ProblemDetails(title=entry.title, status=status, detail=entry.why, code=code)
        # raises SEProblemUnknownCodeError (erp_platform.service.problems.exceptions) for a code not in the catalogue (logged ERROR); SEErrorCodeCatalogUnreadableError (erp_platform.storage.problems.exceptions) propagates when the catalogue cannot be read

Used from K02: erp_platform.storage.problems.problem_repository.ProblemRepository(path: Path, logger: Optional[Logger] = None), async read(key: None) -> Optional[ErrorCatalog].
Models: HealthStatus from erp_models.schema.responses.health.health_status; HealthState from erp_models.schema.responses.health.enums; ProblemDetails from erp_models.schema.responses.problems.problem_details; ErrorCatalog from erp_models.errors.catalogs.error_catalog; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.

### <a id="k05"></a>K05: Tests of the platform api: providers, health router, 405 handler

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `backend/platform/tests/api/test_app_factory.py`
- `backend/platform/tests/api/test_dependencies.py`
- `backend/platform/tests/api/test_unsupported_operation_answer.py`
- `backend/platform/tests/api/v1/test_health.py`
- `backend/platform/tests/api/v1/recording_health_service.py`
- `backend/platform/tests/api/exception_handlers/test_problem_handler.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/platform/tests/api` loads every file, the only error an import of a module of the pinned interface not written yet.

**Brief:**

Pin the api wiring of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, Wiring) and D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: `get(None)`, `SEOperationNotSupportedError` answered 405), with problem+json bodies (REQ-T05-03, docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md). The API page is docs/technical/interfaces/api.md.

- `test_app_factory.py`: keep the existing tests; extend `test_the_services_are_built_once_and_stored_on_the_state` so that `app.state.contract_service`, `health_service` and `problem_service` are a `ContractService`, `HealthService` and `ProblemService`; add a test that `app.exception_handlers[SEOperationNotSupportedError]` is an `OperationNotSupportedHandler` (erp_context).
- `test_dependencies.py` (new): each of `get_logger`, `get_contract_service`, `get_health_service`, `get_problem_service` returns the object the factory stored on `request.app.state` (build a real app with `AppFactory(PlatformConfig(error_codes_path=...)).build()` and a real `starlette.requests.Request` scope with `app`).
- `test_unsupported_operation_answer.py` (new, AC 10): build the platform app, add a test-only route `/v1/unsupported` whose endpoint awaits `HealthService().delete(None)`, call it with the company headers through `httpx.ASGITransport(raise_app_exceptions=False)`: the answer is 405, `application/problem+json`, `code` `OPERATION-NOT-SUPPORTED-01`, its members a subset of the problem members, and the error message (`Not offered by`) is not in the body.
- `v1/test_health.py`: keep the tests; add one proving the router calls `get(None)`: a stand-in `RecordingHealthService(HealthService)` in `v1/recording_health_service.py` (its own file) records the keys `get` receives, overriding `get_health_service`.
- `exception_handlers/test_problem_handler.py`: keep it passing with the now async `ProblemService.problem`; change it only if needed.

The OpenAPI document must not change (AC 11): add no route to the factory itself. AGENT.md Tests rules; no mocks.

Interface (the tests and the code meet on it): Module erp_platform.api.dependencies (module-level providers, allowed in api/dependencies.py):
  def get_logger(request: Request) -> Logger  # request.app.state.logger
  def get_contract_service(request: Request) -> ContractService  # request.app.state.contract_service
  def get_health_service(request: Request) -> HealthService  # request.app.state.health_service
  def get_problem_service(request: Request) -> ProblemService  # request.app.state.problem_service

Module erp_platform.api.v1.health: router = APIRouter(prefix="/v1/health", tags=["Health"])
  @router.get("", status_code=200, response_model=HealthStatus)
  async def get_health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus
    # health = await service.get(None); None -> raise HTTPException(status_code=404); answers {"status": "ok"} as before; OpenAPI unchanged

Module erp_platform.api.app_factory: class AppFactory  # __init__(self, config: PlatformConfig, logger: Optional[Logger] = None) and @classmethod create(cls) -> FastAPI unchanged
  def build(self) -> FastAPI
    # builds each service once on app.state: logger, contract_service = ContractService(logger=self.logger), health_service = HealthService(self.logger), problem_service = ProblemService(Path(config.error_codes_path), logger=self.logger)
    # ProblemHandler(problem_service, self.logger).register(app)
    # one CompanyContextService(RequestContextStore(), self.logger) shared by CompanyContextMiddleware and the 405 handler
    # app.add_exception_handler(SEOperationNotSupportedError, OperationNotSupportedHandler(ErrorCatalog.load(Path(config.error_codes_path)), context, self.logger))
    # raises SEInvalidErrorCatalogException (erp_models.errors.catalogs.exceptions) when the catalogue cannot be loaded, logged at ERROR before

Module erp_platform.api.exception_handlers.problem_handler: class ProblemHandler  # ClassVars and __init__(self, problem_service: ProblemService, logger: Optional[Logger] = None) unchanged
  def register(self, app: FastAPI) -> None
  async def _respond(self, code: str, status: int) -> JSONResponse  # awaits self.problem_service.problem(code, status)
  async def handle_http / handle_validation / handle_unexpected(self, request: Request, error: Exception) -> JSONResponse  # same answers as before

backend/platform/conf/catalogs/error_codes.yaml gains OPERATION-NOT-SUPPORTED-01 (title errors.operation_not_supported_01.title, why errors.operation_not_supported_01.why, action errors.operation_not_supported_01.action, reference OPERATION-NOT-SUPPORTED-01), copied from backend/models/conf/catalogs/error_codes.yaml.
An SEOperationNotSupportedError reached through the platform app answers 405, application/problem+json, code SEOperationNotSupportedError.CODE (OPERATION-NOT-SUPPORTED-01), body members within {type,title,status,detail,code,action,reference,instance}, never the error message.

Used: OperationNotSupportedHandler(catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) from erp_context.api.problems.operation_not_supported_handler (K01.39); SEOperationNotSupportedError from erp_models.exceptions.errors; ErrorCatalog from erp_models.errors.catalogs.error_catalog; PlatformConfig from erp_models.configuration.platform_config; ContractService (K03), HealthService.get(key: None) and ProblemService.problem(code, status) async (K04).

### <a id="k06"></a>K06: Take platform off the pending lists of the convention rules

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `tests/conventions/helpers.py`
- `tests/conventions/layouts/test_layout_pending.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions` loads; `uv run pytest tests/conventions/layouts -n 2` passes; `tests/conventions/entities` and `tests/conventions/shared_names` fail only on the platform classes that the implementation tasks convert.

**Brief:**

`tests/conventions/helpers.py` says that each ticket that converts a package removes its name from `LAYOUT_PENDING`, which `ENTITY_LAYERS_PENDING` includes; K01.43 converts `platform` to one service and one repository per entity (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), so the layer rules of K01.39 (`tests/conventions/entities/`, `tests/conventions/shared_names/`) must judge it (AC 4).

- Remove `"platform"` from `LAYOUT_PENDING` in `tests/conventions/helpers.py` if it is still there, and update the comment only where it names platform. Leave `devops` in `ENTITY_LAYERS_PENDING` (K01.44 removes it).
- `tests/conventions/layouts/test_layout_pending.py` uses `platform` as the example of a listed package: take the listed name from `LAYOUT_PENDING` itself (the first name, sorted), and skip that one test with a clear reason when the list is empty.
- Change no rule and no other convention test.

Interface: Module erp_platform.api.dependencies (module-level providers, allowed in api/dependencies.py):
  def get_logger(request: Request) -> Logger  # request.app.state.logger
  def get_contract_service(request: Request) -> ContractService  # request.app.state.contract_service
  def get_health_service(request: Request) -> HealthService  # request.app.state.health_service
  def get_problem_service(request: Request) -> ProblemService  # request.app.state.problem_service

Module erp_platform.api.v1.health: router = APIRouter(prefix="/v1/health", tags=["Health"])
  @router.get("", status_code=200, response_model=HealthStatus)
  async def get_health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus
    # health = await service.get(None); None -> raise HTTPException(status_code=404); answers {"status": "ok"} as before; OpenAPI unchanged

Module erp_platform.api.app_factory: class AppFactory  # __init__(self, config: PlatformConfig, logger: Optional[Logger] = None) and @classmethod create(cls) -> FastAPI unchanged
  def build(self) -> FastAPI
    # builds each service once on app.state: logger, contract_service = ContractService(logger=self.logger), health_service = HealthService(self.logger), problem_service = ProblemService(Path(config.error_codes_path), logger=self.logger)
    # ProblemHandler(problem_service, self.logger).register(app)
    # one CompanyContextService(RequestContextStore(), self.logger) shared by CompanyContextMiddleware and the 405 handler
    # app.add_exception_handler(SEOperationNotSupportedError, OperationNotSupportedHandler(ErrorCatalog.load(Path(config.error_codes_path)), context, self.logger))
    # raises SEInvalidErrorCatalogException (erp_models.errors.catalogs.exceptions) when the catalogue cannot be loaded, logged at ERROR before

Module erp_platform.api.exception_handlers.problem_handler: class ProblemHandler  # ClassVars and __init__(self, problem_service: ProblemService, logger: Optional[Logger] = None) unchanged
  def register(self, app: FastAPI) -> None
  async def _respond(self, code: str, status: int) -> JSONResponse  # awaits self.problem_service.problem(code, status)
  async def handle_http / handle_validation / handle_unexpected(self, request: Request, error: Exception) -> JSONResponse  # same answers as before

backend/platform/conf/catalogs/error_codes.yaml gains OPERATION-NOT-SUPPORTED-01 (title errors.operation_not_supported_01.title, why errors.operation_not_supported_01.why, action errors.operation_not_supported_01.action, reference OPERATION-NOT-SUPPORTED-01), copied from backend/models/conf/catalogs/error_codes.yaml.
An SEOperationNotSupportedError reached through the platform app answers 405, application/problem+json, code SEOperationNotSupportedError.CODE (OPERATION-NOT-SUPPORTED-01), body members within {type,title,status,detail,code,action,reference,instance}, never the error message.

Used: OperationNotSupportedHandler(catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) from erp_context.api.problems.operation_not_supported_handler (K01.39); SEOperationNotSupportedError from erp_models.exceptions.errors; ErrorCatalog from erp_models.errors.catalogs.error_catalog; PlatformConfig from erp_models.configuration.platform_config; ContractService (K03), HealthService.get(key: None) and ProblemService.problem(code, status) async (K04).

### <a id="k07"></a>K07: Align the erp-entities bases with the devops copies

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K08](#k08), [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/src/erp_entities/service/base_service.py`
- `backend/shared/entities/src/erp_entities/storage/base_repository.py`

**Done when:** `uv run --package erp-entities pytest backend/shared/entities/tests -n 2`, `uv run mypy backend/shared/entities/src` and `uv run ruff check backend/shared/entities` pass.

**Brief:**

Apply D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, "The bases of erp_entities are aligned with the devops copies") to `BaseService` and `BaseRepository` of erp-entities, taking `backend/devops/src/erp_devops/entities/base_repository.py` and `base_service.py` as the reference (read only, they belong to K01.40):

- Remove the base `__init__`; declare `logger: Logger` as a class-level annotation, listed under `Attributes:` as set by each subclass in its own constructor.
- Replace `_not_supported(operation) -> NoReturn` with `_unsupported(operation) -> SEOperationNotSupportedError`, which logs at ERROR and RETURNS the error, with the devops message text (`Operation {operation!r} is not supported. ` then `Not offered by {name}.`, two source lines, first with `# noqa: E501`).
- The class `Notes:` say that an unsupported operation is `raise self._unsupported("<operation>")`, with `Raises: SEOperationNotSupportedError: Always.` in its docstring, and that a subclass sets `self.logger` in its own `__init__`.
- Keep the open product's own page type (`CursorPage` of `erp_models.paging.cursor_page`) and its own import of the error (`erp_models.exceptions.errors`), and the D576 five abstract async operations (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).

AGENT.md File shape, Docstrings, Messages. The design page docs/technical/architecture/service-and-repository-layers.md is NOT updated here (K01.44 does it).

Interface (the tests and the code meet on it): Module erp_entities.service.base_service (backend/shared/entities/src/erp_entities/service/base_service.py):
class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):
    logger: Logger  # class-level annotation only; the class defines NO __init__ ("__init__" not in BaseService.__dict__)
    def _unsupported(self, operation: str) -> SEOperationNotSupportedError
        # logs self.logger.error("Operation %s is not supported by %s.", operation, type(self).__name__)
        # RETURNS, never raises: SEOperationNotSupportedError(f"Operation {operation!r} is not supported. " f"Not offered by {type(self).__name__}.")
        # e.g. str(NoteService()._unsupported("delete")) == "Operation 'delete' is not supported. Not offered by NoteService."
    @abstractmethod async def create(self, payload: CreateT) -> ResourceT
    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]
    # no _not_supported attribute any more

Module erp_entities.storage.base_repository (backend/shared/entities/src/erp_entities/storage/base_repository.py):
class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):
    logger: Logger  # no __init__
    def _unsupported(self, operation: str) -> SEOperationNotSupportedError  # same log and message as above, with the repository's class name
    @abstractmethod async def create(self, payload: CreateT) -> RecordT
    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]

Imports kept by the open product: SEOperationNotSupportedError from erp_models.exceptions.errors; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload.
Each docstring of an operation lists `Raises: SEOperationNotSupportedError: If the entity does not support this operation.`; an unsupported operation of a subclass has `Raises: SEOperationNotSupportedError: Always.`

Test helpers (tests only, one class per file):
- tests/service/note_service.py: class NoteService(BaseService[str, int, str, str, NoPayload]) with def __init__(self, logger: Optional[Logger] = None) -> None (self.logger = logger if logger else getLogger(__name__); self.notes: Dict[int, str]); delete is `raise self._unsupported("delete")`.
- tests/service/settings_service.py: class SettingsService (single resource, get(None)), same constructor shape.
- tests/storage/note_repository.py: class NoteRepository(BaseRepository[str, int, str, str, NoPayload]), same constructor shape; delete is `raise self._unsupported("delete")`.

### <a id="k08"></a>K08: erp-entities README and graph after the alignment

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 3 | [K07](#k07) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/entities/README.md`
- `backend/shared/entities/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/entities` prints nothing and `grep -n _not_supported backend/shared/entities/README.md` finds nothing.

**Brief:**

Update `backend/shared/entities/README.md` to the aligned bases of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), with D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) for the five operations (TKT-29, the `readme` skill):

- Replace every mention of `_not_supported` (How it works step 4, the Code graph prose, the usage example near line 139) with `_unsupported(operation)`, which logs at ERROR and returns the `SEOperationNotSupportedError` that the operation raises: `raise self._unsupported("delete")`, with `Raises: SEOperationNotSupportedError: Always.`.
- Say that the bases have no `__init__` and that each subclass sets `self.logger` in its own constructor, whose last parameter is `logger: Optional[Logger] = None`; update the usage example accordingly.
- Say that the open product keeps its own page type (`CursorPage` of erp_models) and its own import of the error, while devops keeps its own copies (D388), and that the shape is the devops one.
- Keep the Mermaid diagram in step, and redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/entities`.

Do not touch `backend/shared/README.md` or `backend/README.md` (containers, redrawn at integration) nor the design page docs/technical/architecture/service-and-repository-layers.md (K01.44).

### <a id="k09"></a>K09: Platform storage: ContractRepository and ProblemRepository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K02](#k02), [K07](#k07) | [K10](#k10), [K11](#k11), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/storage/contracts/contract_repository.py`
- `backend/platform/src/erp_platform/storage/contracts/open_api_document_repository.py`
- `backend/platform/src/erp_platform/storage/contracts/__init__.py`
- `backend/platform/src/erp_platform/storage/problems/__init__.py`
- `backend/platform/src/erp_platform/storage/problems/problem_repository.py`
- `backend/platform/src/erp_platform/storage/problems/exceptions/__init__.py`
- `backend/platform/src/erp_platform/storage/problems/exceptions/error_code_storage_errors.py`
- `backend/platform/src/erp_platform/storage/catalogs/__init__.py`
- `backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py`
- `backend/platform/src/erp_platform/storage/catalogs/exceptions/__init__.py`
- `backend/platform/src/erp_platform/storage/catalogs/exceptions/error_code_storage_errors.py`
- `backend/platform/pyproject.toml`
- `uv.lock`

**Done when:** `uv run --package platform pytest backend/platform/tests/storage -n 2`, `uv run ruff check backend/platform/src/erp_platform/storage` and `uv run mypy backend/platform/src/erp_platform/storage` pass.

**Brief:**

Build the platform storage as 2 repositories, one `<Entity>Repository` per entity on `BaseRepository` of erp-entities (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), in the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md):

- `ContractRepository` replaces `OpenApiDocumentRepository` (delete `open_api_document_repository.py`): its read logic moves to the private sync `_read_file(path)`, called by `async read(key)` through `asyncio.to_thread`, with the same messages and logs.
- `ProblemRepository` replaces `ErrorCodeRepository` in `storage/problems/` (delete the `storage/catalogs/` package): its load logic moves to the private sync `_load()`, called by `async read(None)` through `asyncio.to_thread`. Move `SEErrorCodeStorageError` and `SEErrorCodeCatalogUnreadableError` unchanged to `storage/problems/exceptions/error_code_storage_errors.py`, re-exported by a sorted `__all__`.
- Each class has its own `__init__` ending with `logger: Optional[Logger] = None`; every other operation is `raise self._unsupported("<operation>")` with `Raises: SEOperationNotSupportedError: Always.`, and the class `Notes:` list the unsupported operations. No public method beyond the five.

The services still import the old classes until K10 and K11 run; that is expected. AGENT.md layering: storage imports only models and erp_entities.

Interface (the tests and the code meet on it): Module erp_platform.storage.contracts.contract_repository (backend/platform/src/erp_platform/storage/contracts/contract_repository.py):
class ContractRepository(BaseRepository[Dict[str, JsonValue], Path, NoPayload, NoPayload, NoPayload]):  # BaseRepository of erp_entities.storage.base_repository
    def __init__(self, logger: Optional[Logger] = None) -> None  # self.logger = logger if logger else getLogger(__name__)
    def _read_file(self, path: Path) -> Dict[str, JsonValue]  # private sync blocking helper, behaviour and messages of the old OpenApiDocumentRepository.read
    async def create(self, payload: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported("create")
    async def read(self, key: Path) -> Optional[Dict[str, JsonValue]]  # return await asyncio.to_thread(self._read_file, key); never None; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when the file is missing, is not UTF-8 JSON or its top level is not an object
    async def update(self, key: Path, change: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported("update")
    async def delete(self, key: Path) -> None  # raise self._unsupported("delete"); the file is untouched
    async def list(self, query: NoPayload) -> List[Dict[str, JsonValue]]  # raise self._unsupported("list")
Removed: erp_platform.storage.contracts.open_api_document_repository.OpenApiDocumentRepository.

Module erp_platform.storage.problems.problem_repository (backend/platform/src/erp_platform/storage/problems/problem_repository.py):
class ProblemRepository(BaseRepository[ErrorCatalog, None, NoPayload, NoPayload, NoPayload]):
    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None  # attributes path (Path), logger (Logger)
    def _load(self) -> ErrorCatalog  # private sync: ErrorCatalog.load(self.path); on SEInvalidErrorCatalogException or pydantic ValidationError logs ERROR (type name only) and raises SEErrorCodeCatalogUnreadableError from error
    async def create(self, payload: NoPayload) -> ErrorCatalog  # raise self._unsupported("create")
    async def read(self, key: None) -> Optional[ErrorCatalog]  # return await asyncio.to_thread(self._load); raises SEErrorCodeCatalogUnreadableError
    async def update(self, key: None, change: NoPayload) -> ErrorCatalog  # unsupported
    async def delete(self, key: None) -> None  # unsupported
    async def list(self, query: NoPayload) -> List[ErrorCatalog]  # unsupported
Package erp_platform.storage.problems.exceptions (file error_code_storage_errors.py, re-exported by __init__.py): class SEErrorCodeStorageError(Exception); class SEErrorCodeCatalogUnreadableError(SEErrorCodeStorageError). Moved unchanged from erp_platform.storage.catalogs.exceptions; erp_platform.storage.catalogs is removed.

Other imports: ErrorCatalog from erp_models.errors.catalogs.error_catalog; SEInvalidErrorCatalogException from erp_models.errors.catalogs.exceptions; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.
Unsupported operations log at ERROR "Operation %s is not supported by %s." (from the base) and raise SEOperationNotSupportedError("Operation '&lt;op>' is not supported. Not offered by &lt;Class>."). Declare the dependency the new repositories need (plan change approved by the person on 2026-12-01): add "erp-entities" to [project].dependencies of backend/platform/pyproject.toml and `erp-entities = { workspace = true }` to its [tool.uv.sources], then run `uv lock` so uv.lock records it, and `uv sync`.

### <a id="k10"></a>K10: ContractService on BaseService, with the comparator as private methods

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K03](#k03), [K09](#k09) | [K12](#k12), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/service/contracts/contract_service.py`
- `backend/platform/src/erp_platform/service/contracts/contract_comparator.py`

**Done when:** `uv run --package platform pytest backend/platform/tests/service/contracts backend/platform/tests/contracts -n 2`, `uv run ruff check backend/platform/src/erp_platform/service/contracts` and `uv run mypy backend/platform/src/erp_platform/service/contracts` pass.

**Brief:**

Rebuild `ContractService` as one `<Entity>Service` on `BaseService` of erp-entities (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) in the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md):

- Move every ClassVar and private method of `ContractComparator` into `ContractService` unchanged, its public `compare` becoming the private `_compare`; delete `contract_comparator.py`, so no collaborator class remains (AC 7).
- The constructor takes `contracts: Optional[ContractRepository] = None` (attribute `contracts`, built by default with the service's logger) and ends with `logger: Optional[Logger] = None`.
- `check` becomes `async` and awaits `self.contracts.read(...)`; it is a command beyond the five, listed in the class `Notes:` with the five unsupported operations (each `raise self._unsupported("<op>")`, `Raises: SEOperationNotSupportedError: Always.`). Keep the existing `Notes:` (no export, JSON equality, additions pass, REQ-T05-05) and the log lines.
- Comparison is pure CPU on dictionaries, so it stays sync; the file reads go through the repository's `asyncio.to_thread`.

Interface (the tests and the code meet on it): Module erp_platform.service.contracts.contract_service (backend/platform/src/erp_platform/service/contracts/contract_service.py):
class ContractService(BaseService[ContractReport, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service
    PATHS, COMPONENTS, SCHEMAS, PROPERTIES, ITEMS, PARAMETERS: ClassVar[str]; TYPE_KEYWORDS, HTTP_METHODS: ClassVar[Tuple[str, ...]]  # moved from ContractComparator, same values
    def __init__(self, contracts: Optional[ContractRepository] = None, logger: Optional[Logger] = None) -> None
        # self.logger = logger if logger else getLogger(__name__); self.contracts = contracts if contracts else ContractRepository(self.logger)
    private sync helpers moved from ContractComparator, same bodies: _dict_of, _child, _pointer, _parameters_of, _compare_operation, _compare_path_item, _compare_paths, _compare_node, _compare_schemas, and
    def _compare(self, baseline: Dict[str, JsonValue], current: Dict[str, JsonValue]) -> List[ContractChange]  # was ContractComparator.compare: breaking changes sorted by (location, kind.value)
    async def create(self, payload: NoPayload) -> ContractReport  # raise self._unsupported("create")
    async def get(self, key: None) -> Optional[ContractReport]  # raise self._unsupported("get")
    async def update(self, key: None, change: NoPayload) -> ContractReport  # unsupported
    async def delete(self, key: None) -> None  # unsupported
    async def list(self, query: NoPayload) -> CursorPage[ContractReport]  # unsupported
    async def check(self, generated: Dict[str, JsonValue], document_path: Path, baseline_path: Optional[Path]) -> ContractReport
        # command beyond the five, listed in the class Notes; committed = await self.contracts.read(document_path); stale = committed != generated; breaking changes = self._compare(baseline, committed) when baseline_path is given; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when a document cannot be read (or read returns None)
Removed: erp_platform.service.contracts.contract_comparator.ContractComparator.

Used from K02: erp_platform.storage.contracts.contract_repository.ContractRepository(logger: Optional[Logger] = None), async read(key: Path) -> Optional[Dict[str, JsonValue]].
Models: ContractChange from erp_models.outputs.contracts.contract_change; ContractReport (stale, breaking_changes, passed) from erp_models.outputs.contracts.contract_report; ContractChangeKind from erp_models.outputs.contracts.enums; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.

### <a id="k11"></a>K11: HealthService and ProblemService on BaseService

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K04](#k04), [K09](#k09) | [K12](#k12), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/service/health/health_service.py`
- `backend/platform/src/erp_platform/service/problems/problem_service.py`

**Done when:** `uv run --package platform pytest backend/platform/tests/service/health backend/platform/tests/service/problems -n 2`, `uv run ruff check backend/platform/src/erp_platform/service` and `uv run mypy backend/platform/src/erp_platform/service` pass.

**Brief:**

Rebuild the platform's health and problem services, each one `<Entity>Service` on `BaseService` of erp-entities (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), in the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md). Problem bodies stay problem+json built from catalogue keys only (REQ-T05-03, docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md).

- `HealthService`: the single resource is answered by `async get(None)`, which replaces `check`; the other four are `raise self._unsupported("<op>")`, listed in `Notes:`.
- `ProblemService`: no I/O in the constructor any more. It takes `problems: Optional[ProblemRepository] = None` (attribute `problems`, built by default on `error_codes_path` with the service's logger) and keeps the loaded catalogue in `catalog`. `problem(code, status)` becomes an async command beyond the five, listed in `Notes:` with the five unsupported operations. Keep its messages, its `SEProblemUnknownCodeError` and its Notes about free text.

AGENT.md: logs at each level that applies, ERROR before raising, docstrings with `Raises:`. Leave `service/problems/exceptions/` unchanged.

Interface (the tests and the code meet on it): Module erp_platform.service.health.health_service (backend/platform/src/erp_platform/service/health/health_service.py):
class HealthService(BaseService[HealthStatus, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service
    def __init__(self, logger: Optional[Logger] = None) -> None
    async def create(self, payload: NoPayload) -> HealthStatus  # raise self._unsupported("create")
    async def get(self, key: None) -> Optional[HealthStatus]  # HealthStatus(status=HealthState.OK), logs DEBUG; single resource answered by get(None)
    async def update(self, key: None, change: NoPayload) -> HealthStatus  # unsupported
    async def delete(self, key: None) -> None  # unsupported
    async def list(self, query: NoPayload) -> CursorPage[HealthStatus]  # unsupported
    # no check() method any more

Module erp_platform.service.problems.problem_service (backend/platform/src/erp_platform/service/problems/problem_service.py):
class ProblemService(BaseService[ProblemDetails, str, NoPayload, NoPayload, NoPayload]):
    def __init__(self, error_codes_path: Path, problems: Optional[ProblemRepository] = None, logger: Optional[Logger] = None) -> None
        # attributes: error_codes_path (Path); logger; problems = problems if problems else ProblemRepository(error_codes_path, self.logger); catalog: Optional[ErrorCatalog] = None. No I/O in the constructor.
    async def create(self, payload: NoPayload) -> ProblemDetails  # unsupported
    async def get(self, key: str) -> Optional[ProblemDetails]  # unsupported
    async def update(self, key: str, change: NoPayload) -> ProblemDetails  # unsupported
    async def delete(self, key: str) -> None  # unsupported
    async def list(self, query: NoPayload) -> CursorPage[ProblemDetails]  # unsupported
    async def problem(self, code: str, status: int) -> ProblemDetails
        # command beyond the five, listed in Notes; loads the catalogue once (self.catalog = await self.problems.read(None)) and keeps it; returns ProblemDetails(title=entry.title, status=status, detail=entry.why, code=code)
        # raises SEProblemUnknownCodeError (erp_platform.service.problems.exceptions) for a code not in the catalogue (logged ERROR); SEErrorCodeCatalogUnreadableError (erp_platform.storage.problems.exceptions) propagates when the catalogue cannot be read

Used from K02: erp_platform.storage.problems.problem_repository.ProblemRepository(path: Path, logger: Optional[Logger] = None), async read(key: None) -> Optional[ErrorCatalog].
Models: HealthStatus from erp_models.schema.responses.health.health_status; HealthState from erp_models.schema.responses.health.enums; ProblemDetails from erp_models.schema.responses.problems.problem_details; ErrorCatalog from erp_models.errors.catalogs.error_catalog; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.

### <a id="k12"></a>K12: Platform api: one provider per service, get(None), the 405 handler

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K05](#k05), [K06](#k06), [K10](#k10), [K11](#k11), [K14](#k14) | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/api/dependencies.py`
- `backend/platform/src/erp_platform/api/app_factory.py`
- `backend/platform/src/erp_platform/api/v1/health.py`
- `backend/platform/src/erp_platform/api/exception_handlers/problem_handler.py`
- `backend/platform/conf/catalogs/error_codes.yaml`

**Done when:** `uv run --package platform pytest backend/platform/tests -n 2` (including `tests/contracts`, so openapi.json is unchanged), `uv run pytest tests/conventions -n 2`, `uv run ruff check backend/platform` and `uv run mypy backend/platform/src` pass; `git diff --exit-code backend/platform/openapi.json bruno/platform` shows no change.

**Brief:**

Wire the platform api in the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, Wiring) and D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), keeping every error problem+json (REQ-T05-03, docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md). The API page is docs/technical/interfaces/api.md.

- `api/dependencies.py`: one `get_<entity>_service(request)` per service (contract, health, problem), reading `request.app.state.<entity>_service`, plus `get_logger`.
- `api/app_factory.py`: build the three services once on `app.state`. Register the K01.39 handler `OperationNotSupportedHandler` of erp_context for `SEOperationNotSupportedError` (405), on the platform's `ErrorCatalog` loaded with `ErrorCatalog.load(Path(config.error_codes_path))`, as the refusal catalogue already is. Share one `CompanyContextService` between it and the middleware. Update the `Notes:` and the docstring of `build`.
- `conf/catalogs/error_codes.yaml`: add the `OPERATION-NOT-SUPPORTED-01` entry with the keys of `backend/models/conf/catalogs/error_codes.yaml`, whose front-end texts K01.39 added.
- `api/v1/health.py`: `await service.get(None)`, with a `None` answered 404 (D576).
- `api/exception_handlers/problem_handler.py`: await the now async `problem_service.problem`.

The committed `backend/platform/openapi.json` and `bruno/platform/` must not change (AC 11): add no route, keep the response models and tags. Then run the convention tests that K06 turned on for platform and fix what they find in `backend/platform/src` within your files; report anything outside them in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Module erp_platform.api.dependencies (module-level providers, allowed in api/dependencies.py):
  def get_logger(request: Request) -> Logger  # request.app.state.logger
  def get_contract_service(request: Request) -> ContractService  # request.app.state.contract_service
  def get_health_service(request: Request) -> HealthService  # request.app.state.health_service
  def get_problem_service(request: Request) -> ProblemService  # request.app.state.problem_service

Module erp_platform.api.v1.health: router = APIRouter(prefix="/v1/health", tags=["Health"])
  @router.get("", status_code=200, response_model=HealthStatus)
  async def get_health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus
    # health = await service.get(None); None -> raise HTTPException(status_code=404); answers {"status": "ok"} as before; OpenAPI unchanged

Module erp_platform.api.app_factory: class AppFactory  # __init__(self, config: PlatformConfig, logger: Optional[Logger] = None) and @classmethod create(cls) -> FastAPI unchanged
  def build(self) -> FastAPI
    # builds each service once on app.state: logger, contract_service = ContractService(logger=self.logger), health_service = HealthService(self.logger), problem_service = ProblemService(Path(config.error_codes_path), logger=self.logger)
    # ProblemHandler(problem_service, self.logger).register(app)
    # one CompanyContextService(RequestContextStore(), self.logger) shared by CompanyContextMiddleware and the 405 handler
    # app.add_exception_handler(SEOperationNotSupportedError, OperationNotSupportedHandler(ErrorCatalog.load(Path(config.error_codes_path)), context, self.logger))
    # raises SEInvalidErrorCatalogException (erp_models.errors.catalogs.exceptions) when the catalogue cannot be loaded, logged at ERROR before

Module erp_platform.api.exception_handlers.problem_handler: class ProblemHandler  # ClassVars and __init__(self, problem_service: ProblemService, logger: Optional[Logger] = None) unchanged
  def register(self, app: FastAPI) -> None
  async def _respond(self, code: str, status: int) -> JSONResponse  # awaits self.problem_service.problem(code, status)
  async def handle_http / handle_validation / handle_unexpected(self, request: Request, error: Exception) -> JSONResponse  # same answers as before

backend/platform/conf/catalogs/error_codes.yaml gains OPERATION-NOT-SUPPORTED-01 (title errors.operation_not_supported_01.title, why errors.operation_not_supported_01.why, action errors.operation_not_supported_01.action, reference OPERATION-NOT-SUPPORTED-01), copied from backend/models/conf/catalogs/error_codes.yaml.
An SEOperationNotSupportedError reached through the platform app answers 405, application/problem+json, code SEOperationNotSupportedError.CODE (OPERATION-NOT-SUPPORTED-01), body members within {type,title,status,detail,code,action,reference,instance}, never the error message.

Used: OperationNotSupportedHandler(catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) from erp_context.api.problems.operation_not_supported_handler (K01.39); SEOperationNotSupportedError from erp_models.exceptions.errors; ErrorCatalog from erp_models.errors.catalogs.error_catalog; PlatformConfig from erp_models.configuration.platform_config; ContractService (K03), HealthService.get(key: None) and ProblemService.problem(code, status) async (K04).

### <a id="k13"></a>K13: platform README, graph and API page

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 8 | [K12](#k12) | none |

**Files** (only this task may change them in its wave):

- `backend/platform/README.md`
- `backend/platform/.graphify/`
- `docs/technical/interfaces/api.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing; `uv run pytest tests/layout/test_repository_paths.py -n 2` passes; `grep -nE "ContractComparator|OpenApiDocumentRepository|ErrorCodeRepository" backend/platform/README.md docs/technical/interfaces/api.md` finds nothing.

**Brief:**

Update the platform documentation after its conversion (TKT-29, the `readme` skill), from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) and REQ-T05-03 (docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md):

- `backend/platform/README.md`: replace `ContractComparator`, `OpenApiDocumentRepository`, `ErrorCodeRepository`, `storage/catalogs/` and the sync `check`/`problem` with the 3 services (`ContractService` with the comparison as private methods and its `check` command, `HealthService` answering `get(None)`, `ProblemService` with its `problem` command) and the 2 repositories (`ContractRepository`, `ProblemRepository`). Describe the providers of `api/dependencies.py`, the 405 problem+json answer of `SEOperationNotSupportedError` registered by the factory, and the `OPERATION-NOT-SUPPORTED-01` catalogue entry. Update the How it works steps with links to each file, the Mermaid diagram and the Structure tree. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`.
- `docs/technical/interfaces/api.md` ("How a service is served" note): state that `platform` answers through `ContractService`, `HealthService` and `ProblemService`, `GET /v1/health` through `get(None)`, and that its factory registers the 405 handler. Name no removed class, and change nothing about openapi.json or the Bruno collection, which stay the same.

Do not touch `backend/README.md` (a container, redrawn at integration) or any page of `docs/specs/`.

### <a id="k14"></a>K14: Convention tests use a package still pending its layout

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K06](#k06), [K15](#k15) | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entities/test_entity_layer_scanner.py`
- `tests/conventions/entities/test_entity_layers.py`
- `tests/conventions/shared_names/test_shared_name_scanner.py`

**Done when:** `uv run pytest tests/conventions/entities tests/conventions/shared_names -n 2` passes; `uv run ruff check` and `uv run ruff format --check` on the three files pass.

**Brief:**

K06 of ticket T1.43 (docs/tickets/T1.43/TICKET.md) took `platform` off LAYOUT_PENDING and ENTITY_LAYERS_PENDING handling in tests/conventions/helpers.py (plan change approved by the person on 2026-12-01). These three convention test files still build a fake service named `platform` as their example of a package that waits for its layout, so six cases fail: test_entity_layer_scanner.py::test_a_broken_service_whose_name_is_layout_pending_is_skipped (4 cases), test_entity_layers.py::test_the_repository_follows_the_rule[stray_layer_files] and test_shared_name_scanner.py::test_a_package_pending_the_layout_is_skipped. Change the example name in each to a package that is still listed in the pending set the test reads (read tests/conventions/helpers.py; e.g. `devops` if it is still in ENTITY_LAYERS_PENDING or LAYOUT_PENDING), or read the name from that set instead of hard-coding it, so the tests keep checking the same rule. Do not change tests/conventions/helpers.py or any rule.

### <a id="k15"></a>K15: Platform entity folders named after their entity

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K02](#k02), [K03](#k03), [K04](#k04), [K09](#k09), [K10](#k10), [K11](#k11) | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/service/contract/__init__.py`
- `backend/platform/src/erp_platform/service/contract/contract_service.py`
- `backend/platform/src/erp_platform/service/contracts/__init__.py`
- `backend/platform/src/erp_platform/service/contracts/contract_service.py`
- `backend/platform/src/erp_platform/service/problem/__init__.py`
- `backend/platform/src/erp_platform/service/problem/exceptions/__init__.py`
- `backend/platform/src/erp_platform/service/problem/exceptions/problem_errors.py`
- `backend/platform/src/erp_platform/service/problem/problem_service.py`
- `backend/platform/src/erp_platform/service/problems/__init__.py`
- `backend/platform/src/erp_platform/service/problems/exceptions/__init__.py`
- `backend/platform/src/erp_platform/service/problems/exceptions/problem_errors.py`
- `backend/platform/src/erp_platform/service/problems/problem_service.py`
- `backend/platform/src/erp_platform/storage/contract/__init__.py`
- `backend/platform/src/erp_platform/storage/contract/contract_repository.py`
- `backend/platform/src/erp_platform/storage/contracts/__init__.py`
- `backend/platform/src/erp_platform/storage/contracts/contract_repository.py`
- `backend/platform/src/erp_platform/storage/problem/__init__.py`
- `backend/platform/src/erp_platform/storage/problem/exceptions/__init__.py`
- `backend/platform/src/erp_platform/storage/problem/exceptions/error_code_storage_errors.py`
- `backend/platform/src/erp_platform/storage/problem/problem_repository.py`
- `backend/platform/src/erp_platform/storage/problems/__init__.py`
- `backend/platform/src/erp_platform/storage/problems/exceptions/__init__.py`
- `backend/platform/src/erp_platform/storage/problems/exceptions/error_code_storage_errors.py`
- `backend/platform/src/erp_platform/storage/problems/problem_repository.py`
- `backend/platform/tests/service/contract/contract_service/conftest.py`
- `backend/platform/tests/service/contract/contract_service/helpers.py`
- `backend/platform/tests/service/contract/contract_service/test_comparison.py`
- `backend/platform/tests/service/contract/contract_service/test_contract_service.py`
- `backend/platform/tests/service/contract/contract_service/test_unsupported_operations.py`
- `backend/platform/tests/service/contracts/contract_service/conftest.py`
- `backend/platform/tests/service/contracts/contract_service/helpers.py`
- `backend/platform/tests/service/contracts/contract_service/test_comparison.py`
- `backend/platform/tests/service/contracts/contract_service/test_contract_service.py`
- `backend/platform/tests/service/contracts/contract_service/test_unsupported_operations.py`
- `backend/platform/tests/service/problem/problem_service/test_problem_service.py`
- `backend/platform/tests/service/problem/problem_service/test_unsupported_operations.py`
- `backend/platform/tests/service/problems/problem_service/test_problem_service.py`
- `backend/platform/tests/service/problems/problem_service/test_unsupported_operations.py`
- `backend/platform/tests/storage/contract/contract_repository/test_contract_repository.py`
- `backend/platform/tests/storage/contract/contract_repository/test_unsupported_operations.py`
- `backend/platform/tests/storage/contracts/contract_repository/test_contract_repository.py`
- `backend/platform/tests/storage/contracts/contract_repository/test_unsupported_operations.py`
- `backend/platform/tests/storage/problem/problem_repository/test_problem_repository.py`
- `backend/platform/tests/storage/problem/problem_repository/test_unsupported_operations.py`
- `backend/platform/tests/storage/problems/problem_repository/test_problem_repository.py`
- `backend/platform/tests/storage/problems/problem_repository/test_unsupported_operations.py`
- `backend/platform/src/erp_platform/api/app_factory.py`
- `backend/platform/src/erp_platform/api/exception_handlers/problem_handler.py`
- `backend/platform/tests/contracts/test_real_document_changes.py`
- `backend/platform/tests/contracts/conftest.py`
- `backend/platform/tests/contracts/test_contract_baseline.py`
- `backend/platform/tests/api/test_app_factory.py`
- `backend/platform/tests/api/exception_handlers/test_problem_handler.py`

**Done when:** `uv run pytest tests/conventions/entities -n 2` passes for the stray_layer_files rule on platform; `uv run --package platform pytest backend/platform/tests -n 2`, `uv run ruff check backend/platform` and `uv run mypy backend/platform/src` pass; `ls backend/platform/src/erp_platform/service backend/platform/src/erp_platform/storage` shows no contracts/ or problems/ folder.

**Brief:**

Ticket T1.43 (docs/tickets/T1.43/TICKET.md), plan change approved by the person on 2026-12-01. K06 took platform off ENTITY_LAYERS_PENDING, so tests/conventions/entities (EntityLayerScanner) now checks platform: it wants service/&lt;entity>/&lt;entity>_service.py and storage/&lt;entity>/&lt;entity>_repository.py, the folder named after the entity. Move backend/platform/src/erp_platform/service/contracts/ to service/contract/, service/problems/ to service/problem/, storage/contracts/ to storage/contract/ and storage/problems/ to storage/problem/ (git mv, keeping every file name and its exceptions/ sub-package), and their tests backend/platform/tests/service/contracts/ → tests/service/contract/, tests/service/problems/ → tests/service/problem/, tests/storage/contracts/ → tests/storage/contract/, tests/storage/problems/ → tests/storage/problem/. Rewrite every import (erp_platform.service.contracts → erp_platform.service.contract, …problems → …problem, same for storage; tests.service.contracts → tests.service.contract, etc.) in the files listed, including api/app_factory.py, api/exception_handlers/problem_handler.py, tests/contracts/ and tests/api/. Remove the old folders entirely (no redundancy). Change no behaviour and no class name. Do not change tests/conventions or its pending lists. Interface: modules move, classes and signatures stay. erp_platform.service.contract.contract_service.ContractService, erp_platform.service.problem.problem_service.ProblemService (with erp_platform.service.problem.exceptions), erp_platform.storage.contract.contract_repository.ContractRepository, erp_platform.storage.problem.problem_repository.ProblemRepository (with erp_platform.storage.problem.exceptions); the old modules erp_platform.service.contracts, erp_platform.service.problems, erp_platform.storage.contracts and erp_platform.storage.problems no longer exist.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the aligned erp-entities bases (D578)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/entities/tests/service/test_base_service.py",
      "backend/shared/entities/tests/service/note_service.py",
      "backend/shared/entities/tests/service/settings_service.py",
      "backend/shared/entities/tests/storage/test_base_repository.py",
      "backend/shared/entities/tests/storage/note_repository.py",
      "backend/shared/entities/tests/test_package.py"
    ],
    "brief": "Rewrite the tests of the erp-entities bases so that they pin the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), which aligns `BaseService` and `BaseRepository` of `erp_entities` with the devops copies (`backend/devops/src/erp_devops/entities/base_repository.py` is the reference; read it, do not change it). D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) gives the five operations.\n\nWhat the tests must assert (see the pinned interface):\n- Neither base defines `__init__` (`\"__init__\" not in BaseService.__dict__`, same for BaseRepository), and neither has `_not_supported` any more.\n- `_unsupported(operation)` RETURNS (does not raise) an `SEOperationNotSupportedError` whose `str()` is exactly `Operation 'delete' is not supported. Not offered by NoteService.` (the class name of the subclass), and logs one `ERROR` record. Use caplog.\n- An unsupported operation of a subclass, whose body is `raise self._unsupported(\"delete\")`, raises `SEOperationNotSupportedError` and logs at ERROR.\n- The logger is set by each subclass in its own constructor: `NoteService().logger.name` is the module of the helper class (no longer `BaseService.__module__`), and a given logger is kept.\n- Keep the existing tests that still hold: abstract bases cannot be instantiated, a subclass leaving one of the five abstract cannot be instantiated, the type parameters are named and the key is `Hashable`, the five operations are coroutine functions, `list` of a service returns a `CursorPage` of erp_models and of a repository a `List`.\n- Update the helper classes `NoteService`, `SettingsService` and `NoteRepository` to the new shape: their own `__init__(self, logger: Optional[Logger] = None)` setting `self.logger = logger if logger else getLogger(__name__)` (no `super().__init__`), and `raise self._unsupported(\"...\")` for every unsupported operation. Touch `test_package.py` only if it asserts the old shape.\n\nRules: AGENT.md \"Tests\" (one Test class per file, sentence names, no mocks, `pytest.raises(SEOperationNotSupportedError)`), one class per file. Do not change `src/`.\n\nInterface (the tests and the code meet on it): Module erp_entities.service.base_service (backend/shared/entities/src/erp_entities/service/base_service.py):\nclass BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):\n    logger: Logger  # class-level annotation only; the class defines NO __init__ (\"__init__\" not in BaseService.__dict__)\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError\n        # logs self.logger.error(\"Operation %s is not supported by %s.\", operation, type(self).__name__)\n        # RETURNS, never raises: SEOperationNotSupportedError(f\"Operation {operation!r} is not supported. \" f\"Not offered by {type(self).__name__}.\")\n        # e.g. str(NoteService()._unsupported(\"delete\")) == \"Operation 'delete' is not supported. Not offered by NoteService.\"\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]\n    # no _not_supported attribute any more\n\nModule erp_entities.storage.base_repository (backend/shared/entities/src/erp_entities/storage/base_repository.py):\nclass BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):\n    logger: Logger  # no __init__\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError  # same log and message as above, with the repository's class name\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]\n\nImports kept by the open product: SEOperationNotSupportedError from erp_models.exceptions.errors; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload.\nEach docstring of an operation lists `Raises: SEOperationNotSupportedError: If the entity does not support this operation.`; an unsupported operation of a subclass has `Raises: SEOperationNotSupportedError: Always.`\n\nTest helpers (tests only, one class per file):\n- tests/service/note_service.py: class NoteService(BaseService[str, int, str, str, NoPayload]) with def __init__(self, logger: Optional[Logger] = None) -> None (self.logger = logger if logger else getLogger(__name__); self.notes: Dict[int, str]); delete is `raise self._unsupported(\"delete\")`.\n- tests/service/settings_service.py: class SettingsService (single resource, get(None)), same constructor shape.\n- tests/storage/note_repository.py: class NoteRepository(BaseRepository[str, int, str, str, NoPayload]), same constructor shape; delete is `raise self._unsupported(\"delete\")`.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/entities/tests` loads every file; `uv run --package erp-entities pytest backend/shared/entities/tests -n 2` fails only on the behaviours the bases do not have yet (no `_unsupported`, base `__init__` still present).",
    "interface": "Module erp_entities.service.base_service (backend/shared/entities/src/erp_entities/service/base_service.py):\nclass BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):\n    logger: Logger  # class-level annotation only; the class defines NO __init__ (\"__init__\" not in BaseService.__dict__)\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError\n        # logs self.logger.error(\"Operation %s is not supported by %s.\", operation, type(self).__name__)\n        # RETURNS, never raises: SEOperationNotSupportedError(f\"Operation {operation!r} is not supported. \" f\"Not offered by {type(self).__name__}.\")\n        # e.g. str(NoteService()._unsupported(\"delete\")) == \"Operation 'delete' is not supported. Not offered by NoteService.\"\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]\n    # no _not_supported attribute any more\n\nModule erp_entities.storage.base_repository (backend/shared/entities/src/erp_entities/storage/base_repository.py):\nclass BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):\n    logger: Logger  # no __init__\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError  # same log and message as above, with the repository's class name\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]\n\nImports kept by the open product: SEOperationNotSupportedError from erp_models.exceptions.errors; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload.\nEach docstring of an operation lists `Raises: SEOperationNotSupportedError: If the entity does not support this operation.`; an unsupported operation of a subclass has `Raises: SEOperationNotSupportedError: Always.`\n\nTest helpers (tests only, one class per file):\n- tests/service/note_service.py: class NoteService(BaseService[str, int, str, str, NoPayload]) with def __init__(self, logger: Optional[Logger] = None) -> None (self.logger = logger if logger else getLogger(__name__); self.notes: Dict[int, str]); delete is `raise self._unsupported(\"delete\")`.\n- tests/service/settings_service.py: class SettingsService (single resource, get(None)), same constructor shape.\n- tests/storage/note_repository.py: class NoteRepository(BaseRepository[str, int, str, str, NoPayload]), same constructor shape; delete is `raise self._unsupported(\"delete\")`.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the platform repositories: contracts and problems",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/platform/tests/storage/contracts/test_open_api_document_repository.py",
      "backend/platform/tests/storage/contracts/contract_repository/test_contract_repository.py",
      "backend/platform/tests/storage/contracts/contract_repository/test_unsupported_operations.py",
      "backend/platform/tests/storage/catalogs/test_error_code_repository.py",
      "backend/platform/tests/storage/problems/problem_repository/test_problem_repository.py",
      "backend/platform/tests/storage/problems/problem_repository/test_unsupported_operations.py"
    ],
    "brief": "Write the tests of the two repositories that the platform storage becomes, one `<Entity>Repository` per entity on `BaseRepository` of erp-entities, as D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) set.\n\n- Move the cases of `backend/platform/tests/storage/contracts/test_open_api_document_repository.py` (which you delete) to `contract_repository/test_contract_repository.py`, made async: `await ContractRepository().read(path)` reads a JSON object with its key order and raises `SEOpenApiDocumentUnreadableError` for a missing file, a non-UTF-8 or non-JSON file and a top level that is not an object; messages and logs never quote the file content. Assert `read` is a coroutine function.\n- Move the cases of `backend/platform/tests/storage/catalogs/test_error_code_repository.py` (which you delete) to `problem_repository/test_problem_repository.py`, made async: `await ProblemRepository(path).read(None)` returns the validated `ErrorCatalog` of `backend/platform/conf/catalogs/error_codes.yaml`, and raises `SEErrorCodeCatalogUnreadableError` (imported from `erp_platform.storage.problems.exceptions`) for a missing or invalid file.\n- Each repository gets one parametrised `test_unsupported_operations.py` (D578, Tests): for `create`, `update`, `delete`, `list` it asserts `pytest.raises(SEOperationNotSupportedError)` (from `erp_models.exceptions.errors`), an `ERROR` log record (caplog), and that a refused `delete` keeps the record: the JSON file in `tmp_path` still exists and `read` still returns it; the catalogue still reads after a refused `delete(None)`.\n- Assert each constructor's last parameter is `logger: Optional[Logger] = None` and a given logger is kept.\n\nUse real files in `tmp_path`, no mocks (AGENT.md, Tests). Do not change `src/`.\n\nInterface (the tests and the code meet on it): Module erp_platform.storage.contracts.contract_repository (backend/platform/src/erp_platform/storage/contracts/contract_repository.py):\nclass ContractRepository(BaseRepository[Dict[str, JsonValue], Path, NoPayload, NoPayload, NoPayload]):  # BaseRepository of erp_entities.storage.base_repository\n    def __init__(self, logger: Optional[Logger] = None) -> None  # self.logger = logger if logger else getLogger(__name__)\n    def _read_file(self, path: Path) -> Dict[str, JsonValue]  # private sync blocking helper, behaviour and messages of the old OpenApiDocumentRepository.read\n    async def create(self, payload: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported(\"create\")\n    async def read(self, key: Path) -> Optional[Dict[str, JsonValue]]  # return await asyncio.to_thread(self._read_file, key); never None; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when the file is missing, is not UTF-8 JSON or its top level is not an object\n    async def update(self, key: Path, change: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported(\"update\")\n    async def delete(self, key: Path) -> None  # raise self._unsupported(\"delete\"); the file is untouched\n    async def list(self, query: NoPayload) -> List[Dict[str, JsonValue]]  # raise self._unsupported(\"list\")\nRemoved: erp_platform.storage.contracts.open_api_document_repository.OpenApiDocumentRepository.\n\nModule erp_platform.storage.problems.problem_repository (backend/platform/src/erp_platform/storage/problems/problem_repository.py):\nclass ProblemRepository(BaseRepository[ErrorCatalog, None, NoPayload, NoPayload, NoPayload]):\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None  # attributes path (Path), logger (Logger)\n    def _load(self) -> ErrorCatalog  # private sync: ErrorCatalog.load(self.path); on SEInvalidErrorCatalogException or pydantic ValidationError logs ERROR (type name only) and raises SEErrorCodeCatalogUnreadableError from error\n    async def create(self, payload: NoPayload) -> ErrorCatalog  # raise self._unsupported(\"create\")\n    async def read(self, key: None) -> Optional[ErrorCatalog]  # return await asyncio.to_thread(self._load); raises SEErrorCodeCatalogUnreadableError\n    async def update(self, key: None, change: NoPayload) -> ErrorCatalog  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> List[ErrorCatalog]  # unsupported\nPackage erp_platform.storage.problems.exceptions (file error_code_storage_errors.py, re-exported by __init__.py): class SEErrorCodeStorageError(Exception); class SEErrorCodeCatalogUnreadableError(SEErrorCodeStorageError). Moved unchanged from erp_platform.storage.catalogs.exceptions; erp_platform.storage.catalogs is removed.\n\nOther imports: ErrorCatalog from erp_models.errors.catalogs.error_catalog; SEInvalidErrorCatalogException from erp_models.errors.catalogs.exceptions; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.\nUnsupported operations log at ERROR \"Operation %s is not supported by %s.\" (from the base) and raise SEOperationNotSupportedError(\"Operation '<op>' is not supported. Not offered by <Class>.\").",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/platform/tests/storage` loads every file, the only error an import of `erp_platform.storage.contracts.contract_repository` or `erp_platform.storage.problems` not written yet; the two old test files are deleted.",
    "interface": "Module erp_platform.storage.contracts.contract_repository (backend/platform/src/erp_platform/storage/contracts/contract_repository.py):\nclass ContractRepository(BaseRepository[Dict[str, JsonValue], Path, NoPayload, NoPayload, NoPayload]):  # BaseRepository of erp_entities.storage.base_repository\n    def __init__(self, logger: Optional[Logger] = None) -> None  # self.logger = logger if logger else getLogger(__name__)\n    def _read_file(self, path: Path) -> Dict[str, JsonValue]  # private sync blocking helper, behaviour and messages of the old OpenApiDocumentRepository.read\n    async def create(self, payload: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported(\"create\")\n    async def read(self, key: Path) -> Optional[Dict[str, JsonValue]]  # return await asyncio.to_thread(self._read_file, key); never None; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when the file is missing, is not UTF-8 JSON or its top level is not an object\n    async def update(self, key: Path, change: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported(\"update\")\n    async def delete(self, key: Path) -> None  # raise self._unsupported(\"delete\"); the file is untouched\n    async def list(self, query: NoPayload) -> List[Dict[str, JsonValue]]  # raise self._unsupported(\"list\")\nRemoved: erp_platform.storage.contracts.open_api_document_repository.OpenApiDocumentRepository.\n\nModule erp_platform.storage.problems.problem_repository (backend/platform/src/erp_platform/storage/problems/problem_repository.py):\nclass ProblemRepository(BaseRepository[ErrorCatalog, None, NoPayload, NoPayload, NoPayload]):\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None  # attributes path (Path), logger (Logger)\n    def _load(self) -> ErrorCatalog  # private sync: ErrorCatalog.load(self.path); on SEInvalidErrorCatalogException or pydantic ValidationError logs ERROR (type name only) and raises SEErrorCodeCatalogUnreadableError from error\n    async def create(self, payload: NoPayload) -> ErrorCatalog  # raise self._unsupported(\"create\")\n    async def read(self, key: None) -> Optional[ErrorCatalog]  # return await asyncio.to_thread(self._load); raises SEErrorCodeCatalogUnreadableError\n    async def update(self, key: None, change: NoPayload) -> ErrorCatalog  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> List[ErrorCatalog]  # unsupported\nPackage erp_platform.storage.problems.exceptions (file error_code_storage_errors.py, re-exported by __init__.py): class SEErrorCodeStorageError(Exception); class SEErrorCodeCatalogUnreadableError(SEErrorCodeStorageError). Moved unchanged from erp_platform.storage.catalogs.exceptions; erp_platform.storage.catalogs is removed.\n\nOther imports: ErrorCatalog from erp_models.errors.catalogs.error_catalog; SEInvalidErrorCatalogException from erp_models.errors.catalogs.exceptions; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.\nUnsupported operations log at ERROR \"Operation %s is not supported by %s.\" (from the base) and raise SEOperationNotSupportedError(\"Operation '<op>' is not supported. Not offered by <Class>.\").",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the contract service with the comparator folded in",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/platform/tests/service/contracts/contract_comparator/helpers.py",
      "backend/platform/tests/service/contracts/contract_comparator/test_contract_comparator.py",
      "backend/platform/tests/service/contracts/contract_service/conftest.py",
      "backend/platform/tests/service/contracts/contract_service/helpers.py",
      "backend/platform/tests/service/contracts/contract_service/test_contract_service.py",
      "backend/platform/tests/service/contracts/contract_service/test_comparison.py",
      "backend/platform/tests/service/contracts/contract_service/test_unsupported_operations.py",
      "backend/platform/tests/contracts/conftest.py",
      "backend/platform/tests/contracts/test_real_document_changes.py",
      "backend/platform/tests/contracts/test_contract_baseline.py"
    ],
    "brief": "The contract comparator becomes private methods of the contract service, with no collaborator class left (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), and the service takes the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md). Rewrite its tests:\n\n- Move `contract_comparator/helpers.py` to `contract_service/helpers.py` and the cases of `contract_comparator/test_contract_comparator.py` to `contract_service/test_comparison.py` (class TestComparison), calling the pinned private helper `ContractService()._compare(baseline, current)` with the same expectations (additions pass, removals and type changes are reported, sorted by location, JSON pointer escaping). Delete the `contract_comparator/` test folder.\n- `test_contract_service.py`: `await service.check(generated, document_path, baseline_path)` as before (stale document, no baseline, breaking changes against a baseline, unreadable document raises `SEOpenApiDocumentUnreadableError`); the default `contracts` attribute is a `ContractRepository`, a given one is kept, a given logger is kept and the constructor's last parameter is `logger`.\n- `test_unsupported_operations.py`: one parametrised test over the five operations, each `pytest.raises(SEOperationNotSupportedError)`.\n- Update the fixtures of `contract_service/conftest.py` and `backend/platform/tests/contracts/conftest.py` to `ContractService()`, and make `test_real_document_changes.py` and `test_contract_baseline.py` async, awaiting `check`. Keep the other fixtures (`app`, `document`, `committed_path`, `client`) unchanged.\n\nAGENT.md Tests rules; no mocks. Do not change `src/`.\n\nInterface (the tests and the code meet on it): Module erp_platform.service.contracts.contract_service (backend/platform/src/erp_platform/service/contracts/contract_service.py):\nclass ContractService(BaseService[ContractReport, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service\n    PATHS, COMPONENTS, SCHEMAS, PROPERTIES, ITEMS, PARAMETERS: ClassVar[str]; TYPE_KEYWORDS, HTTP_METHODS: ClassVar[Tuple[str, ...]]  # moved from ContractComparator, same values\n    def __init__(self, contracts: Optional[ContractRepository] = None, logger: Optional[Logger] = None) -> None\n        # self.logger = logger if logger else getLogger(__name__); self.contracts = contracts if contracts else ContractRepository(self.logger)\n    private sync helpers moved from ContractComparator, same bodies: _dict_of, _child, _pointer, _parameters_of, _compare_operation, _compare_path_item, _compare_paths, _compare_node, _compare_schemas, and\n    def _compare(self, baseline: Dict[str, JsonValue], current: Dict[str, JsonValue]) -> List[ContractChange]  # was ContractComparator.compare: breaking changes sorted by (location, kind.value)\n    async def create(self, payload: NoPayload) -> ContractReport  # raise self._unsupported(\"create\")\n    async def get(self, key: None) -> Optional[ContractReport]  # raise self._unsupported(\"get\")\n    async def update(self, key: None, change: NoPayload) -> ContractReport  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[ContractReport]  # unsupported\n    async def check(self, generated: Dict[str, JsonValue], document_path: Path, baseline_path: Optional[Path]) -> ContractReport\n        # command beyond the five, listed in the class Notes; committed = await self.contracts.read(document_path); stale = committed != generated; breaking changes = self._compare(baseline, committed) when baseline_path is given; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when a document cannot be read (or read returns None)\nRemoved: erp_platform.service.contracts.contract_comparator.ContractComparator.\n\nUsed from K02: erp_platform.storage.contracts.contract_repository.ContractRepository(logger: Optional[Logger] = None), async read(key: Path) -> Optional[Dict[str, JsonValue]].\nModels: ContractChange from erp_models.outputs.contracts.contract_change; ContractReport (stale, breaking_changes, passed) from erp_models.outputs.contracts.contract_report; ContractChangeKind from erp_models.outputs.contracts.enums; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/platform/tests/service/contracts backend/platform/tests/contracts` loads every file, the only error an import of `erp_platform.storage.contracts.contract_repository` not written yet; the `contract_comparator/` test folder is gone.",
    "interface": "Module erp_platform.service.contracts.contract_service (backend/platform/src/erp_platform/service/contracts/contract_service.py):\nclass ContractService(BaseService[ContractReport, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service\n    PATHS, COMPONENTS, SCHEMAS, PROPERTIES, ITEMS, PARAMETERS: ClassVar[str]; TYPE_KEYWORDS, HTTP_METHODS: ClassVar[Tuple[str, ...]]  # moved from ContractComparator, same values\n    def __init__(self, contracts: Optional[ContractRepository] = None, logger: Optional[Logger] = None) -> None\n        # self.logger = logger if logger else getLogger(__name__); self.contracts = contracts if contracts else ContractRepository(self.logger)\n    private sync helpers moved from ContractComparator, same bodies: _dict_of, _child, _pointer, _parameters_of, _compare_operation, _compare_path_item, _compare_paths, _compare_node, _compare_schemas, and\n    def _compare(self, baseline: Dict[str, JsonValue], current: Dict[str, JsonValue]) -> List[ContractChange]  # was ContractComparator.compare: breaking changes sorted by (location, kind.value)\n    async def create(self, payload: NoPayload) -> ContractReport  # raise self._unsupported(\"create\")\n    async def get(self, key: None) -> Optional[ContractReport]  # raise self._unsupported(\"get\")\n    async def update(self, key: None, change: NoPayload) -> ContractReport  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[ContractReport]  # unsupported\n    async def check(self, generated: Dict[str, JsonValue], document_path: Path, baseline_path: Optional[Path]) -> ContractReport\n        # command beyond the five, listed in the class Notes; committed = await self.contracts.read(document_path); stale = committed != generated; breaking changes = self._compare(baseline, committed) when baseline_path is given; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when a document cannot be read (or read returns None)\nRemoved: erp_platform.service.contracts.contract_comparator.ContractComparator.\n\nUsed from K02: erp_platform.storage.contracts.contract_repository.ContractRepository(logger: Optional[Logger] = None), async read(key: Path) -> Optional[Dict[str, JsonValue]].\nModels: ContractChange from erp_models.outputs.contracts.contract_change; ContractReport (stale, breaking_changes, passed) from erp_models.outputs.contracts.contract_report; ContractChangeKind from erp_models.outputs.contracts.enums; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the health and problem services",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/platform/tests/service/health/test_health_service.py",
      "backend/platform/tests/service/health/health_service/test_health_service.py",
      "backend/platform/tests/service/health/health_service/test_unsupported_operations.py",
      "backend/platform/tests/service/problems/test_problem_service.py",
      "backend/platform/tests/service/problems/problem_service/test_problem_service.py",
      "backend/platform/tests/service/problems/problem_service/test_unsupported_operations.py"
    ],
    "brief": "Write the tests of the platform's health and problem services in the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), each one `<Entity>Service` on `BaseService` (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). Problem bodies stay problem+json (REQ-T05-03, docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md).\n\n- Move `service/health/test_health_service.py` (delete it) to `health/health_service/test_health_service.py`: `await HealthService().get(None)` returns `HealthStatus(status=HealthState.OK)`; `get` is a coroutine function; a given logger is kept.\n- `health/health_service/test_unsupported_operations.py`: parametrised over `create`, `update`, `delete`, `list`, `pytest.raises(SEOperationNotSupportedError)`.\n- Move `service/problems/test_problem_service.py` (delete it) to `problems/problem_service/test_problem_service.py`: `await ProblemService(path).problem(code, status)` builds the `ProblemDetails` from the catalogue keys of `backend/platform/conf/catalogs/error_codes.yaml` (title, why as detail, code, status); an unknown code raises `SEProblemUnknownCodeError`; the constructor does no I/O (a service on a missing path builds, and its first `problem` raises `SEErrorCodeCatalogUnreadableError`); the catalogue is read once and kept in `catalog`; the default `problems` attribute is a `ProblemRepository`, a given one is kept; no free text reaches a body.\n- `problems/problem_service/test_unsupported_operations.py`: parametrised over the five operations.\n\nAGENT.md Tests rules; real files, no mocks. Do not change `src/`.\n\nInterface (the tests and the code meet on it): Module erp_platform.service.health.health_service (backend/platform/src/erp_platform/service/health/health_service.py):\nclass HealthService(BaseService[HealthStatus, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: NoPayload) -> HealthStatus  # raise self._unsupported(\"create\")\n    async def get(self, key: None) -> Optional[HealthStatus]  # HealthStatus(status=HealthState.OK), logs DEBUG; single resource answered by get(None)\n    async def update(self, key: None, change: NoPayload) -> HealthStatus  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[HealthStatus]  # unsupported\n    # no check() method any more\n\nModule erp_platform.service.problems.problem_service (backend/platform/src/erp_platform/service/problems/problem_service.py):\nclass ProblemService(BaseService[ProblemDetails, str, NoPayload, NoPayload, NoPayload]):\n    def __init__(self, error_codes_path: Path, problems: Optional[ProblemRepository] = None, logger: Optional[Logger] = None) -> None\n        # attributes: error_codes_path (Path); logger; problems = problems if problems else ProblemRepository(error_codes_path, self.logger); catalog: Optional[ErrorCatalog] = None. No I/O in the constructor.\n    async def create(self, payload: NoPayload) -> ProblemDetails  # unsupported\n    async def get(self, key: str) -> Optional[ProblemDetails]  # unsupported\n    async def update(self, key: str, change: NoPayload) -> ProblemDetails  # unsupported\n    async def delete(self, key: str) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[ProblemDetails]  # unsupported\n    async def problem(self, code: str, status: int) -> ProblemDetails\n        # command beyond the five, listed in Notes; loads the catalogue once (self.catalog = await self.problems.read(None)) and keeps it; returns ProblemDetails(title=entry.title, status=status, detail=entry.why, code=code)\n        # raises SEProblemUnknownCodeError (erp_platform.service.problems.exceptions) for a code not in the catalogue (logged ERROR); SEErrorCodeCatalogUnreadableError (erp_platform.storage.problems.exceptions) propagates when the catalogue cannot be read\n\nUsed from K02: erp_platform.storage.problems.problem_repository.ProblemRepository(path: Path, logger: Optional[Logger] = None), async read(key: None) -> Optional[ErrorCatalog].\nModels: HealthStatus from erp_models.schema.responses.health.health_status; HealthState from erp_models.schema.responses.health.enums; ProblemDetails from erp_models.schema.responses.problems.problem_details; ErrorCatalog from erp_models.errors.catalogs.error_catalog; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/platform/tests/service/health backend/platform/tests/service/problems` loads every file, the only error an import of `erp_platform.storage.problems` not written yet; the two old test files are deleted.",
    "interface": "Module erp_platform.service.health.health_service (backend/platform/src/erp_platform/service/health/health_service.py):\nclass HealthService(BaseService[HealthStatus, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: NoPayload) -> HealthStatus  # raise self._unsupported(\"create\")\n    async def get(self, key: None) -> Optional[HealthStatus]  # HealthStatus(status=HealthState.OK), logs DEBUG; single resource answered by get(None)\n    async def update(self, key: None, change: NoPayload) -> HealthStatus  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[HealthStatus]  # unsupported\n    # no check() method any more\n\nModule erp_platform.service.problems.problem_service (backend/platform/src/erp_platform/service/problems/problem_service.py):\nclass ProblemService(BaseService[ProblemDetails, str, NoPayload, NoPayload, NoPayload]):\n    def __init__(self, error_codes_path: Path, problems: Optional[ProblemRepository] = None, logger: Optional[Logger] = None) -> None\n        # attributes: error_codes_path (Path); logger; problems = problems if problems else ProblemRepository(error_codes_path, self.logger); catalog: Optional[ErrorCatalog] = None. No I/O in the constructor.\n    async def create(self, payload: NoPayload) -> ProblemDetails  # unsupported\n    async def get(self, key: str) -> Optional[ProblemDetails]  # unsupported\n    async def update(self, key: str, change: NoPayload) -> ProblemDetails  # unsupported\n    async def delete(self, key: str) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[ProblemDetails]  # unsupported\n    async def problem(self, code: str, status: int) -> ProblemDetails\n        # command beyond the five, listed in Notes; loads the catalogue once (self.catalog = await self.problems.read(None)) and keeps it; returns ProblemDetails(title=entry.title, status=status, detail=entry.why, code=code)\n        # raises SEProblemUnknownCodeError (erp_platform.service.problems.exceptions) for a code not in the catalogue (logged ERROR); SEErrorCodeCatalogUnreadableError (erp_platform.storage.problems.exceptions) propagates when the catalogue cannot be read\n\nUsed from K02: erp_platform.storage.problems.problem_repository.ProblemRepository(path: Path, logger: Optional[Logger] = None), async read(key: None) -> Optional[ErrorCatalog].\nModels: HealthStatus from erp_models.schema.responses.health.health_status; HealthState from erp_models.schema.responses.health.enums; ProblemDetails from erp_models.schema.responses.problems.problem_details; ErrorCatalog from erp_models.errors.catalogs.error_catalog; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of the platform api: providers, health router, 405 handler",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/platform/tests/api/test_app_factory.py",
      "backend/platform/tests/api/test_dependencies.py",
      "backend/platform/tests/api/test_unsupported_operation_answer.py",
      "backend/platform/tests/api/v1/test_health.py",
      "backend/platform/tests/api/v1/recording_health_service.py",
      "backend/platform/tests/api/exception_handlers/test_problem_handler.py"
    ],
    "brief": "Pin the api wiring of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, Wiring) and D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md: `get(None)`, `SEOperationNotSupportedError` answered 405), with problem+json bodies (REQ-T05-03, docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md). The API page is docs/technical/interfaces/api.md.\n\n- `test_app_factory.py`: keep the existing tests; extend `test_the_services_are_built_once_and_stored_on_the_state` so that `app.state.contract_service`, `health_service` and `problem_service` are a `ContractService`, `HealthService` and `ProblemService`; add a test that `app.exception_handlers[SEOperationNotSupportedError]` is an `OperationNotSupportedHandler` (erp_context).\n- `test_dependencies.py` (new): each of `get_logger`, `get_contract_service`, `get_health_service`, `get_problem_service` returns the object the factory stored on `request.app.state` (build a real app with `AppFactory(PlatformConfig(error_codes_path=...)).build()` and a real `starlette.requests.Request` scope with `app`).\n- `test_unsupported_operation_answer.py` (new, AC 10): build the platform app, add a test-only route `/v1/unsupported` whose endpoint awaits `HealthService().delete(None)`, call it with the company headers through `httpx.ASGITransport(raise_app_exceptions=False)`: the answer is 405, `application/problem+json`, `code` `OPERATION-NOT-SUPPORTED-01`, its members a subset of the problem members, and the error message (`Not offered by`) is not in the body.\n- `v1/test_health.py`: keep the tests; add one proving the router calls `get(None)`: a stand-in `RecordingHealthService(HealthService)` in `v1/recording_health_service.py` (its own file) records the keys `get` receives, overriding `get_health_service`.\n- `exception_handlers/test_problem_handler.py`: keep it passing with the now async `ProblemService.problem`; change it only if needed.\n\nThe OpenAPI document must not change (AC 11): add no route to the factory itself. AGENT.md Tests rules; no mocks.\n\nInterface (the tests and the code meet on it): Module erp_platform.api.dependencies (module-level providers, allowed in api/dependencies.py):\n  def get_logger(request: Request) -> Logger  # request.app.state.logger\n  def get_contract_service(request: Request) -> ContractService  # request.app.state.contract_service\n  def get_health_service(request: Request) -> HealthService  # request.app.state.health_service\n  def get_problem_service(request: Request) -> ProblemService  # request.app.state.problem_service\n\nModule erp_platform.api.v1.health: router = APIRouter(prefix=\"/v1/health\", tags=[\"Health\"])\n  @router.get(\"\", status_code=200, response_model=HealthStatus)\n  async def get_health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus\n    # health = await service.get(None); None -> raise HTTPException(status_code=404); answers {\"status\": \"ok\"} as before; OpenAPI unchanged\n\nModule erp_platform.api.app_factory: class AppFactory  # __init__(self, config: PlatformConfig, logger: Optional[Logger] = None) and @classmethod create(cls) -> FastAPI unchanged\n  def build(self) -> FastAPI\n    # builds each service once on app.state: logger, contract_service = ContractService(logger=self.logger), health_service = HealthService(self.logger), problem_service = ProblemService(Path(config.error_codes_path), logger=self.logger)\n    # ProblemHandler(problem_service, self.logger).register(app)\n    # one CompanyContextService(RequestContextStore(), self.logger) shared by CompanyContextMiddleware and the 405 handler\n    # app.add_exception_handler(SEOperationNotSupportedError, OperationNotSupportedHandler(ErrorCatalog.load(Path(config.error_codes_path)), context, self.logger))\n    # raises SEInvalidErrorCatalogException (erp_models.errors.catalogs.exceptions) when the catalogue cannot be loaded, logged at ERROR before\n\nModule erp_platform.api.exception_handlers.problem_handler: class ProblemHandler  # ClassVars and __init__(self, problem_service: ProblemService, logger: Optional[Logger] = None) unchanged\n  def register(self, app: FastAPI) -> None\n  async def _respond(self, code: str, status: int) -> JSONResponse  # awaits self.problem_service.problem(code, status)\n  async def handle_http / handle_validation / handle_unexpected(self, request: Request, error: Exception) -> JSONResponse  # same answers as before\n\nbackend/platform/conf/catalogs/error_codes.yaml gains OPERATION-NOT-SUPPORTED-01 (title errors.operation_not_supported_01.title, why errors.operation_not_supported_01.why, action errors.operation_not_supported_01.action, reference OPERATION-NOT-SUPPORTED-01), copied from backend/models/conf/catalogs/error_codes.yaml.\nAn SEOperationNotSupportedError reached through the platform app answers 405, application/problem+json, code SEOperationNotSupportedError.CODE (OPERATION-NOT-SUPPORTED-01), body members within {type,title,status,detail,code,action,reference,instance}, never the error message.\n\nUsed: OperationNotSupportedHandler(catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) from erp_context.api.problems.operation_not_supported_handler (K01.39); SEOperationNotSupportedError from erp_models.exceptions.errors; ErrorCatalog from erp_models.errors.catalogs.error_catalog; PlatformConfig from erp_models.configuration.platform_config; ContractService (K03), HealthService.get(key: None) and ProblemService.problem(code, status) async (K04).",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/platform/tests/api` loads every file, the only error an import of a module of the pinned interface not written yet.",
    "interface": "Module erp_platform.api.dependencies (module-level providers, allowed in api/dependencies.py):\n  def get_logger(request: Request) -> Logger  # request.app.state.logger\n  def get_contract_service(request: Request) -> ContractService  # request.app.state.contract_service\n  def get_health_service(request: Request) -> HealthService  # request.app.state.health_service\n  def get_problem_service(request: Request) -> ProblemService  # request.app.state.problem_service\n\nModule erp_platform.api.v1.health: router = APIRouter(prefix=\"/v1/health\", tags=[\"Health\"])\n  @router.get(\"\", status_code=200, response_model=HealthStatus)\n  async def get_health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus\n    # health = await service.get(None); None -> raise HTTPException(status_code=404); answers {\"status\": \"ok\"} as before; OpenAPI unchanged\n\nModule erp_platform.api.app_factory: class AppFactory  # __init__(self, config: PlatformConfig, logger: Optional[Logger] = None) and @classmethod create(cls) -> FastAPI unchanged\n  def build(self) -> FastAPI\n    # builds each service once on app.state: logger, contract_service = ContractService(logger=self.logger), health_service = HealthService(self.logger), problem_service = ProblemService(Path(config.error_codes_path), logger=self.logger)\n    # ProblemHandler(problem_service, self.logger).register(app)\n    # one CompanyContextService(RequestContextStore(), self.logger) shared by CompanyContextMiddleware and the 405 handler\n    # app.add_exception_handler(SEOperationNotSupportedError, OperationNotSupportedHandler(ErrorCatalog.load(Path(config.error_codes_path)), context, self.logger))\n    # raises SEInvalidErrorCatalogException (erp_models.errors.catalogs.exceptions) when the catalogue cannot be loaded, logged at ERROR before\n\nModule erp_platform.api.exception_handlers.problem_handler: class ProblemHandler  # ClassVars and __init__(self, problem_service: ProblemService, logger: Optional[Logger] = None) unchanged\n  def register(self, app: FastAPI) -> None\n  async def _respond(self, code: str, status: int) -> JSONResponse  # awaits self.problem_service.problem(code, status)\n  async def handle_http / handle_validation / handle_unexpected(self, request: Request, error: Exception) -> JSONResponse  # same answers as before\n\nbackend/platform/conf/catalogs/error_codes.yaml gains OPERATION-NOT-SUPPORTED-01 (title errors.operation_not_supported_01.title, why errors.operation_not_supported_01.why, action errors.operation_not_supported_01.action, reference OPERATION-NOT-SUPPORTED-01), copied from backend/models/conf/catalogs/error_codes.yaml.\nAn SEOperationNotSupportedError reached through the platform app answers 405, application/problem+json, code SEOperationNotSupportedError.CODE (OPERATION-NOT-SUPPORTED-01), body members within {type,title,status,detail,code,action,reference,instance}, never the error message.\n\nUsed: OperationNotSupportedHandler(catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) from erp_context.api.problems.operation_not_supported_handler (K01.39); SEOperationNotSupportedError from erp_models.exceptions.errors; ErrorCatalog from erp_models.errors.catalogs.error_catalog; PlatformConfig from erp_models.configuration.platform_config; ContractService (K03), HealthService.get(key: None) and ProblemService.problem(code, status) async (K04).",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Take platform off the pending lists of the convention rules",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/helpers.py",
      "tests/conventions/layouts/test_layout_pending.py"
    ],
    "brief": "`tests/conventions/helpers.py` says that each ticket that converts a package removes its name from `LAYOUT_PENDING`, which `ENTITY_LAYERS_PENDING` includes; K01.43 converts `platform` to one service and one repository per entity (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md; D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), so the layer rules of K01.39 (`tests/conventions/entities/`, `tests/conventions/shared_names/`) must judge it (AC 4).\n\n- Remove `\"platform\"` from `LAYOUT_PENDING` in `tests/conventions/helpers.py` if it is still there, and update the comment only where it names platform. Leave `devops` in `ENTITY_LAYERS_PENDING` (K01.44 removes it).\n- `tests/conventions/layouts/test_layout_pending.py` uses `platform` as the example of a listed package: take the listed name from `LAYOUT_PENDING` itself (the first name, sorted), and skip that one test with a clear reason when the list is empty.\n- Change no rule and no other convention test.\n\nInterface: Module erp_platform.api.dependencies (module-level providers, allowed in api/dependencies.py):\n  def get_logger(request: Request) -> Logger  # request.app.state.logger\n  def get_contract_service(request: Request) -> ContractService  # request.app.state.contract_service\n  def get_health_service(request: Request) -> HealthService  # request.app.state.health_service\n  def get_problem_service(request: Request) -> ProblemService  # request.app.state.problem_service\n\nModule erp_platform.api.v1.health: router = APIRouter(prefix=\"/v1/health\", tags=[\"Health\"])\n  @router.get(\"\", status_code=200, response_model=HealthStatus)\n  async def get_health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus\n    # health = await service.get(None); None -> raise HTTPException(status_code=404); answers {\"status\": \"ok\"} as before; OpenAPI unchanged\n\nModule erp_platform.api.app_factory: class AppFactory  # __init__(self, config: PlatformConfig, logger: Optional[Logger] = None) and @classmethod create(cls) -> FastAPI unchanged\n  def build(self) -> FastAPI\n    # builds each service once on app.state: logger, contract_service = ContractService(logger=self.logger), health_service = HealthService(self.logger), problem_service = ProblemService(Path(config.error_codes_path), logger=self.logger)\n    # ProblemHandler(problem_service, self.logger).register(app)\n    # one CompanyContextService(RequestContextStore(), self.logger) shared by CompanyContextMiddleware and the 405 handler\n    # app.add_exception_handler(SEOperationNotSupportedError, OperationNotSupportedHandler(ErrorCatalog.load(Path(config.error_codes_path)), context, self.logger))\n    # raises SEInvalidErrorCatalogException (erp_models.errors.catalogs.exceptions) when the catalogue cannot be loaded, logged at ERROR before\n\nModule erp_platform.api.exception_handlers.problem_handler: class ProblemHandler  # ClassVars and __init__(self, problem_service: ProblemService, logger: Optional[Logger] = None) unchanged\n  def register(self, app: FastAPI) -> None\n  async def _respond(self, code: str, status: int) -> JSONResponse  # awaits self.problem_service.problem(code, status)\n  async def handle_http / handle_validation / handle_unexpected(self, request: Request, error: Exception) -> JSONResponse  # same answers as before\n\nbackend/platform/conf/catalogs/error_codes.yaml gains OPERATION-NOT-SUPPORTED-01 (title errors.operation_not_supported_01.title, why errors.operation_not_supported_01.why, action errors.operation_not_supported_01.action, reference OPERATION-NOT-SUPPORTED-01), copied from backend/models/conf/catalogs/error_codes.yaml.\nAn SEOperationNotSupportedError reached through the platform app answers 405, application/problem+json, code SEOperationNotSupportedError.CODE (OPERATION-NOT-SUPPORTED-01), body members within {type,title,status,detail,code,action,reference,instance}, never the error message.\n\nUsed: OperationNotSupportedHandler(catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) from erp_context.api.problems.operation_not_supported_handler (K01.39); SEOperationNotSupportedError from erp_models.exceptions.errors; ErrorCatalog from erp_models.errors.catalogs.error_catalog; PlatformConfig from erp_models.configuration.platform_config; ContractService (K03), HealthService.get(key: None) and ProblemService.problem(code, status) async (K04).",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions` loads; `uv run pytest tests/conventions/layouts -n 2` passes; `tests/conventions/entities` and `tests/conventions/shared_names` fail only on the platform classes that the implementation tasks convert.",
    "interface": "Module erp_platform.api.dependencies (module-level providers, allowed in api/dependencies.py):\n  def get_logger(request: Request) -> Logger  # request.app.state.logger\n  def get_contract_service(request: Request) -> ContractService  # request.app.state.contract_service\n  def get_health_service(request: Request) -> HealthService  # request.app.state.health_service\n  def get_problem_service(request: Request) -> ProblemService  # request.app.state.problem_service\n\nModule erp_platform.api.v1.health: router = APIRouter(prefix=\"/v1/health\", tags=[\"Health\"])\n  @router.get(\"\", status_code=200, response_model=HealthStatus)\n  async def get_health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus\n    # health = await service.get(None); None -> raise HTTPException(status_code=404); answers {\"status\": \"ok\"} as before; OpenAPI unchanged\n\nModule erp_platform.api.app_factory: class AppFactory  # __init__(self, config: PlatformConfig, logger: Optional[Logger] = None) and @classmethod create(cls) -> FastAPI unchanged\n  def build(self) -> FastAPI\n    # builds each service once on app.state: logger, contract_service = ContractService(logger=self.logger), health_service = HealthService(self.logger), problem_service = ProblemService(Path(config.error_codes_path), logger=self.logger)\n    # ProblemHandler(problem_service, self.logger).register(app)\n    # one CompanyContextService(RequestContextStore(), self.logger) shared by CompanyContextMiddleware and the 405 handler\n    # app.add_exception_handler(SEOperationNotSupportedError, OperationNotSupportedHandler(ErrorCatalog.load(Path(config.error_codes_path)), context, self.logger))\n    # raises SEInvalidErrorCatalogException (erp_models.errors.catalogs.exceptions) when the catalogue cannot be loaded, logged at ERROR before\n\nModule erp_platform.api.exception_handlers.problem_handler: class ProblemHandler  # ClassVars and __init__(self, problem_service: ProblemService, logger: Optional[Logger] = None) unchanged\n  def register(self, app: FastAPI) -> None\n  async def _respond(self, code: str, status: int) -> JSONResponse  # awaits self.problem_service.problem(code, status)\n  async def handle_http / handle_validation / handle_unexpected(self, request: Request, error: Exception) -> JSONResponse  # same answers as before\n\nbackend/platform/conf/catalogs/error_codes.yaml gains OPERATION-NOT-SUPPORTED-01 (title errors.operation_not_supported_01.title, why errors.operation_not_supported_01.why, action errors.operation_not_supported_01.action, reference OPERATION-NOT-SUPPORTED-01), copied from backend/models/conf/catalogs/error_codes.yaml.\nAn SEOperationNotSupportedError reached through the platform app answers 405, application/problem+json, code SEOperationNotSupportedError.CODE (OPERATION-NOT-SUPPORTED-01), body members within {type,title,status,detail,code,action,reference,instance}, never the error message.\n\nUsed: OperationNotSupportedHandler(catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) from erp_context.api.problems.operation_not_supported_handler (K01.39); SEOperationNotSupportedError from erp_models.exceptions.errors; ErrorCatalog from erp_models.errors.catalogs.error_catalog; PlatformConfig from erp_models.configuration.platform_config; ContractService (K03), HealthService.get(key: None) and ProblemService.problem(code, status) async (K04).",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Align the erp-entities bases with the devops copies",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/shared/entities/src/erp_entities/service/base_service.py",
      "backend/shared/entities/src/erp_entities/storage/base_repository.py"
    ],
    "brief": "Apply D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, \"The bases of erp_entities are aligned with the devops copies\") to `BaseService` and `BaseRepository` of erp-entities, taking `backend/devops/src/erp_devops/entities/base_repository.py` and `base_service.py` as the reference (read only, they belong to K01.40):\n\n- Remove the base `__init__`; declare `logger: Logger` as a class-level annotation, listed under `Attributes:` as set by each subclass in its own constructor.\n- Replace `_not_supported(operation) -> NoReturn` with `_unsupported(operation) -> SEOperationNotSupportedError`, which logs at ERROR and RETURNS the error, with the devops message text (`Operation {operation!r} is not supported. ` then `Not offered by {name}.`, two source lines, first with `# noqa: E501`).\n- The class `Notes:` say that an unsupported operation is `raise self._unsupported(\"<operation>\")`, with `Raises: SEOperationNotSupportedError: Always.` in its docstring, and that a subclass sets `self.logger` in its own `__init__`.\n- Keep the open product's own page type (`CursorPage` of `erp_models.paging.cursor_page`) and its own import of the error (`erp_models.exceptions.errors`), and the D576 five abstract async operations (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).\n\nAGENT.md File shape, Docstrings, Messages. The design page docs/technical/architecture/service-and-repository-layers.md is NOT updated here (K01.44 does it).\n\nInterface (the tests and the code meet on it): Module erp_entities.service.base_service (backend/shared/entities/src/erp_entities/service/base_service.py):\nclass BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):\n    logger: Logger  # class-level annotation only; the class defines NO __init__ (\"__init__\" not in BaseService.__dict__)\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError\n        # logs self.logger.error(\"Operation %s is not supported by %s.\", operation, type(self).__name__)\n        # RETURNS, never raises: SEOperationNotSupportedError(f\"Operation {operation!r} is not supported. \" f\"Not offered by {type(self).__name__}.\")\n        # e.g. str(NoteService()._unsupported(\"delete\")) == \"Operation 'delete' is not supported. Not offered by NoteService.\"\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]\n    # no _not_supported attribute any more\n\nModule erp_entities.storage.base_repository (backend/shared/entities/src/erp_entities/storage/base_repository.py):\nclass BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):\n    logger: Logger  # no __init__\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError  # same log and message as above, with the repository's class name\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]\n\nImports kept by the open product: SEOperationNotSupportedError from erp_models.exceptions.errors; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload.\nEach docstring of an operation lists `Raises: SEOperationNotSupportedError: If the entity does not support this operation.`; an unsupported operation of a subclass has `Raises: SEOperationNotSupportedError: Always.`\n\nTest helpers (tests only, one class per file):\n- tests/service/note_service.py: class NoteService(BaseService[str, int, str, str, NoPayload]) with def __init__(self, logger: Optional[Logger] = None) -> None (self.logger = logger if logger else getLogger(__name__); self.notes: Dict[int, str]); delete is `raise self._unsupported(\"delete\")`.\n- tests/service/settings_service.py: class SettingsService (single resource, get(None)), same constructor shape.\n- tests/storage/note_repository.py: class NoteRepository(BaseRepository[str, int, str, str, NoPayload]), same constructor shape; delete is `raise self._unsupported(\"delete\")`.",
    "done_when": "`uv run --package erp-entities pytest backend/shared/entities/tests -n 2`, `uv run mypy backend/shared/entities/src` and `uv run ruff check backend/shared/entities` pass.",
    "interface": "Module erp_entities.service.base_service (backend/shared/entities/src/erp_entities/service/base_service.py):\nclass BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):\n    logger: Logger  # class-level annotation only; the class defines NO __init__ (\"__init__\" not in BaseService.__dict__)\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError\n        # logs self.logger.error(\"Operation %s is not supported by %s.\", operation, type(self).__name__)\n        # RETURNS, never raises: SEOperationNotSupportedError(f\"Operation {operation!r} is not supported. \" f\"Not offered by {type(self).__name__}.\")\n        # e.g. str(NoteService()._unsupported(\"delete\")) == \"Operation 'delete' is not supported. Not offered by NoteService.\"\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> CursorPage[ResourceT]\n    # no _not_supported attribute any more\n\nModule erp_entities.storage.base_repository (backend/shared/entities/src/erp_entities/storage/base_repository.py):\nclass BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC):\n    logger: Logger  # no __init__\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError  # same log and message as above, with the repository's class name\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]\n\nImports kept by the open product: SEOperationNotSupportedError from erp_models.exceptions.errors; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload.\nEach docstring of an operation lists `Raises: SEOperationNotSupportedError: If the entity does not support this operation.`; an unsupported operation of a subclass has `Raises: SEOperationNotSupportedError: Always.`\n\nTest helpers (tests only, one class per file):\n- tests/service/note_service.py: class NoteService(BaseService[str, int, str, str, NoPayload]) with def __init__(self, logger: Optional[Logger] = None) -> None (self.logger = logger if logger else getLogger(__name__); self.notes: Dict[int, str]); delete is `raise self._unsupported(\"delete\")`.\n- tests/service/settings_service.py: class SettingsService (single resource, get(None)), same constructor shape.\n- tests/storage/note_repository.py: class NoteRepository(BaseRepository[str, int, str, str, NoPayload]), same constructor shape; delete is `raise self._unsupported(\"delete\")`.",
    "wave": 2
  },
  {
    "id": "K08",
    "title": "erp-entities README and graph after the alignment",
    "agent": "doc-writer",
    "depends_on": [
      "K07"
    ],
    "files": [
      "backend/shared/entities/README.md",
      "backend/shared/entities/.graphify/"
    ],
    "brief": "Update `backend/shared/entities/README.md` to the aligned bases of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), with D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) for the five operations (TKT-29, the `readme` skill):\n\n- Replace every mention of `_not_supported` (How it works step 4, the Code graph prose, the usage example near line 139) with `_unsupported(operation)`, which logs at ERROR and returns the `SEOperationNotSupportedError` that the operation raises: `raise self._unsupported(\"delete\")`, with `Raises: SEOperationNotSupportedError: Always.`.\n- Say that the bases have no `__init__` and that each subclass sets `self.logger` in its own constructor, whose last parameter is `logger: Optional[Logger] = None`; update the usage example accordingly.\n- Say that the open product keeps its own page type (`CursorPage` of erp_models) and its own import of the error, while devops keeps its own copies (D388), and that the shape is the devops one.\n- Keep the Mermaid diagram in step, and redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/entities`.\n\nDo not touch `backend/shared/README.md` or `backend/README.md` (containers, redrawn at integration) nor the design page docs/technical/architecture/service-and-repository-layers.md (K01.44).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/entities` prints nothing and `grep -n _not_supported backend/shared/entities/README.md` finds nothing.",
    "interface": "",
    "wave": 3
  },
  {
    "id": "K09",
    "title": "Platform storage: ContractRepository and ProblemRepository",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K07"
    ],
    "files": [
      "backend/platform/src/erp_platform/storage/contracts/contract_repository.py",
      "backend/platform/src/erp_platform/storage/contracts/open_api_document_repository.py",
      "backend/platform/src/erp_platform/storage/contracts/__init__.py",
      "backend/platform/src/erp_platform/storage/problems/__init__.py",
      "backend/platform/src/erp_platform/storage/problems/problem_repository.py",
      "backend/platform/src/erp_platform/storage/problems/exceptions/__init__.py",
      "backend/platform/src/erp_platform/storage/problems/exceptions/error_code_storage_errors.py",
      "backend/platform/src/erp_platform/storage/catalogs/__init__.py",
      "backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py",
      "backend/platform/src/erp_platform/storage/catalogs/exceptions/__init__.py",
      "backend/platform/src/erp_platform/storage/catalogs/exceptions/error_code_storage_errors.py",
      "backend/platform/pyproject.toml",
      "uv.lock"
    ],
    "brief": "Build the platform storage as 2 repositories, one `<Entity>Repository` per entity on `BaseRepository` of erp-entities (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), in the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md):\n\n- `ContractRepository` replaces `OpenApiDocumentRepository` (delete `open_api_document_repository.py`): its read logic moves to the private sync `_read_file(path)`, called by `async read(key)` through `asyncio.to_thread`, with the same messages and logs.\n- `ProblemRepository` replaces `ErrorCodeRepository` in `storage/problems/` (delete the `storage/catalogs/` package): its load logic moves to the private sync `_load()`, called by `async read(None)` through `asyncio.to_thread`. Move `SEErrorCodeStorageError` and `SEErrorCodeCatalogUnreadableError` unchanged to `storage/problems/exceptions/error_code_storage_errors.py`, re-exported by a sorted `__all__`.\n- Each class has its own `__init__` ending with `logger: Optional[Logger] = None`; every other operation is `raise self._unsupported(\"<operation>\")` with `Raises: SEOperationNotSupportedError: Always.`, and the class `Notes:` list the unsupported operations. No public method beyond the five.\n\nThe services still import the old classes until K10 and K11 run; that is expected. AGENT.md layering: storage imports only models and erp_entities.\n\nInterface (the tests and the code meet on it): Module erp_platform.storage.contracts.contract_repository (backend/platform/src/erp_platform/storage/contracts/contract_repository.py):\nclass ContractRepository(BaseRepository[Dict[str, JsonValue], Path, NoPayload, NoPayload, NoPayload]):  # BaseRepository of erp_entities.storage.base_repository\n    def __init__(self, logger: Optional[Logger] = None) -> None  # self.logger = logger if logger else getLogger(__name__)\n    def _read_file(self, path: Path) -> Dict[str, JsonValue]  # private sync blocking helper, behaviour and messages of the old OpenApiDocumentRepository.read\n    async def create(self, payload: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported(\"create\")\n    async def read(self, key: Path) -> Optional[Dict[str, JsonValue]]  # return await asyncio.to_thread(self._read_file, key); never None; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when the file is missing, is not UTF-8 JSON or its top level is not an object\n    async def update(self, key: Path, change: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported(\"update\")\n    async def delete(self, key: Path) -> None  # raise self._unsupported(\"delete\"); the file is untouched\n    async def list(self, query: NoPayload) -> List[Dict[str, JsonValue]]  # raise self._unsupported(\"list\")\nRemoved: erp_platform.storage.contracts.open_api_document_repository.OpenApiDocumentRepository.\n\nModule erp_platform.storage.problems.problem_repository (backend/platform/src/erp_platform/storage/problems/problem_repository.py):\nclass ProblemRepository(BaseRepository[ErrorCatalog, None, NoPayload, NoPayload, NoPayload]):\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None  # attributes path (Path), logger (Logger)\n    def _load(self) -> ErrorCatalog  # private sync: ErrorCatalog.load(self.path); on SEInvalidErrorCatalogException or pydantic ValidationError logs ERROR (type name only) and raises SEErrorCodeCatalogUnreadableError from error\n    async def create(self, payload: NoPayload) -> ErrorCatalog  # raise self._unsupported(\"create\")\n    async def read(self, key: None) -> Optional[ErrorCatalog]  # return await asyncio.to_thread(self._load); raises SEErrorCodeCatalogUnreadableError\n    async def update(self, key: None, change: NoPayload) -> ErrorCatalog  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> List[ErrorCatalog]  # unsupported\nPackage erp_platform.storage.problems.exceptions (file error_code_storage_errors.py, re-exported by __init__.py): class SEErrorCodeStorageError(Exception); class SEErrorCodeCatalogUnreadableError(SEErrorCodeStorageError). Moved unchanged from erp_platform.storage.catalogs.exceptions; erp_platform.storage.catalogs is removed.\n\nOther imports: ErrorCatalog from erp_models.errors.catalogs.error_catalog; SEInvalidErrorCatalogException from erp_models.errors.catalogs.exceptions; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.\nUnsupported operations log at ERROR \"Operation %s is not supported by %s.\" (from the base) and raise SEOperationNotSupportedError(\"Operation '<op>' is not supported. Not offered by <Class>.\"). Declare the dependency the new repositories need (plan change approved by the person on 2026-12-01): add \"erp-entities\" to [project].dependencies of backend/platform/pyproject.toml and `erp-entities = { workspace = true }` to its [tool.uv.sources], then run `uv lock` so uv.lock records it, and `uv sync`.",
    "done_when": "`uv run --package platform pytest backend/platform/tests/storage -n 2`, `uv run ruff check backend/platform/src/erp_platform/storage` and `uv run mypy backend/platform/src/erp_platform/storage` pass.",
    "interface": "Module erp_platform.storage.contracts.contract_repository (backend/platform/src/erp_platform/storage/contracts/contract_repository.py):\nclass ContractRepository(BaseRepository[Dict[str, JsonValue], Path, NoPayload, NoPayload, NoPayload]):  # BaseRepository of erp_entities.storage.base_repository\n    def __init__(self, logger: Optional[Logger] = None) -> None  # self.logger = logger if logger else getLogger(__name__)\n    def _read_file(self, path: Path) -> Dict[str, JsonValue]  # private sync blocking helper, behaviour and messages of the old OpenApiDocumentRepository.read\n    async def create(self, payload: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported(\"create\")\n    async def read(self, key: Path) -> Optional[Dict[str, JsonValue]]  # return await asyncio.to_thread(self._read_file, key); never None; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when the file is missing, is not UTF-8 JSON or its top level is not an object\n    async def update(self, key: Path, change: NoPayload) -> Dict[str, JsonValue]  # raise self._unsupported(\"update\")\n    async def delete(self, key: Path) -> None  # raise self._unsupported(\"delete\"); the file is untouched\n    async def list(self, query: NoPayload) -> List[Dict[str, JsonValue]]  # raise self._unsupported(\"list\")\nRemoved: erp_platform.storage.contracts.open_api_document_repository.OpenApiDocumentRepository.\n\nModule erp_platform.storage.problems.problem_repository (backend/platform/src/erp_platform/storage/problems/problem_repository.py):\nclass ProblemRepository(BaseRepository[ErrorCatalog, None, NoPayload, NoPayload, NoPayload]):\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None  # attributes path (Path), logger (Logger)\n    def _load(self) -> ErrorCatalog  # private sync: ErrorCatalog.load(self.path); on SEInvalidErrorCatalogException or pydantic ValidationError logs ERROR (type name only) and raises SEErrorCodeCatalogUnreadableError from error\n    async def create(self, payload: NoPayload) -> ErrorCatalog  # raise self._unsupported(\"create\")\n    async def read(self, key: None) -> Optional[ErrorCatalog]  # return await asyncio.to_thread(self._load); raises SEErrorCodeCatalogUnreadableError\n    async def update(self, key: None, change: NoPayload) -> ErrorCatalog  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> List[ErrorCatalog]  # unsupported\nPackage erp_platform.storage.problems.exceptions (file error_code_storage_errors.py, re-exported by __init__.py): class SEErrorCodeStorageError(Exception); class SEErrorCodeCatalogUnreadableError(SEErrorCodeStorageError). Moved unchanged from erp_platform.storage.catalogs.exceptions; erp_platform.storage.catalogs is removed.\n\nOther imports: ErrorCatalog from erp_models.errors.catalogs.error_catalog; SEInvalidErrorCatalogException from erp_models.errors.catalogs.exceptions; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.\nUnsupported operations log at ERROR \"Operation %s is not supported by %s.\" (from the base) and raise SEOperationNotSupportedError(\"Operation '<op>' is not supported. Not offered by <Class>.\").",
    "wave": 3
  },
  {
    "id": "K10",
    "title": "ContractService on BaseService, with the comparator as private methods",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K09"
    ],
    "files": [
      "backend/platform/src/erp_platform/service/contracts/contract_service.py",
      "backend/platform/src/erp_platform/service/contracts/contract_comparator.py"
    ],
    "brief": "Rebuild `ContractService` as one `<Entity>Service` on `BaseService` of erp-entities (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) in the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md):\n\n- Move every ClassVar and private method of `ContractComparator` into `ContractService` unchanged, its public `compare` becoming the private `_compare`; delete `contract_comparator.py`, so no collaborator class remains (AC 7).\n- The constructor takes `contracts: Optional[ContractRepository] = None` (attribute `contracts`, built by default with the service's logger) and ends with `logger: Optional[Logger] = None`.\n- `check` becomes `async` and awaits `self.contracts.read(...)`; it is a command beyond the five, listed in the class `Notes:` with the five unsupported operations (each `raise self._unsupported(\"<op>\")`, `Raises: SEOperationNotSupportedError: Always.`). Keep the existing `Notes:` (no export, JSON equality, additions pass, REQ-T05-05) and the log lines.\n- Comparison is pure CPU on dictionaries, so it stays sync; the file reads go through the repository's `asyncio.to_thread`.\n\nInterface (the tests and the code meet on it): Module erp_platform.service.contracts.contract_service (backend/platform/src/erp_platform/service/contracts/contract_service.py):\nclass ContractService(BaseService[ContractReport, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service\n    PATHS, COMPONENTS, SCHEMAS, PROPERTIES, ITEMS, PARAMETERS: ClassVar[str]; TYPE_KEYWORDS, HTTP_METHODS: ClassVar[Tuple[str, ...]]  # moved from ContractComparator, same values\n    def __init__(self, contracts: Optional[ContractRepository] = None, logger: Optional[Logger] = None) -> None\n        # self.logger = logger if logger else getLogger(__name__); self.contracts = contracts if contracts else ContractRepository(self.logger)\n    private sync helpers moved from ContractComparator, same bodies: _dict_of, _child, _pointer, _parameters_of, _compare_operation, _compare_path_item, _compare_paths, _compare_node, _compare_schemas, and\n    def _compare(self, baseline: Dict[str, JsonValue], current: Dict[str, JsonValue]) -> List[ContractChange]  # was ContractComparator.compare: breaking changes sorted by (location, kind.value)\n    async def create(self, payload: NoPayload) -> ContractReport  # raise self._unsupported(\"create\")\n    async def get(self, key: None) -> Optional[ContractReport]  # raise self._unsupported(\"get\")\n    async def update(self, key: None, change: NoPayload) -> ContractReport  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[ContractReport]  # unsupported\n    async def check(self, generated: Dict[str, JsonValue], document_path: Path, baseline_path: Optional[Path]) -> ContractReport\n        # command beyond the five, listed in the class Notes; committed = await self.contracts.read(document_path); stale = committed != generated; breaking changes = self._compare(baseline, committed) when baseline_path is given; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when a document cannot be read (or read returns None)\nRemoved: erp_platform.service.contracts.contract_comparator.ContractComparator.\n\nUsed from K02: erp_platform.storage.contracts.contract_repository.ContractRepository(logger: Optional[Logger] = None), async read(key: Path) -> Optional[Dict[str, JsonValue]].\nModels: ContractChange from erp_models.outputs.contracts.contract_change; ContractReport (stale, breaking_changes, passed) from erp_models.outputs.contracts.contract_report; ContractChangeKind from erp_models.outputs.contracts.enums; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.",
    "done_when": "`uv run --package platform pytest backend/platform/tests/service/contracts backend/platform/tests/contracts -n 2`, `uv run ruff check backend/platform/src/erp_platform/service/contracts` and `uv run mypy backend/platform/src/erp_platform/service/contracts` pass.",
    "interface": "Module erp_platform.service.contracts.contract_service (backend/platform/src/erp_platform/service/contracts/contract_service.py):\nclass ContractService(BaseService[ContractReport, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service\n    PATHS, COMPONENTS, SCHEMAS, PROPERTIES, ITEMS, PARAMETERS: ClassVar[str]; TYPE_KEYWORDS, HTTP_METHODS: ClassVar[Tuple[str, ...]]  # moved from ContractComparator, same values\n    def __init__(self, contracts: Optional[ContractRepository] = None, logger: Optional[Logger] = None) -> None\n        # self.logger = logger if logger else getLogger(__name__); self.contracts = contracts if contracts else ContractRepository(self.logger)\n    private sync helpers moved from ContractComparator, same bodies: _dict_of, _child, _pointer, _parameters_of, _compare_operation, _compare_path_item, _compare_paths, _compare_node, _compare_schemas, and\n    def _compare(self, baseline: Dict[str, JsonValue], current: Dict[str, JsonValue]) -> List[ContractChange]  # was ContractComparator.compare: breaking changes sorted by (location, kind.value)\n    async def create(self, payload: NoPayload) -> ContractReport  # raise self._unsupported(\"create\")\n    async def get(self, key: None) -> Optional[ContractReport]  # raise self._unsupported(\"get\")\n    async def update(self, key: None, change: NoPayload) -> ContractReport  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[ContractReport]  # unsupported\n    async def check(self, generated: Dict[str, JsonValue], document_path: Path, baseline_path: Optional[Path]) -> ContractReport\n        # command beyond the five, listed in the class Notes; committed = await self.contracts.read(document_path); stale = committed != generated; breaking changes = self._compare(baseline, committed) when baseline_path is given; raises SEOpenApiDocumentUnreadableError (erp_models.exceptions.errors) when a document cannot be read (or read returns None)\nRemoved: erp_platform.service.contracts.contract_comparator.ContractComparator.\n\nUsed from K02: erp_platform.storage.contracts.contract_repository.ContractRepository(logger: Optional[Logger] = None), async read(key: Path) -> Optional[Dict[str, JsonValue]].\nModels: ContractChange from erp_models.outputs.contracts.contract_change; ContractReport (stale, breaking_changes, passed) from erp_models.outputs.contracts.contract_report; ContractChangeKind from erp_models.outputs.contracts.enums; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.",
    "wave": 4
  },
  {
    "id": "K11",
    "title": "HealthService and ProblemService on BaseService",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K09"
    ],
    "files": [
      "backend/platform/src/erp_platform/service/health/health_service.py",
      "backend/platform/src/erp_platform/service/problems/problem_service.py"
    ],
    "brief": "Rebuild the platform's health and problem services, each one `<Entity>Service` on `BaseService` of erp-entities (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), in the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md). Problem bodies stay problem+json built from catalogue keys only (REQ-T05-03, docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md).\n\n- `HealthService`: the single resource is answered by `async get(None)`, which replaces `check`; the other four are `raise self._unsupported(\"<op>\")`, listed in `Notes:`.\n- `ProblemService`: no I/O in the constructor any more. It takes `problems: Optional[ProblemRepository] = None` (attribute `problems`, built by default on `error_codes_path` with the service's logger) and keeps the loaded catalogue in `catalog`. `problem(code, status)` becomes an async command beyond the five, listed in `Notes:` with the five unsupported operations. Keep its messages, its `SEProblemUnknownCodeError` and its Notes about free text.\n\nAGENT.md: logs at each level that applies, ERROR before raising, docstrings with `Raises:`. Leave `service/problems/exceptions/` unchanged.\n\nInterface (the tests and the code meet on it): Module erp_platform.service.health.health_service (backend/platform/src/erp_platform/service/health/health_service.py):\nclass HealthService(BaseService[HealthStatus, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: NoPayload) -> HealthStatus  # raise self._unsupported(\"create\")\n    async def get(self, key: None) -> Optional[HealthStatus]  # HealthStatus(status=HealthState.OK), logs DEBUG; single resource answered by get(None)\n    async def update(self, key: None, change: NoPayload) -> HealthStatus  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[HealthStatus]  # unsupported\n    # no check() method any more\n\nModule erp_platform.service.problems.problem_service (backend/platform/src/erp_platform/service/problems/problem_service.py):\nclass ProblemService(BaseService[ProblemDetails, str, NoPayload, NoPayload, NoPayload]):\n    def __init__(self, error_codes_path: Path, problems: Optional[ProblemRepository] = None, logger: Optional[Logger] = None) -> None\n        # attributes: error_codes_path (Path); logger; problems = problems if problems else ProblemRepository(error_codes_path, self.logger); catalog: Optional[ErrorCatalog] = None. No I/O in the constructor.\n    async def create(self, payload: NoPayload) -> ProblemDetails  # unsupported\n    async def get(self, key: str) -> Optional[ProblemDetails]  # unsupported\n    async def update(self, key: str, change: NoPayload) -> ProblemDetails  # unsupported\n    async def delete(self, key: str) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[ProblemDetails]  # unsupported\n    async def problem(self, code: str, status: int) -> ProblemDetails\n        # command beyond the five, listed in Notes; loads the catalogue once (self.catalog = await self.problems.read(None)) and keeps it; returns ProblemDetails(title=entry.title, status=status, detail=entry.why, code=code)\n        # raises SEProblemUnknownCodeError (erp_platform.service.problems.exceptions) for a code not in the catalogue (logged ERROR); SEErrorCodeCatalogUnreadableError (erp_platform.storage.problems.exceptions) propagates when the catalogue cannot be read\n\nUsed from K02: erp_platform.storage.problems.problem_repository.ProblemRepository(path: Path, logger: Optional[Logger] = None), async read(key: None) -> Optional[ErrorCatalog].\nModels: HealthStatus from erp_models.schema.responses.health.health_status; HealthState from erp_models.schema.responses.health.enums; ProblemDetails from erp_models.schema.responses.problems.problem_details; ErrorCatalog from erp_models.errors.catalogs.error_catalog; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.",
    "done_when": "`uv run --package platform pytest backend/platform/tests/service/health backend/platform/tests/service/problems -n 2`, `uv run ruff check backend/platform/src/erp_platform/service` and `uv run mypy backend/platform/src/erp_platform/service` pass.",
    "interface": "Module erp_platform.service.health.health_service (backend/platform/src/erp_platform/service/health/health_service.py):\nclass HealthService(BaseService[HealthStatus, None, NoPayload, NoPayload, NoPayload]):  # BaseService of erp_entities.service.base_service\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: NoPayload) -> HealthStatus  # raise self._unsupported(\"create\")\n    async def get(self, key: None) -> Optional[HealthStatus]  # HealthStatus(status=HealthState.OK), logs DEBUG; single resource answered by get(None)\n    async def update(self, key: None, change: NoPayload) -> HealthStatus  # unsupported\n    async def delete(self, key: None) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[HealthStatus]  # unsupported\n    # no check() method any more\n\nModule erp_platform.service.problems.problem_service (backend/platform/src/erp_platform/service/problems/problem_service.py):\nclass ProblemService(BaseService[ProblemDetails, str, NoPayload, NoPayload, NoPayload]):\n    def __init__(self, error_codes_path: Path, problems: Optional[ProblemRepository] = None, logger: Optional[Logger] = None) -> None\n        # attributes: error_codes_path (Path); logger; problems = problems if problems else ProblemRepository(error_codes_path, self.logger); catalog: Optional[ErrorCatalog] = None. No I/O in the constructor.\n    async def create(self, payload: NoPayload) -> ProblemDetails  # unsupported\n    async def get(self, key: str) -> Optional[ProblemDetails]  # unsupported\n    async def update(self, key: str, change: NoPayload) -> ProblemDetails  # unsupported\n    async def delete(self, key: str) -> None  # unsupported\n    async def list(self, query: NoPayload) -> CursorPage[ProblemDetails]  # unsupported\n    async def problem(self, code: str, status: int) -> ProblemDetails\n        # command beyond the five, listed in Notes; loads the catalogue once (self.catalog = await self.problems.read(None)) and keeps it; returns ProblemDetails(title=entry.title, status=status, detail=entry.why, code=code)\n        # raises SEProblemUnknownCodeError (erp_platform.service.problems.exceptions) for a code not in the catalogue (logged ERROR); SEErrorCodeCatalogUnreadableError (erp_platform.storage.problems.exceptions) propagates when the catalogue cannot be read\n\nUsed from K02: erp_platform.storage.problems.problem_repository.ProblemRepository(path: Path, logger: Optional[Logger] = None), async read(key: None) -> Optional[ErrorCatalog].\nModels: HealthStatus from erp_models.schema.responses.health.health_status; HealthState from erp_models.schema.responses.health.enums; ProblemDetails from erp_models.schema.responses.problems.problem_details; ErrorCatalog from erp_models.errors.catalogs.error_catalog; CursorPage from erp_models.paging.cursor_page; NoPayload from erp_models.base.no_payload; SEOperationNotSupportedError from erp_models.exceptions.errors.",
    "wave": 4
  },
  {
    "id": "K12",
    "title": "Platform api: one provider per service, get(None), the 405 handler",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K06",
      "K10",
      "K11",
      "K14"
    ],
    "files": [
      "backend/platform/src/erp_platform/api/dependencies.py",
      "backend/platform/src/erp_platform/api/app_factory.py",
      "backend/platform/src/erp_platform/api/v1/health.py",
      "backend/platform/src/erp_platform/api/exception_handlers/problem_handler.py",
      "backend/platform/conf/catalogs/error_codes.yaml"
    ],
    "brief": "Wire the platform api in the shape of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, Wiring) and D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), keeping every error problem+json (REQ-T05-03, docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md). The API page is docs/technical/interfaces/api.md.\n\n- `api/dependencies.py`: one `get_<entity>_service(request)` per service (contract, health, problem), reading `request.app.state.<entity>_service`, plus `get_logger`.\n- `api/app_factory.py`: build the three services once on `app.state`. Register the K01.39 handler `OperationNotSupportedHandler` of erp_context for `SEOperationNotSupportedError` (405), on the platform's `ErrorCatalog` loaded with `ErrorCatalog.load(Path(config.error_codes_path))`, as the refusal catalogue already is. Share one `CompanyContextService` between it and the middleware. Update the `Notes:` and the docstring of `build`.\n- `conf/catalogs/error_codes.yaml`: add the `OPERATION-NOT-SUPPORTED-01` entry with the keys of `backend/models/conf/catalogs/error_codes.yaml`, whose front-end texts K01.39 added.\n- `api/v1/health.py`: `await service.get(None)`, with a `None` answered 404 (D576).\n- `api/exception_handlers/problem_handler.py`: await the now async `problem_service.problem`.\n\nThe committed `backend/platform/openapi.json` and `bruno/platform/` must not change (AC 11): add no route, keep the response models and tags. Then run the convention tests that K06 turned on for platform and fix what they find in `backend/platform/src` within your files; report anything outside them in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Module erp_platform.api.dependencies (module-level providers, allowed in api/dependencies.py):\n  def get_logger(request: Request) -> Logger  # request.app.state.logger\n  def get_contract_service(request: Request) -> ContractService  # request.app.state.contract_service\n  def get_health_service(request: Request) -> HealthService  # request.app.state.health_service\n  def get_problem_service(request: Request) -> ProblemService  # request.app.state.problem_service\n\nModule erp_platform.api.v1.health: router = APIRouter(prefix=\"/v1/health\", tags=[\"Health\"])\n  @router.get(\"\", status_code=200, response_model=HealthStatus)\n  async def get_health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus\n    # health = await service.get(None); None -> raise HTTPException(status_code=404); answers {\"status\": \"ok\"} as before; OpenAPI unchanged\n\nModule erp_platform.api.app_factory: class AppFactory  # __init__(self, config: PlatformConfig, logger: Optional[Logger] = None) and @classmethod create(cls) -> FastAPI unchanged\n  def build(self) -> FastAPI\n    # builds each service once on app.state: logger, contract_service = ContractService(logger=self.logger), health_service = HealthService(self.logger), problem_service = ProblemService(Path(config.error_codes_path), logger=self.logger)\n    # ProblemHandler(problem_service, self.logger).register(app)\n    # one CompanyContextService(RequestContextStore(), self.logger) shared by CompanyContextMiddleware and the 405 handler\n    # app.add_exception_handler(SEOperationNotSupportedError, OperationNotSupportedHandler(ErrorCatalog.load(Path(config.error_codes_path)), context, self.logger))\n    # raises SEInvalidErrorCatalogException (erp_models.errors.catalogs.exceptions) when the catalogue cannot be loaded, logged at ERROR before\n\nModule erp_platform.api.exception_handlers.problem_handler: class ProblemHandler  # ClassVars and __init__(self, problem_service: ProblemService, logger: Optional[Logger] = None) unchanged\n  def register(self, app: FastAPI) -> None\n  async def _respond(self, code: str, status: int) -> JSONResponse  # awaits self.problem_service.problem(code, status)\n  async def handle_http / handle_validation / handle_unexpected(self, request: Request, error: Exception) -> JSONResponse  # same answers as before\n\nbackend/platform/conf/catalogs/error_codes.yaml gains OPERATION-NOT-SUPPORTED-01 (title errors.operation_not_supported_01.title, why errors.operation_not_supported_01.why, action errors.operation_not_supported_01.action, reference OPERATION-NOT-SUPPORTED-01), copied from backend/models/conf/catalogs/error_codes.yaml.\nAn SEOperationNotSupportedError reached through the platform app answers 405, application/problem+json, code SEOperationNotSupportedError.CODE (OPERATION-NOT-SUPPORTED-01), body members within {type,title,status,detail,code,action,reference,instance}, never the error message.\n\nUsed: OperationNotSupportedHandler(catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) from erp_context.api.problems.operation_not_supported_handler (K01.39); SEOperationNotSupportedError from erp_models.exceptions.errors; ErrorCatalog from erp_models.errors.catalogs.error_catalog; PlatformConfig from erp_models.configuration.platform_config; ContractService (K03), HealthService.get(key: None) and ProblemService.problem(code, status) async (K04).",
    "done_when": "`uv run --package platform pytest backend/platform/tests -n 2` (including `tests/contracts`, so openapi.json is unchanged), `uv run pytest tests/conventions -n 2`, `uv run ruff check backend/platform` and `uv run mypy backend/platform/src` pass; `git diff --exit-code backend/platform/openapi.json bruno/platform` shows no change.",
    "interface": "Module erp_platform.api.dependencies (module-level providers, allowed in api/dependencies.py):\n  def get_logger(request: Request) -> Logger  # request.app.state.logger\n  def get_contract_service(request: Request) -> ContractService  # request.app.state.contract_service\n  def get_health_service(request: Request) -> HealthService  # request.app.state.health_service\n  def get_problem_service(request: Request) -> ProblemService  # request.app.state.problem_service\n\nModule erp_platform.api.v1.health: router = APIRouter(prefix=\"/v1/health\", tags=[\"Health\"])\n  @router.get(\"\", status_code=200, response_model=HealthStatus)\n  async def get_health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus\n    # health = await service.get(None); None -> raise HTTPException(status_code=404); answers {\"status\": \"ok\"} as before; OpenAPI unchanged\n\nModule erp_platform.api.app_factory: class AppFactory  # __init__(self, config: PlatformConfig, logger: Optional[Logger] = None) and @classmethod create(cls) -> FastAPI unchanged\n  def build(self) -> FastAPI\n    # builds each service once on app.state: logger, contract_service = ContractService(logger=self.logger), health_service = HealthService(self.logger), problem_service = ProblemService(Path(config.error_codes_path), logger=self.logger)\n    # ProblemHandler(problem_service, self.logger).register(app)\n    # one CompanyContextService(RequestContextStore(), self.logger) shared by CompanyContextMiddleware and the 405 handler\n    # app.add_exception_handler(SEOperationNotSupportedError, OperationNotSupportedHandler(ErrorCatalog.load(Path(config.error_codes_path)), context, self.logger))\n    # raises SEInvalidErrorCatalogException (erp_models.errors.catalogs.exceptions) when the catalogue cannot be loaded, logged at ERROR before\n\nModule erp_platform.api.exception_handlers.problem_handler: class ProblemHandler  # ClassVars and __init__(self, problem_service: ProblemService, logger: Optional[Logger] = None) unchanged\n  def register(self, app: FastAPI) -> None\n  async def _respond(self, code: str, status: int) -> JSONResponse  # awaits self.problem_service.problem(code, status)\n  async def handle_http / handle_validation / handle_unexpected(self, request: Request, error: Exception) -> JSONResponse  # same answers as before\n\nbackend/platform/conf/catalogs/error_codes.yaml gains OPERATION-NOT-SUPPORTED-01 (title errors.operation_not_supported_01.title, why errors.operation_not_supported_01.why, action errors.operation_not_supported_01.action, reference OPERATION-NOT-SUPPORTED-01), copied from backend/models/conf/catalogs/error_codes.yaml.\nAn SEOperationNotSupportedError reached through the platform app answers 405, application/problem+json, code SEOperationNotSupportedError.CODE (OPERATION-NOT-SUPPORTED-01), body members within {type,title,status,detail,code,action,reference,instance}, never the error message.\n\nUsed: OperationNotSupportedHandler(catalog: ErrorCatalog, context: CompanyContextService, logger: Optional[Logger] = None) from erp_context.api.problems.operation_not_supported_handler (K01.39); SEOperationNotSupportedError from erp_models.exceptions.errors; ErrorCatalog from erp_models.errors.catalogs.error_catalog; PlatformConfig from erp_models.configuration.platform_config; ContractService (K03), HealthService.get(key: None) and ProblemService.problem(code, status) async (K04).",
    "wave": 7
  },
  {
    "id": "K13",
    "title": "platform README, graph and API page",
    "agent": "doc-writer",
    "depends_on": [
      "K12"
    ],
    "files": [
      "backend/platform/README.md",
      "backend/platform/.graphify/",
      "docs/technical/interfaces/api.md"
    ],
    "brief": "Update the platform documentation after its conversion (TKT-29, the `readme` skill), from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) and REQ-T05-03 (docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md):\n\n- `backend/platform/README.md`: replace `ContractComparator`, `OpenApiDocumentRepository`, `ErrorCodeRepository`, `storage/catalogs/` and the sync `check`/`problem` with the 3 services (`ContractService` with the comparison as private methods and its `check` command, `HealthService` answering `get(None)`, `ProblemService` with its `problem` command) and the 2 repositories (`ContractRepository`, `ProblemRepository`). Describe the providers of `api/dependencies.py`, the 405 problem+json answer of `SEOperationNotSupportedError` registered by the factory, and the `OPERATION-NOT-SUPPORTED-01` catalogue entry. Update the How it works steps with links to each file, the Mermaid diagram and the Structure tree. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`.\n- `docs/technical/interfaces/api.md` (\"How a service is served\" note): state that `platform` answers through `ContractService`, `HealthService` and `ProblemService`, `GET /v1/health` through `get(None)`, and that its factory registers the 405 handler. Name no removed class, and change nothing about openapi.json or the Bruno collection, which stay the same.\n\nDo not touch `backend/README.md` (a container, redrawn at integration) or any page of `docs/specs/`.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing; `uv run pytest tests/layout/test_repository_paths.py -n 2` passes; `grep -nE \"ContractComparator|OpenApiDocumentRepository|ErrorCodeRepository\" backend/platform/README.md docs/technical/interfaces/api.md` finds nothing.",
    "interface": "",
    "wave": 8
  },
  {
    "id": "K14",
    "title": "Convention tests use a package still pending its layout",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K15"
    ],
    "wave": 6,
    "files": [
      "tests/conventions/entities/test_entity_layer_scanner.py",
      "tests/conventions/entities/test_entity_layers.py",
      "tests/conventions/shared_names/test_shared_name_scanner.py"
    ],
    "brief": "K06 of ticket T1.43 (docs/tickets/T1.43/TICKET.md) took `platform` off LAYOUT_PENDING and ENTITY_LAYERS_PENDING handling in tests/conventions/helpers.py (plan change approved by the person on 2026-12-01). These three convention test files still build a fake service named `platform` as their example of a package that waits for its layout, so six cases fail: test_entity_layer_scanner.py::test_a_broken_service_whose_name_is_layout_pending_is_skipped (4 cases), test_entity_layers.py::test_the_repository_follows_the_rule[stray_layer_files] and test_shared_name_scanner.py::test_a_package_pending_the_layout_is_skipped. Change the example name in each to a package that is still listed in the pending set the test reads (read tests/conventions/helpers.py; e.g. `devops` if it is still in ENTITY_LAYERS_PENDING or LAYOUT_PENDING), or read the name from that set instead of hard-coding it, so the tests keep checking the same rule. Do not change tests/conventions/helpers.py or any rule.",
    "done_when": "`uv run pytest tests/conventions/entities tests/conventions/shared_names -n 2` passes; `uv run ruff check` and `uv run ruff format --check` on the three files pass."
  },
  {
    "id": "K15",
    "title": "Platform entity folders named after their entity",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K03",
      "K04",
      "K09",
      "K10",
      "K11"
    ],
    "wave": 5,
    "files": [
      "backend/platform/src/erp_platform/service/contract/__init__.py",
      "backend/platform/src/erp_platform/service/contract/contract_service.py",
      "backend/platform/src/erp_platform/service/contracts/__init__.py",
      "backend/platform/src/erp_platform/service/contracts/contract_service.py",
      "backend/platform/src/erp_platform/service/problem/__init__.py",
      "backend/platform/src/erp_platform/service/problem/exceptions/__init__.py",
      "backend/platform/src/erp_platform/service/problem/exceptions/problem_errors.py",
      "backend/platform/src/erp_platform/service/problem/problem_service.py",
      "backend/platform/src/erp_platform/service/problems/__init__.py",
      "backend/platform/src/erp_platform/service/problems/exceptions/__init__.py",
      "backend/platform/src/erp_platform/service/problems/exceptions/problem_errors.py",
      "backend/platform/src/erp_platform/service/problems/problem_service.py",
      "backend/platform/src/erp_platform/storage/contract/__init__.py",
      "backend/platform/src/erp_platform/storage/contract/contract_repository.py",
      "backend/platform/src/erp_platform/storage/contracts/__init__.py",
      "backend/platform/src/erp_platform/storage/contracts/contract_repository.py",
      "backend/platform/src/erp_platform/storage/problem/__init__.py",
      "backend/platform/src/erp_platform/storage/problem/exceptions/__init__.py",
      "backend/platform/src/erp_platform/storage/problem/exceptions/error_code_storage_errors.py",
      "backend/platform/src/erp_platform/storage/problem/problem_repository.py",
      "backend/platform/src/erp_platform/storage/problems/__init__.py",
      "backend/platform/src/erp_platform/storage/problems/exceptions/__init__.py",
      "backend/platform/src/erp_platform/storage/problems/exceptions/error_code_storage_errors.py",
      "backend/platform/src/erp_platform/storage/problems/problem_repository.py",
      "backend/platform/tests/service/contract/contract_service/conftest.py",
      "backend/platform/tests/service/contract/contract_service/helpers.py",
      "backend/platform/tests/service/contract/contract_service/test_comparison.py",
      "backend/platform/tests/service/contract/contract_service/test_contract_service.py",
      "backend/platform/tests/service/contract/contract_service/test_unsupported_operations.py",
      "backend/platform/tests/service/contracts/contract_service/conftest.py",
      "backend/platform/tests/service/contracts/contract_service/helpers.py",
      "backend/platform/tests/service/contracts/contract_service/test_comparison.py",
      "backend/platform/tests/service/contracts/contract_service/test_contract_service.py",
      "backend/platform/tests/service/contracts/contract_service/test_unsupported_operations.py",
      "backend/platform/tests/service/problem/problem_service/test_problem_service.py",
      "backend/platform/tests/service/problem/problem_service/test_unsupported_operations.py",
      "backend/platform/tests/service/problems/problem_service/test_problem_service.py",
      "backend/platform/tests/service/problems/problem_service/test_unsupported_operations.py",
      "backend/platform/tests/storage/contract/contract_repository/test_contract_repository.py",
      "backend/platform/tests/storage/contract/contract_repository/test_unsupported_operations.py",
      "backend/platform/tests/storage/contracts/contract_repository/test_contract_repository.py",
      "backend/platform/tests/storage/contracts/contract_repository/test_unsupported_operations.py",
      "backend/platform/tests/storage/problem/problem_repository/test_problem_repository.py",
      "backend/platform/tests/storage/problem/problem_repository/test_unsupported_operations.py",
      "backend/platform/tests/storage/problems/problem_repository/test_problem_repository.py",
      "backend/platform/tests/storage/problems/problem_repository/test_unsupported_operations.py",
      "backend/platform/src/erp_platform/api/app_factory.py",
      "backend/platform/src/erp_platform/api/exception_handlers/problem_handler.py",
      "backend/platform/tests/contracts/test_real_document_changes.py",
      "backend/platform/tests/contracts/conftest.py",
      "backend/platform/tests/contracts/test_contract_baseline.py",
      "backend/platform/tests/api/test_app_factory.py",
      "backend/platform/tests/api/exception_handlers/test_problem_handler.py"
    ],
    "brief": "Ticket T1.43 (docs/tickets/T1.43/TICKET.md), plan change approved by the person on 2026-12-01. K06 took platform off ENTITY_LAYERS_PENDING, so tests/conventions/entities (EntityLayerScanner) now checks platform: it wants service/<entity>/<entity>_service.py and storage/<entity>/<entity>_repository.py, the folder named after the entity. Move backend/platform/src/erp_platform/service/contracts/ to service/contract/, service/problems/ to service/problem/, storage/contracts/ to storage/contract/ and storage/problems/ to storage/problem/ (git mv, keeping every file name and its exceptions/ sub-package), and their tests backend/platform/tests/service/contracts/ → tests/service/contract/, tests/service/problems/ → tests/service/problem/, tests/storage/contracts/ → tests/storage/contract/, tests/storage/problems/ → tests/storage/problem/. Rewrite every import (erp_platform.service.contracts → erp_platform.service.contract, …problems → …problem, same for storage; tests.service.contracts → tests.service.contract, etc.) in the files listed, including api/app_factory.py, api/exception_handlers/problem_handler.py, tests/contracts/ and tests/api/. Remove the old folders entirely (no redundancy). Change no behaviour and no class name. Do not change tests/conventions or its pending lists. Interface: modules move, classes and signatures stay. erp_platform.service.contract.contract_service.ContractService, erp_platform.service.problem.problem_service.ProblemService (with erp_platform.service.problem.exceptions), erp_platform.storage.contract.contract_repository.ContractRepository, erp_platform.storage.problem.problem_repository.ProblemRepository (with erp_platform.storage.problem.exceptions); the old modules erp_platform.service.contracts, erp_platform.service.problems, erp_platform.storage.contracts and erp_platform.storage.problems no longer exist.",
    "done_when": "`uv run pytest tests/conventions/entities -n 2` passes for the stray_layer_files rule on platform; `uv run --package platform pytest backend/platform/tests -n 2`, `uv run ruff check backend/platform` and `uv run mypy backend/platform/src` pass; `ls backend/platform/src/erp_platform/service backend/platform/src/erp_platform/storage` shows no contracts/ or problems/ folder.",
    "interface": "Interface: modules move, classes and signatures stay. erp_platform.service.contract.contract_service.ContractService, erp_platform.service.problem.problem_service.ProblemService (with erp_platform.service.problem.exceptions), erp_platform.storage.contract.contract_repository.ContractRepository, erp_platform.storage.problem.problem_repository.ProblemRepository (with erp_platform.storage.problem.exceptions); the old modules erp_platform.service.contracts, erp_platform.service.problems, erp_platform.storage.contracts and erp_platform.storage.problems no longer exist."
  }
]
```

</details>
