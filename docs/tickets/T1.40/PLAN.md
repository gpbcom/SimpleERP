**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
<!-- /ticket:specs -->

## Summary

T1.40 turns the closed `devops` service's 16 service classes into 8 services and its 4 storage classes into 4 repositories, one per entity. They are built on devops's own copies of `BaseService`, `BaseRepository`, `NoPayload`, `SEOperationNotSupportedError` and the 405 handler (D576, D388). The plan has 20 tasks in 7 waves:

- **Wave 1:** 8 test-writers, one per concern: the bases and shared read errors, the new and changed models, the local repositories, the GitHub repositories, `RequestService`, the read services, the triage, health, configuration and log services, and the API. The API task also takes a snapshot of `openapi.json` before anything changes.
- **Wave 2:** the bases, `NoPayload`, the error and the shared read errors; the models (`TriageCreation`, the `target` and `time_left` fields of `Triage`, `ReadIssue.id` and `html_url`, `GithubIssueQuery`, `GithubSubIssueLink`, `IntakeRecordQuery`).
- **Wave 3:** `RequestRepository` with `ConfigurationRepository`; `UserTicketRepository` with `VulnerabilityRepository`; `TriageService`, `HealthService` and `LogService`.
- **Wave 4:** `ConfigurationService`, `RequestService`, `UserTicketService` with `UserFeatureService`, and `TicketDraftService`.
- **Wave 5:** the API layer: providers, `AppFactory`, `OperationProblemHandler`, and async routers that call the five methods and map the created request to the receipt.
- **Wave 6:** a cleanup task that removes every old module once nothing imports it.
- **Wave 7:** the `devops` README and its graph.

Each pair of tests and code shares one pinned interface. Every service and repository test file includes one parametrised test of the class's unsupported operations.

## Assumptions

- The roadmap names no use case, business rule, entity or flow for this refactor; the criteria restate the roadmap's done-when and cite D576 and D388 only. check_ticket.py was not run (no shell available), so the criteria format is unverified.
- The roadmap row names backend/devops (backend/services/devops until T1.37); the ticket works on whichever path exists when it runs.
- Which of the 16 current classes merge into which of the 8 services is left to the plan.
- Technical page link has no heading anchor, because its target heading is a long free-text title.
- tests-evidences/ holds a .gitkeep so the empty folder is tracked.
- Path: T1.37 is a prerequisite of T1.38, which is a prerequisite of T1.40, so the plan names `backend/devops/`. Every brief tells the worker to use `backend/services/devops/` and the same sub-paths if the move has not happened when it runs (TICKET.md, Assumptions).
- T1.38's exact file names are not known yet. The plan uses D576's shapes, `exceptions/<model>_exceptions.py` and `exceptions/<domain>_errors.py`. Where T1.38 named a file differently, the task extends or deletes T1.38's file and reports its name.
- The facts give no interface for T1.39. devops's own copies mirror the open library's places: `erp_devops/entities/base_service.py` and `base_repository.py` (mirroring `erp_entities`), `erp_devops/models/base/no_payload.py`, and `erp_devops/models/exceptions/operation_errors.py`. If T1.39's layer rules look for the closed service's copies elsewhere, the worker reports it in blocked_by instead of editing `tests/conventions/`, which is outside the ticket's area.
- Entity folders and classes use singular names, `<entity>/<entity>_service.py` and `<entity>/<entity>_repository.py`. Services: request, user_ticket, user_feature, ticket_draft, triage, health, configuration, log, giving `RequestService`, `UserTicketService`, `UserFeatureService`, `TicketDraftService`, `TriageService`, `HealthService`, `ConfigurationService`, `LogService`. Repositories: request, user_ticket, vulnerability, configuration, giving `RequestRepository`, `UserTicketRepository`, `VulnerabilityRepository`, `ConfigurationRepository`.
- The 16 to 8 merge (TICKET.md leaves it to the plan):
  - `IntakeService`, `RouteSelector`, `SummarySanitiser`, `ScreenshotMasker`, `CallRetrier`, `ListPager` and `RequestReader`'s list and get become `RequestService`;
  - `IssueReader` and `TicketLabelReader` become `UserTicketService` and `UserFeatureService`;
  - `RequestReader.next_draft` becomes `TicketDraftService`;
  - `TriageService`, `TriagePrioritiser`, `Clock` and `SystemClock` become `TriageService`;
  - `HealthService` stays `HealthService`, `ConfigService` becomes `ConfigurationService`, and `LoggingService` becomes `LogService`.

  The 4 to 4 storage mapping:
  - `IntakeRecordRepository` becomes `RequestRepository`;
  - `GithubAppClient`'s issues and `SecretFileReader` become `UserTicketRepository`;
  - `GithubAppClient`'s advisory and `SecretFileReader` become `VulnerabilityRepository`;
  - `ConfigFileRepository` becomes `ConfigurationRepository`.
- Every service's `list` returns devops's `ListPage`, its counterpart of `CursorPage`, and every repository's `list` returns a `List` of records. The five methods are async in both bases.
- The local-disk repositories run their blocking file reads and writes through `asyncio.to_thread`, so that the endpoints, now async, never hold the event loop.
- `AppFactory.create` stays sync, as AGENT.md requires. It awaits `ConfigurationService.get(None)` on its own event loop in a worker thread, because uvicorn calls the factory inside its running loop, and an invalid configuration still fails before the application exists.
- `LogService` supports none of the five operations and keeps `configure()` as a named command. It reads its YAML in the service layer, because the roadmap lists no logs repository.
- An unsupported operation is answered 405 with the existing catalogue code `DEVOPS-REQUEST-01`, as the reads already reuse it with 404. No new error code is invented.
- `TriagePrioritiser.rank` (T1.11's priority from reach) is kept as the named command `rank` of `TriageService`, although the roadmap lists only `check`, `acknowledge`, `resolve` and `flag_late`. Making it private would leave T1.11's behaviour unreachable.
- `Clock` and `SystemClock` become an optional `clock: Callable[[], datetime]` argument and a private `_now()`. The tests pass a fixed clock's bound `now`.
- `Triage.target` is `Optional[TriageTarget]` and defaults to None, and `Triage.time_left` defaults to an empty `TriageTimeLeft`. `create`, `check`, `acknowledge` and `resolve` fill them.
- A repository may have no public method beyond the five, so:
  - the GitHub label search becomes `list(GithubIssueQuery)`;
  - the sub-issue link becomes `update(number, GithubSubIssueLink)`;
  - the recently-changed order becomes `list(IntakeRecordQuery)`;
  - `ReadIssue` gains `id` and `html_url` and becomes the issue record, replacing `GithubIssue`, which is removed.
- The GitHub App authentication and the private key read are private methods repeated in both GitHub repositories, as D576 allows for private methods across one package's repositories.
- Exception class names are kept (`SEIntakeRefusedError`, `SEReadNotFoundError`, ...). Only their modules move, to `service/request/exceptions/`, `service/exceptions/` (the read family several services share), `storage/request/exceptions/`, `storage/configuration/exceptions/` and `storage/exceptions/` (the GitHub and secret families).
- devops commits no `openapi.json` and has no Bruno collection. Criterion 4 is proved by a snapshot of `app.openapi()`, taken by the API test task before any code changes, which a test compares with the new application. The Bruno part holds because no devops collection exists.
- Old modules are removed in one last cleanup task, after the API switches, so that each wave keeps the old application importable. The tests written first stay red until their implementation lands.
- `UserFeatureService.get` is unsupported, since no route reads one USER feature. `TriageService` is not wired into the application, since it has no route today.
- The pages that name removed classes are only READMEs: devops's own README, which task K20 updates, and the container READMEs, which `ticket_tree.py integrate` redraws. `ScreenshotMasker` in `frontend/devops/README.md` is the Vue component, which stays. No page of `docs/specs/` or `docs/technical/` names a removed class.
- No relayed user request was acted on: this plan follows only the computed brief and TICKET.md.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10) | 2 of 2 |
| 3 | [K11](#k11), [K12](#k12), [K13](#k13) | 3 of 3 |
| 4 | [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) | 4 of 4 |
| 5 | [K18](#k18) | 1 of 1 |
| 6 | [K19](#k19), [K21](#k21) | 2 of 2 |
| 7 | [K20](#k20) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of devops's own bases, NoPayload, the unsupported-operation error and the shared read errors | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K02](#k02) Tests of the new and changed devops models | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K03](#k03) Tests of RequestRepository and ConfigurationRepository | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K04](#k04) Tests of UserTicketRepository and VulnerabilityRepository | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K05](#k05) Tests of RequestService | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K06](#k06) Tests of UserTicketService, UserFeatureService and TicketDraftService | 🧪 test-writer | none | [K16](#k16), [K17](#k17) |
| 1 | [K07](#k07) Tests of TriageService, HealthService, ConfigurationService and LogService | 🧪 test-writer | none | [K13](#k13), [K14](#k14) |
| 1 | [K08](#k08) Tests of the devops API layer, its 405 handler and the unchanged OpenAPI document | 🧪 test-writer | none | [K18](#k18) |
| 2 | [K09](#k09) devops's own bases, NoPayload, SEOperationNotSupportedError and the shared read errors | 🐍 implementer | [K01](#k01) | [K11](#k11), [K12](#k12), [K13](#k13), [K15](#k15), [K16](#k16), [K17](#k17) |
| 2 | [K10](#k10) The devops models the new layers carry | 🐍 implementer | [K02](#k02) | [K11](#k11), [K12](#k12), [K13](#k13), [K21](#k21) |
| 3 | [K11](#k11) RequestRepository and ConfigurationRepository | 🐍 implementer | [K03](#k03), [K09](#k09), [K10](#k10) | [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) |
| 3 | [K12](#k12) UserTicketRepository and VulnerabilityRepository | 🐍 implementer | [K04](#k04), [K09](#k09), [K10](#k10) | [K15](#k15), [K16](#k16) |
| 3 | [K13](#k13) TriageService, HealthService and LogService on BaseService | 🐍 implementer | [K07](#k07), [K09](#k09), [K10](#k10) | [K18](#k18) |
| 4 | [K14](#k14) ConfigurationService on BaseService | 🐍 implementer | [K07](#k07), [K11](#k11) | [K18](#k18) |
| 4 | [K15](#k15) RequestService: intake, sanitising, routing, masking, retries and the request reads in one service | 🐍 implementer | [K05](#k05), [K09](#k09), [K11](#k11), [K12](#k12) | [K18](#k18), [K21](#k21) |
| 4 | [K16](#k16) UserTicketService and UserFeatureService | 🐍 implementer | [K06](#k06), [K09](#k09), [K11](#k11), [K12](#k12) | [K18](#k18), [K21](#k21) |
| 4 | [K17](#k17) TicketDraftService | 🐍 implementer | [K06](#k06), [K09](#k09), [K11](#k11) | [K18](#k18) |
| 5 | [K18](#k18) The devops API on the new services: providers, AppFactory, the 405 handler and async routers | 🐍 implementer | [K08](#k08), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) | [K19](#k19) |
| 6 | [K19](#k19) Remove the old devops service and storage classes and check the whole service | 🐍 implementer | [K18](#k18) | [K20](#k20) |
| 7 | [K20](#k20) The devops README and its graph | 📝 doc-writer | [K19](#k19) | none |
| 6 | [K21](#k21) Point test_page_filter.py at the code that replaced ListPager | 🐍 implementer | [K10](#k10), [K15](#k15), [K16](#k16) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of devops's own bases, NoPayload, the unsupported-operation error and the shared read errors"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the new and changed devops models"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of RequestRepository and ConfigurationRepository"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of UserTicketRepository and VulnerabilityRepository"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of RequestService"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests of UserTicketService, UserFeatureService and TicketDraftService"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests of TriageService, HealthService, ConfigurationService and LogService"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests of the devops API layer, its 405 handler and the unchanged OpenAPI document"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>devops's own bases, NoPayload, SEOperationNotSupportedError and the shared read errors"]:::implementer
    K10["K10 · 🐍 implementer<br/>The devops models the new layers carry"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K11["K11 · 🐍 implementer<br/>RequestRepository and ConfigurationRepository"]:::implementer
    K12["K12 · 🐍 implementer<br/>UserTicketRepository and VulnerabilityRepository"]:::implementer
    K13["K13 · 🐍 implementer<br/>TriageService, HealthService and LogService on BaseService"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K14["K14 · 🐍 implementer<br/>ConfigurationService on BaseService"]:::implementer
    K15["K15 · 🐍 implementer<br/>RequestService: intake, sanitising, routing, masking, retries and the request reads in one service"]:::implementer
    K16["K16 · 🐍 implementer<br/>UserTicketService and UserFeatureService"]:::implementer
    K17["K17 · 🐍 implementer<br/>TicketDraftService"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K18["K18 · 🐍 implementer<br/>The devops API on the new services: providers, AppFactory, the 405 handler and async routers"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K19["K19 · 🐍 implementer<br/>Remove the old devops service and storage classes and check the whole service"]:::implementer
    K21["K21 · 🐍 implementer<br/>Point test_page_filter.py at the code that replaced ListPager"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K20["K20 · 📝 doc-writer<br/>The devops README and its graph"]:::doc_writer
  end
  K01 --> K09
  K02 --> K10
  K03 --> K11
  K09 --> K11
  K10 --> K11
  K04 --> K12
  K09 --> K12
  K10 --> K12
  K07 --> K13
  K09 --> K13
  K10 --> K13
  K07 --> K14
  K11 --> K14
  K05 --> K15
  K09 --> K15
  K11 --> K15
  K12 --> K15
  K06 --> K16
  K09 --> K16
  K11 --> K16
  K12 --> K16
  K06 --> K17
  K09 --> K17
  K11 --> K17
  K08 --> K18
  K13 --> K18
  K14 --> K18
  K15 --> K18
  K16 --> K18
  K17 --> K18
  K18 --> K19
  K19 --> K20
  K10 --> K21
  K15 --> K21
  K16 --> K21
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of devops's own bases, NoPayload, the unsupported-operation error and the shared read errors

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/entities/test_base_service.py`
- `backend/devops/tests/entities/test_base_repository.py`
- `backend/devops/tests/entities/sample_service.py`
- `backend/devops/tests/entities/sample_repository.py`
- `backend/devops/tests/models/base/test_no_payload.py`
- `backend/devops/tests/models/exceptions/test_operation_errors.py`
- `backend/devops/tests/service/exceptions/test_read_errors.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/entities backend/devops/tests/models/base backend/devops/tests/models/exceptions backend/devops/tests/service/exceptions -n 2` runs these tests and they fail only because the pinned modules do not exist yet (red first).

**Brief:**

Write the tests, first and red, of the `devops` service's own copies of the two abstract generic bases, of `NoPayload`, of `SEOperationNotSupportedError` and of the read error family that several services share. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), 'One abstract generic base per layer' and 'The closed devops service') says what they are. D388 ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)) says why devops writes its own copies: it may not link or copy AGPL code. Their place in the layout is [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), roadmap row [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).

Work in `backend/devops/`. If T1.37 has not moved it yet, use `backend/services/devops/` and the same paths below it.

What to test:
- **The bases.** `sample_service.py` and `sample_repository.py` are concrete test subclasses, one class per file, that implement the five methods and raise `self._unsupported(...)` for one of them. Test that:
  - each base cannot be instantiated while a method is abstract;
  - a subclass works through the five async methods;
  - `_unsupported` logs at ERROR, using `tests/support/logs/log_capture.py` as the other devops tests do, and returns an `SEOperationNotSupportedError` that the caller raises;
  - no module of `erp_devops.entities` imports `erp_entities`, `erp_models` or any other AGPL package.
- **`NoPayload`.** Use the model test set of AGENT.md (Tests): it has no field, `NoPayload()` is valid and frozen, an unknown key raises `pydantic.ValidationError`, and it round-trips.
- **The errors.** `SEOperationNotSupportedError` is importable from `erp_devops.models.exceptions`. The seven read errors are importable from `erp_devops.service.exceptions`, and every one of them subclasses `SEReadError`.

Follow AGENT.md, Tests: one `Test<Subject>` class per file, test names written as sentences, `pytest.mark.parametrize`, no mocks. Use AGENT.md's typing rules and never write a union with `|`. Do not touch another task's files. If a file you need is held by another task, report it in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Paths are under backend/devops/src/erp_devops (P below). Both bases are abstract (ABC), generic in PEP 695 syntax (no module-level TypeVar), and all five operations are abstract and async.

P/entities/__init__.py (empty package)
P/entities/base_service.py
class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)
    logger: Logger   (class-level annotation; each subclass sets self.logger in its own __init__)
    def _unsupported(self, operation: str) -> SEOperationNotSupportedError
        Logs at ERROR (lazy args: the class name and the operation) and returns the error, whose message names the operation and the class. Callers write: raise self._unsupported("update")
    @abstractmethod async def create(self, payload: CreateT) -> ResourceT
    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> ListPage   (ListPage = erp_devops.models.reads.list_page.ListPage)

P/entities/base_repository.py
class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)
    logger: Logger
    def _unsupported(self, operation: str) -> SEOperationNotSupportedError   (same behaviour as BaseService._unsupported)
    @abstractmethod async def create(self, payload: CreateT) -> RecordT
    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]

P/models/base/__init__.py, P/models/base/no_payload.py
class NoPayload(BaseModel)
    model_config = ConfigDict(extra="forbid", frozen=True); no field.
    NoPayload() is valid. NoPayload(x=1) raises pydantic.ValidationError.

P/models/exceptions/operation_errors.py, re-exported by P/models/exceptions/__init__.py (sorted __all__)
class SEOperationNotSupportedError(Exception)   (raised by an operation an entity does not support; answered 405)
Import: from erp_devops.models.exceptions import SEOperationNotSupportedError

P/service/exceptions/read_errors.py, re-exported by P/service/exceptions/__init__.py (sorted __all__)
class SEReadError(Exception)
class SEReadInvalidCursorError(SEReadError)
class SEReadInvalidLimitError(SEReadError)
class SEReadInvalidViewError(SEReadError)
class SEReadNotFoundError(SEReadError)
class SEReadSourceNotAnsweringError(SEReadError)
class SEReadSourceRefusedError(SEReadError)
Import: from erp_devops.service.exceptions import SEReadNotFoundError (and the others)

No module under P/entities, P/models/base or P/models/exceptions imports erp_entities, erp_models or any AGPL package (D388).

### <a id="k02"></a>K02: Tests of the new and changed devops models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/triage/test_triage.py`
- `backend/devops/tests/models/triage/test_triage_creation.py`
- `backend/devops/tests/models/reads/test_read_issue.py`
- `backend/devops/tests/models/github/issues/test_github_issue_query.py`
- `backend/devops/tests/models/github/issues/test_github_sub_issue_link.py`
- `backend/devops/tests/models/github/issues/test_github_issue.py`
- `backend/devops/tests/models/intake/test_intake_record_query.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/models -n 2` fails only on the fields, models and exceptions pinned below that do not exist yet. `test_github_issue.py` is gone.

**Brief:**

Write the tests, first and red, of the model changes that the per-entity layers need. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) applies: a repository has no public method beyond the five, so the GitHub label search, the sub-issue link and the recently-changed order become models that `list` and `update` take. T1.40 ([roadmap row](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40), [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md)) also says that 'the time left and the target become fields of the triage'. devops keeps its own models (D388, [docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

What to write:
- Extend the existing `test_triage.py` to cover `target` and `time_left`: their defaults, a valid `TriageTarget` or dict, the refusal of a wrong type with its own exception, and the round trip.
- Extend `test_read_issue.py` to cover `id` and `html_url`.
- Write new files with the full model test set of AGENT.md (Tests: defaults, full valid construction, None becomes the default, rejects bad values with the specific exception, rejects unknown keys, round trip) for `TriageCreation`, `GithubIssueQuery`, `GithubSubIssueLink` and `IntakeRecordQuery`.
- Delete `tests/models/github/issues/test_github_issue.py`: `ReadIssue` replaces `GithubIssue`, and task K19 removes the model itself.

Import exceptions from their package (`erp_devops.models.triage.exceptions`, ...), never from their file. Write one Test class per file and no mocks, and never a union with `|`. Report a blocking file of another task in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): All models: pydantic BaseModel, ConfigDict(extra="forbid", frozen=True). Every field has Field(description=...) and a validate_&lt;field> (mode="before") that raises its own exception. None becomes the default where there is one. A bool is refused where an int is expected. Paths are under backend/devops/src/erp_devops (P).

P/models/triage/triage_creation.py
class TriageCreation(BaseModel)
    TICKET_MIN: ClassVar[int] = 1
    PRIORITY_MIN: ClassVar[int] = 1
    ticket: int (required, >= TICKET_MIN)        -> SETriageCreationInvalidTicket
    severity: Severity = Severity.NORMAL         -> SETriageCreationInvalidSeverity   (Severity from erp_devops.models.triage.enums)
    priority: int (required, >= PRIORITY_MIN)    -> SETriageCreationInvalidPriority
Exceptions in P/models/triage/exceptions/triage_creation_exceptions.py: SEInvalidTriageCreationException(Exception) first, then the three field exceptions, which subclass it. All are re-exported by erp_devops.models.triage.exceptions.

P/models/triage/triage.py: class Triage keeps every field, validator and aware_date it has, and gains:
    target: Optional[TriageTarget] = None   (erp_devops.models.config.triage_targets.triage_target.TriageTarget; accepts a TriageTarget or a dict that validates as one)   -> SETriageInvalidTarget
    time_left: TriageTimeLeft = Field(default_factory=TriageTimeLeft)   (accepts a TriageTimeLeft or a dict; None becomes the default)   -> SETriageInvalidTimeLeft
SETriageInvalidTarget and SETriageInvalidTimeLeft subclass SEInvalidTriageException. They sit in the triage model's exceptions file and are re-exported by erp_devops.models.triage.exceptions.

P/models/reads/read_issue.py: class ReadIssue keeps number, labels and updated_at, and gains:
    id: int = 0 (>= 0)              -> SEReadIssueInvalidId
    html_url: str = "" (text, stripped)   -> SEReadIssueInvalidHtmlUrl
Both exceptions subclass SEInvalidReadIssueException and are re-exported by erp_devops.models.reads.exceptions.

P/models/github/issues/github_issue_query.py
class GithubIssueQuery(BaseModel)
    label: str (required, stripped, not empty)   -> SEGithubIssueQueryInvalidLabel
Exceptions in P/models/github/exceptions/github_issue_query_exceptions.py: SEInvalidGithubIssueQueryException, SEGithubIssueQueryInvalidLabel.

P/models/github/issues/github_sub_issue_link.py
class GithubSubIssueLink(BaseModel)
    SUB_ISSUE_ID_MIN: ClassVar[int] = 1
    sub_issue_id: int (required, >= SUB_ISSUE_ID_MIN)   -> SEGithubSubIssueLinkInvalidSubIssueId
Exceptions in P/models/github/exceptions/github_sub_issue_link_exceptions.py: SEInvalidGithubSubIssueLinkException, SEGithubSubIssueLinkInvalidSubIssueId.
Both github files are re-exported by erp_devops.models.github.exceptions.

P/models/intake/intake_record_query.py
class IntakeRecordQuery(BaseModel)
    recently_changed_first: bool = False   -> SEIntakeRecordQueryInvalidRecentlyChangedFirst
Exceptions in P/models/intake/exceptions/intake_record_query_exceptions.py: SEInvalidIntakeRecordQueryException, SEIntakeRecordQueryInvalidRecentlyChangedFirst. Re-exported by erp_devops.models.intake.exceptions.

GithubIssue (P/models/github/issues/github_issue.py) is removed at the end of the ticket (task K19), and ReadIssue replaces it.

### <a id="k03"></a>K03: Tests of RequestRepository and ConfigurationRepository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/request/request_repository/helpers.py`
- `backend/devops/tests/storage/request/request_repository/test_writes.py`
- `backend/devops/tests/storage/request/request_repository/test_reads.py`
- `backend/devops/tests/storage/request/request_repository/test_listing.py`
- `backend/devops/tests/storage/request/request_repository/test_unsupported_operations.py`
- `backend/devops/tests/storage/configuration/test_configuration_repository.py`
- `backend/devops/tests/storage/intake/test_intake_record_repository.py`
- `backend/devops/tests/storage/config/test_config_file_repository.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/storage/request backend/devops/tests/storage/configuration -n 2` fails only because the pinned modules do not exist yet. The two old test files are gone.

**Brief:**

Write the tests, first and red, of the two repositories of `devops` that keep data on the local disk. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) applies: one `<Entity>Repository` per entity with stored data, on `BaseRepository`, with only the five methods `create`, `read`, `update`, `delete` and `list`. An unsupported operation logs at ERROR and raises `SEOperationNotSupportedError`. `list` returns every matching record in order. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), acceptance criterion 2.

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

**`RequestRepository`** replaces `IntakeRecordRepository`. Port its tests, and the listing and modified-time tests of `tests/storage/reads/test_intake_record_listing.py` (read that file; task K04 deletes it), to the new class:
- `create` and `update` write a record atomically, and a write failure raises `SEIntakeRecordUnwritableError`;
- `read` of an unknown id returns None, and a corrupt file raises `SEIntakeRecordUnreadableError`;
- `list(IntakeRecordQuery())` returns the records by submission id;
- `list(IntakeRecordQuery(recently_changed_first=True))` returns the last written first;
- one parametrised test calls every unsupported operation (`delete`) and expects `SEOperationNotSupportedError`.

**`ConfigurationRepository`** replaces `ConfigFileRepository`. Port its tests to `read(None)`, and add one parametrised test of `create`, `update`, `delete` and `list`, which raise `SEOperationNotSupportedError`.

Then delete the two old test files. Use real temporary folders (`tmp_path`) and no mocks. Async tests need no marker. Never write a union with `|`. Report a blocking file of another task in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. IntakeRecordQuery: erp_devops.models.intake.intake_record_query.IntakeRecordQuery (recently_changed_first: bool = False). Paths are under backend/devops/src/erp_devops (P).

P/storage/request/__init__.py, P/storage/request/request_repository.py
class RequestRepository(BaseRepository[IntakeRecord, str, IntakeRecord, IntakeRecord, IntakeRecordQuery])
    def __init__(self, records_dir: Path, logger: Optional[Logger] = None) -> None
    async def create(self, payload: IntakeRecord) -> IntakeRecord      Writes the record of payload.submission.submission_id atomically and returns it. SEIntakeRecordUnwritableError when it cannot be written.
    async def read(self, key: str) -> Optional[IntakeRecord]            The record of a submission id, or None when none is stored. SEIntakeRecordUnreadableError when the file is unreadable or invalid.
    async def update(self, key: str, change: IntakeRecord) -> IntakeRecord   Replaces the stored record of key with change atomically and returns it. SEIntakeRecordUnwritableError.
    async def delete(self, key: str) -> None                            SEOperationNotSupportedError
    async def list(self, query: IntakeRecordQuery) -> List[IntakeRecord]   Every stored record by submission id, or the last written first when query.recently_changed_first. SEIntakeRecordUnreadableError.
    Files: the same layout in records_dir as IntakeRecordRepository. The blocking file reads and writes run through asyncio.to_thread in private sync helpers.
Exceptions in P/storage/request/exceptions/intake_record_errors.py, re-exported by erp_devops.storage.request.exceptions: SEIntakeRecordStorageError(Exception), SEIntakeRecordUnreadableError(SEIntakeRecordStorageError), SEIntakeRecordUnwritableError(SEIntakeRecordStorageError).

P/storage/configuration/__init__.py, P/storage/configuration/configuration_repository.py
class ConfigurationRepository(BaseRepository[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])
    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None
    async def read(self, key: None) -> Optional[Dict[str, JsonValue]]   The YAML mapping of path. SEConfigFileUnreadableError when the file is missing, unreadable or not a mapping, as ConfigFileRepository.read did.
    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError
Exceptions in P/storage/configuration/exceptions/config_storage_errors.py, re-exported by erp_devops.storage.configuration.exceptions: SEConfigStorageError(Exception), SEConfigFileUnreadableError(SEConfigStorageError).

### <a id="k04"></a>K04: Tests of UserTicketRepository and VulnerabilityRepository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/user_ticket/user_ticket_repository/conftest.py`
- `backend/devops/tests/storage/user_ticket/user_ticket_repository/helpers.py`
- `backend/devops/tests/storage/user_ticket/user_ticket_repository/test_issue_writes.py`
- `backend/devops/tests/storage/user_ticket/user_ticket_repository/test_issue_reads.py`
- `backend/devops/tests/storage/user_ticket/user_ticket_repository/test_installation_tokens.py`
- `backend/devops/tests/storage/user_ticket/user_ticket_repository/test_failures.py`
- `backend/devops/tests/storage/vulnerability/vulnerability_repository/conftest.py`
- `backend/devops/tests/storage/vulnerability/vulnerability_repository/helpers.py`
- `backend/devops/tests/storage/vulnerability/vulnerability_repository/test_advisories.py`
- `backend/devops/tests/storage/vulnerability/vulnerability_repository/test_failures.py`
- `backend/devops/tests/support/stand_in/stand_in_handler.py`
- `backend/devops/tests/support/stand_in/stand_in_state.py`
- `backend/devops/tests/support/stand_in/stand_in_answer.py`
- `backend/devops/tests/storage/github/github_app_client/conftest.py`
- `backend/devops/tests/storage/github/github_app_client/helpers.py`
- `backend/devops/tests/storage/github/github_app_client/test_advisories.py`
- `backend/devops/tests/storage/github/github_app_client/test_failures.py`
- `backend/devops/tests/storage/github/github_app_client/test_installation_tokens.py`
- `backend/devops/tests/storage/github/github_app_client/test_issues.py`
- `backend/devops/tests/storage/secrets/test_secret_file_reader.py`
- `backend/devops/tests/storage/reads/conftest.py`
- `backend/devops/tests/storage/reads/helpers.py`
- `backend/devops/tests/storage/reads/test_github_issue_reads.py`
- `backend/devops/tests/storage/reads/test_intake_record_listing.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/storage/user_ticket backend/devops/tests/storage/vulnerability -n 2` fails only because the pinned modules do not exist yet. The old folders `tests/storage/github/`, `tests/storage/secrets/` and `tests/storage/reads/` hold no test file.

**Brief:**

Write the tests, first and red, of the two GitHub repositories of `devops`. They replace `GithubAppClient` and `SecretFileReader`: the user tickets entity (issues: features and tickets) and the vulnerabilities entity (private advisories). D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) applies: the five methods only; every helper, including the reading of the App's private key, is a private method, and private methods may repeat across the repositories of one package; an unsupported operation raises `SEOperationNotSupportedError`. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

Port the tests of `tests/storage/github/github_app_client/`, `tests/storage/secrets/` and `tests/storage/reads/test_github_issue_reads.py` to the new classes. Keep the existing local GitHub stand-in server (`tests/support/stand_in/`).

`UserTicketRepository`:
- `create(GithubIssueDraft)` returns a `ReadIssue` with `id`, `number` and `html_url`;
- `read(n)` returns None on a 404;
- `update(n, GithubSubIssueLink(...))` posts the sub-issue link and returns the parent issue;
- `list(GithubIssueQuery(label=...))` follows the search pages;
- the token tests check the JWT and token exchange, and that a missing key file raises `SESecretUnreadableError`;
- the failure tests cover unreachable, timeout, 5xx and 429 (`SEGithubNotAnsweringError`), and other statuses and invalid answers (`SEGithubRefusedError`);
- no secret appears in the logs;
- one parametrised test of `delete`, which raises `SEOperationNotSupportedError`.

`VulnerabilityRepository`:
- `create(GithubAdvisoryDraft)` returns a `GithubAdvisory`;
- the failure tests;
- one parametrised test of `read`, `update`, `delete` and `list`, which raise `SEOperationNotSupportedError`.

You own `stand_in_handler.py`, `stand_in_state.py` and `stand_in_answer.py`. Change them only as far as the sub-issue answer needs a parent issue body, and keep every answer the other devops tests rely on unchanged.

Then delete the old test files listed in your files: `tests/storage/reads/test_intake_record_listing.py` moves to task K03, which reads it from its own worktree. Use no mocks, never a union with `|`, and one Test class per file. Report a blocking file of another task in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Models: ReadIssue (erp_devops.models.reads.read_issue; number, labels, updated_at, id, html_url), GithubIssueDraft (erp_devops.models.github.issues.github_issue_draft), GithubSubIssueLink (erp_devops.models.github.issues.github_sub_issue_link; sub_issue_id), GithubIssueQuery (erp_devops.models.github.issues.github_issue_query; label), GithubAdvisoryDraft and GithubAdvisory (erp_devops.models.github.advisories.*), GithubAppConfig (erp_devops.models.config.intake.github_app_config). Paths are under backend/devops/src/erp_devops (P).

P/storage/user_ticket/__init__.py, P/storage/user_ticket/user_ticket_repository.py
class UserTicketRepository(BaseRepository[ReadIssue, int, GithubIssueDraft, GithubSubIssueLink, GithubIssueQuery])
    API_VERSION, SEARCH_PAGE_SIZE, SEARCH_PAGE_MAX, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient
    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None
    async def create(self, payload: GithubIssueDraft) -> ReadIssue       POST /repos/{owner}/{repo}/issues {title, body, labels}. The answer is read as a ReadIssue with id and html_url.
    async def read(self, key: int) -> Optional[ReadIssue]                GET /repos/{owner}/{repo}/issues/{key}. None on a 404.
    async def update(self, key: int, change: GithubSubIssueLink) -> ReadIssue   POST /repos/{owner}/{repo}/issues/{key}/sub_issues {"sub_issue_id": change.sub_issue_id}. Returns the parent issue of GitHub's answer.
    async def delete(self, key: int) -> None                              SEOperationNotSupportedError
    async def list(self, query: GithubIssueQuery) -> List[ReadIssue]      GET /search/issues for repo:{owner}/{repo} is:issue label:"{query.label}", paged as GithubAppClient.list_issues did.

P/storage/vulnerability/__init__.py, P/storage/vulnerability/vulnerability_repository.py
class VulnerabilityRepository(BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, NoPayload, NoPayload])
    API_VERSION, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient
    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None
    async def create(self, payload: GithubAdvisoryDraft) -> GithubAdvisory   POST /repos/{owner}/{repo}/security-advisories/reports {summary, description} (BR-F25-12, private)
    async def read(self, key: str), update(self, key: str, change: NoPayload), delete(self, key: str), list(self, query: NoPayload)   -> SEOperationNotSupportedError

Both repositories: each call mints the App JWT from the private key read from secrets_dir / config.private_key_key, exchanges it for an installation token, then calls the API (one httpx.AsyncClient per call, nothing cached or retried). These steps are private methods of each class, with no shared helper class. Never logged: the JWT, the token, the key or a request's text.
Errors: SEGithubNotAnsweringError (unreachable, timeout, 5xx, 429), SEGithubRefusedError (a missing setting, another non-2xx status, an invalid answer), SESecretUnreadableError (the key file is missing or unreadable).
Exceptions: P/storage/exceptions/github_errors.py (SEGithubError(Exception), SEGithubNotAnsweringError(SEGithubError), SEGithubRefusedError(SEGithubError)) and P/storage/exceptions/secret_errors.py (SESecretError(Exception), SESecretUnreadableError(SESecretError)), re-exported by erp_devops.storage.exceptions (P/storage/exceptions/__init__.py).

### <a id="k05"></a>K05: Tests of RequestService

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/request/request_service/conftest.py`
- `backend/devops/tests/service/request/request_service/helpers.py`
- `backend/devops/tests/service/request/request_service/test_reads.py`
- `backend/devops/tests/service/request/request_service/test_unsupported_operations.py`
- `backend/devops/tests/service/request/request_service/creation/conftest.py`
- `backend/devops/tests/service/request/request_service/creation/test_bug_reports.py`
- `backend/devops/tests/service/request/request_service/creation/test_feature_requests.py`
- `backend/devops/tests/service/request/request_service/creation/test_private_routes.py`
- `backend/devops/tests/service/request/request_service/creation/test_failed_sends.py`
- `backend/devops/tests/service/request/request_service/creation/test_sanitising_and_masking.py`
- `backend/devops/tests/service/intake/intake_service/conftest.py`
- `backend/devops/tests/service/intake/intake_service/helpers.py`
- `backend/devops/tests/service/intake/intake_service/test_bug_reports.py`
- `backend/devops/tests/service/intake/intake_service/test_failed_sends.py`
- `backend/devops/tests/service/intake/intake_service/test_feature_requests.py`
- `backend/devops/tests/service/intake/intake_service/test_private_routes.py`
- `backend/devops/tests/service/routing/test_route_selector.py`
- `backend/devops/tests/service/sanitising/test_summary_sanitiser.py`
- `backend/devops/tests/service/screenshots/test_screenshot_masker.py`
- `backend/devops/tests/service/retries/test_call_retrier.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/service/request -n 2` fails only because the pinned modules do not exist yet. The old folders `tests/service/intake`, `routing`, `sanitising`, `screenshots` and `retries` hold no test file.

**Brief:**

Write the tests, first and red, of `RequestService`, the one service of the requests entity. It merges `IntakeService` (filing a request), `RequestReader`'s list and get, and the helper classes `RouteSelector`, `SummarySanitiser`, `ScreenshotMasker`, `CallRetrier` and `ListPager`, which become its private methods. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), 'One service and one repository per entity') applies. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), roadmap [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

**Keep every behaviour** the old tests prove (BR-F25-02, BR-F25-12):
- the record is saved before any GitHub call, and a resend resumes and never files twice;
- bug and feature routes, private security routes (an advisory, no issue);
- the text sanitised and the screenshot masked and never sent;
- retries, then `SEIntakeSendFailedError` and `SEIntakeRefusedError`, and `SEScreenshotUnreadableError`;
- no personal data in the logs.

Now test them through the public surface only:
- `create(submission)`, which returns a `RequestItem` (reference, status RECEIVED, private for a security report);
- `get(reference)` and `list(RequestFilter(...))`, ported from `tests/service/reads/test_request_reader.py` (read it; task K06 deletes it);
- one parametrised test of `update` and `delete`, which raise `SEOperationNotSupportedError`.

Test the private behaviour of the old helper classes through `create`, and keep the cases of their old tests where they still apply. Use the GitHub stand-in of `tests/support/stand_in/` and real temporary folders, and no mocks. Task K04 owns the stand-in files: report any change you need in `blocked_by`.

Then delete the old test files listed in your files. Each folder holds at most five Python files besides `conftest.py`. Never write a union with `|`. Report a blocking file in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Paths are under backend/devops/src/erp_devops (P).

P/service/request/__init__.py, P/service/request/request_service.py
class RequestService(BaseService[RequestItem, str, IntakeSubmission, NoPayload, RequestFilter])
    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state", "company", "kind")
    REFERENCE_PATTERN: ClassVar[re.Pattern[str]] (as RequestReader)
    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, logger: Optional[Logger] = None) -> None
        Loads SanitiserCatalog.load(intake.sanitiser_catalog_path) and SecurityTermCatalog.load(intake.security_terms_path). The default repositories are RequestRepository(intake.records_dir), UserTicketRepository(github, intake.secrets_dir) and VulnerabilityRepository(github, intake.secrets_dir).
    async def create(self, payload: IntakeSubmission) -> RequestItem
        Files or resumes the submission exactly as IntakeService.submit did: the route, the sanitising, the screenshot masking, retries with intake.retry_base_wait_ms, the record saved (requests.create, then requests.update) before each GitHub call and after each step, and the USER feature (user_tickets.create), the USER ticket (user_tickets.create) and its link (user_tickets.update(feature number, GithubSubIssueLink(sub_issue_id=ticket id))), or the private advisory (vulnerabilities.create). Returns the request as get shows it (status RequestState.RECEIVED).
        Raises SEIntakeSendFailedError (GitHub not answering after the retries), SEIntakeRefusedError (GitHub refuses) and SEScreenshotUnreadableError (the screenshot cannot be decoded).
    async def get(self, key: str) -> Optional[RequestItem]   None for an unknown or malformed reference. A security report is private, with no text and no issue (BR-F25-12).
    async def update(self, key: str, change: NoPayload) -> RequestItem   SEOperationNotSupportedError
    async def delete(self, key: str) -> None                             SEOperationNotSupportedError
    async def list(self, query: RequestFilter) -> ListPage   As RequestReader.list_requests(query.cursor, query.limit, query.view, query.filters), reading requests.list(IntakeRecordQuery(recently_changed_first=&lt;view is RECENTLY_CHANGED>)). Raises SEReadInvalidCursorError, SEReadInvalidLimitError and SEReadInvalidViewError (erp_devops.service.exceptions).
    The route selector, sanitiser, screenshot masker, call retrier and list pager are private methods of this class.
Exceptions: P/service/request/exceptions/intake_errors.py (SEIntakeError(Exception), SEIntakeRefusedError(SEIntakeError), SEIntakeSendFailedError(SEIntakeError)) and P/service/request/exceptions/screenshot_errors.py (SEScreenshotError(Exception), SEScreenshotUnreadableError(SEScreenshotError)), re-exported by erp_devops.service.request.exceptions.
Uses: RequestRepository (erp_devops.storage.request.request_repository), UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository), VulnerabilityRepository (erp_devops.storage.vulnerability.vulnerability_repository), IntakeRecordQuery, GithubIssueDraft, GithubSubIssueLink, GithubAdvisoryDraft, RequestFilter (erp_devops.models.reads.filters.request_filter), RequestItem (erp_devops.models.reads.items.request_item), ListPage (erp_devops.models.reads.list_page).

### <a id="k06"></a>K06: Tests of UserTicketService, UserFeatureService and TicketDraftService

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/user_ticket/user_ticket_service/conftest.py`
- `backend/devops/tests/service/user_ticket/user_ticket_service/helpers.py`
- `backend/devops/tests/service/user_ticket/user_ticket_service/test_lists.py`
- `backend/devops/tests/service/user_ticket/user_ticket_service/test_reads.py`
- `backend/devops/tests/service/user_ticket/user_ticket_service/test_unsupported_operations.py`
- `backend/devops/tests/service/user_feature/conftest.py`
- `backend/devops/tests/service/user_feature/test_user_feature_service.py`
- `backend/devops/tests/service/ticket_draft/conftest.py`
- `backend/devops/tests/service/ticket_draft/test_ticket_draft_service.py`
- `backend/devops/tests/service/reads/conftest.py`
- `backend/devops/tests/service/reads/helpers.py`
- `backend/devops/tests/service/reads/test_issue_reader.py`
- `backend/devops/tests/service/reads/test_request_reader.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/service/user_ticket backend/devops/tests/service/user_feature backend/devops/tests/service/ticket_draft -n 2` fails only because the pinned modules do not exist yet. `tests/service/reads/` holds no file.

**Brief:**

Write the tests, first and red, of the three read services that replace `IssueReader`, `TicketLabelReader`, `ListPager` and `RequestReader.next_draft`:
- `UserTicketService` (USER tickets: list and get);
- `UserFeatureService` (USER features: list);
- `TicketDraftService` (the draft of the next waiting request: `get(None)`).

D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) applies: one service per entity on `BaseService`; reads go through the five methods; `get` returns None for the router's 404; a single resource answers `get(None)`; helpers become private methods; an unsupported operation raises `SEOperationNotSupportedError`. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

Port `tests/service/reads/test_issue_reader.py` (features and tickets lists, views, facets, filters, cursors, the ticket detail with its features and triage, GitHub failures mapped to `SEReadSourceNotAnsweringError` and `SEReadSourceRefusedError`, security reports never read under BR-F25-12) to `UserTicketService` and `UserFeatureService`. Port the `next_draft` cases of `test_request_reader.py` to `TicketDraftService.get(None)`. Each class has one parametrised test of its unsupported operations.

Use the GitHub stand-in of `tests/support/stand_in/`, which task K04 owns (report a change you need in `blocked_by`), and real temporary record folders. No mocks. Then delete the old files of `tests/service/reads/`; task K05 ports the list and get tests of `test_request_reader.py`. Never write a union with `|`. Report a blocking file in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Repositories: UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository; read(int) -> Optional[ReadIssue], list(GithubIssueQuery) -> List[ReadIssue]), RequestRepository (erp_devops.storage.request.request_repository; read(str), list(IntakeRecordQuery) -> List[IntakeRecord]). Paths are under backend/devops/src/erp_devops (P).

P/service/user_ticket/__init__.py, P/service/user_ticket/user_ticket_service.py
class UserTicketService(BaseService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter])
    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)
    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None
        The defaults are UserTicketRepository(github, intake.secrets_dir) and RequestRepository(intake.records_dir).
    async def get(self, key: int) -> Optional[UserTicketDetail]   As IssueReader.get_ticket. None when there is no such filed USER ticket.
    async def list(self, query: IssueFilter) -> ListPage           As IssueReader.list_tickets(query.cursor, query.limit, query.view, query.filters).
    async def create(self, payload: NoPayload), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError
    The ticket labels (component, state, triage summary) and the list pager are private methods.

P/service/user_feature/__init__.py, P/service/user_feature/user_feature_service.py
class UserFeatureService(BaseService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])
    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)
    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None
    async def list(self, query: IssueFilter) -> ListPage   As IssueReader.list_features(query.cursor, query.limit, query.view, query.filters).
    async def create(self, payload: NoPayload), get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError

P/service/ticket_draft/__init__.py, P/service/ticket_draft/ticket_draft_service.py
class TicketDraftService(BaseService[TicketDraft, None, NoPayload, NoPayload, NoPayload])
    def __init__(self, intake: IntakeConfig, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None   (the default is RequestRepository(intake.records_dir))
    async def get(self, key: None) -> Optional[TicketDraft]   As RequestReader.next_draft: the draft of the next waiting public request, or None when none waits. Never a security report (BR-F25-12).
    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError

Errors (erp_devops.service.exceptions): SEReadSourceNotAnsweringError (GitHub not answering), SEReadSourceRefusedError (GitHub refuses or answers invalid data), SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError.
Models: IssueFilter (erp_devops.models.reads.filters.issue_filter), UserTicketDetail and TicketDraft (erp_devops.models.reads.tickets.*), UserFeatureItem (erp_devops.models.reads.items.user_feature_item), ListPage (erp_devops.models.reads.list_page).

### <a id="k07"></a>K07: Tests of TriageService, HealthService, ConfigurationService and LogService

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/triage/triage_service/conftest.py`
- `backend/devops/tests/service/triage/triage_service/fixed_clock.py`
- `backend/devops/tests/service/triage/triage_service/test_operations.py`
- `backend/devops/tests/service/triage/triage_service/test_lifecycle.py`
- `backend/devops/tests/service/triage/triage_service/test_lateness.py`
- `backend/devops/tests/service/triage/triage_service/test_ranking.py`
- `backend/devops/tests/service/triage/triage_service/test_targets.py`
- `backend/devops/tests/service/triage/triage_service/test_time_left.py`
- `backend/devops/tests/service/priority/test_triage_prioritiser.py`
- `backend/devops/tests/service/clock/test_clock.py`
- `backend/devops/tests/service/clock/test_system_clock.py`
- `backend/devops/tests/service/clock/fixed_clock.py`
- `backend/devops/tests/service/health/test_health_service.py`
- `backend/devops/tests/service/configuration/test_configuration_service.py`
- `backend/devops/tests/service/config/test_config_service.py`
- `backend/devops/tests/service/log/test_log_service.py`
- `backend/devops/tests/service/logs/test_logging_service.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/service/triage backend/devops/tests/service/health backend/devops/tests/service/configuration backend/devops/tests/service/log -n 2` fails only on the pinned classes, fields and methods not built yet. The old priority, clock, config and logs test folders are gone.

**Brief:**

Write the tests, first and red, of four services.

**Triage.** T1.11's triage takes the per-entity shape. The roadmap row [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40) says: '`triage` becomes `create`, the time left and the target become fields of the triage, and `check`, `acknowledge`, `resolve` and `flag_late` stay named commands'. `TriagePrioritiser.rank` and the `Clock`/`SystemClock` classes become part of `TriageService` (see the interface).

**Health, configuration and logs.** `HealthService.get(None)`, `ConfigurationService.get(None)` (it replaces `ConfigService.load`, on `ConfigurationRepository`), and `LogService` with its named command `configure()` (it replaces `LoggingService`).

D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) applies. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

Triage tests, in `tests/service/triage/triage_service/`, with the fixed clock passed as `clock=FixedClock(...).now`:
- `test_operations.py`: `create` sets the configured target of each severity, `acknowledge_by` and `resolve_by` in hours from now, and `time_left`; plus one parametrised test of `get`, `update`, `delete` and `list`, which raise `SEOperationNotSupportedError`. It replaces `test_targets.py`.
- `test_lifecycle.py`: `acknowledge` and `resolve`, with `SETriageTransitionError`.
- `test_lateness.py`: `check` and `flag_late`, with `time_left` recomputed. It absorbs `test_time_left.py`.
- `test_ranking.py`: `rank`, from `test_triage_prioritiser.py`.

Health, configuration and log tests: port the existing ones. Each class has one parametrised test of its unsupported operations (all five for `LogService`).

Delete the old files listed in your files that the new ones replace: `test_targets.py`, `test_time_left.py`, `tests/service/priority/`, `tests/service/clock/`, `tests/service/config/` and `tests/service/logs/`. Keep the behaviour of BR-F25-14 as T1.11's tests prove it. Use no mocks and never a union with `|`. Report a blocking file in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Named commands are sync and are declared before the async five. Paths are under backend/devops/src/erp_devops (P).

P/service/triage/triage_service.py
class TriageService(BaseService[Triage, int, TriageCreation, NoPayload, NoPayload])
    def __init__(self, targets: TriageTargetsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
        clock returns the current timezone-aware time. Without one, a private _now() answers datetime.now(timezone.utc).
    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]   As TriagePrioritiser.rank: lexicographic on companies, users and votes, with the lowest ticket number breaking a tie, giving priorities 1..n.
    def check(self, triage: Triage) -> Triage   The triage with time_left counted at now, and state LATE when a target that still applies has passed. A resolved or already late triage keeps its stage and state.
    def flag_late(self, triages: List[Triage]) -> List[Triage]   The late ones, checked, in the order given (one WARNING per late ticket).
    def acknowledge(self, triage: Triage) -> Triage   SETriageTransitionError unless it is triaged and on time.
    def resolve(self, triage: Triage) -> Triage       SETriageTransitionError unless it is acknowledged or late, and not resolved.
    async def create(self, payload: TriageCreation) -> Triage   (was ``triage``) target = the configured TriageTarget of payload.severity; acknowledge_by and resolve_by counted in whole hours from now; resolve_at_next_release from the target; time_left counted at now.
    async def get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int), list(self, query: NoPayload)   -> SEOperationNotSupportedError
    time_left by stage: TRIAGED gives both targets' seconds left, ACKNOWLEDGED the resolve target's only, RESOLVED an empty TriageTimeLeft() (as TriageService.time_left did).
    Models: Triage (fields target: Optional[TriageTarget], time_left: TriageTimeLeft), TriageCreation (ticket, severity, priority), TriageTimeLeft, TriageTargetsConfig, Reach.
Exceptions: erp_devops.service.triage.exceptions: SETriageError, SETriageTransitionError (unchanged).

P/service/health/health_service.py
class HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload])
    def __init__(self, logger: Optional[Logger] = None) -> None
    async def get(self, key: None) -> Optional[ServiceHealth]   ServiceHealth() with status OK, as check() did.
    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError

P/service/configuration/__init__.py, P/service/configuration/configuration_service.py
class ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload])
    def __init__(self, path: Path, repository: Optional[ConfigurationRepository] = None, logger: Optional[Logger] = None) -> None   (the default is ConfigurationRepository(path), from erp_devops.storage.configuration.configuration_repository)
    async def get(self, key: None) -> Optional[DevopsConfig]   The validated configuration, as ConfigService.load did. SEDevopsConfigInvalidError when the file is unreadable or invalid.
    async def create, update, delete, list   -> SEOperationNotSupportedError
Exceptions: P/service/configuration/exceptions/devops_config_errors.py (SEDevopsConfigError(Exception), SEDevopsConfigInvalidError(SEDevopsConfigError)), re-exported by erp_devops.service.configuration.exceptions.

P/service/log/__init__.py, P/service/log/log_service.py
class LogService(BaseService[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])
    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None
    def configure(self) -> None   A named command, as LoggingService.configure: reads the logging YAML at path and applies it. SELoggingConfigInvalidError.
    async def create, get, update, delete, list   -> SEOperationNotSupportedError
Exceptions: P/service/log/exceptions/logging_errors.py (SELoggingError(Exception), SELoggingConfigInvalidError(SELoggingError)), re-exported by erp_devops.service.log.exceptions.

### <a id="k08"></a>K08: Tests of the devops API layer, its 405 handler and the unchanged OpenAPI document

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/test_app_factory.py`
- `backend/devops/tests/api/test_dependencies.py`
- `backend/devops/tests/api/test_openapi.py`
- `backend/devops/tests/api/openapi_before.json`
- `backend/devops/tests/api/exception_handlers/test_operation_problem_handler.py`
- `backend/devops/tests/api/v1/test_health.py`
- `backend/devops/tests/api/v1/intake/conftest.py`
- `backend/devops/tests/api/v1/intake/helpers.py`
- `backend/devops/tests/api/v1/intake/test_user_features.py`
- `backend/devops/tests/api/v1/intake/requests/conftest.py`
- `backend/devops/tests/api/v1/intake/requests/helpers.py`
- `backend/devops/tests/api/v1/intake/requests/test_requests_reads.py`
- `backend/devops/tests/api/v1/intake/requests/test_requests_submit.py`
- `backend/devops/tests/api/v1/intake/requests/test_requests_submit_failures.py`
- `backend/devops/tests/api/v1/intake/user_tickets/test_user_tickets_lists.py`
- `backend/devops/tests/api/v1/intake/user_tickets/test_user_tickets_reads.py`

**Done when:** `uv run ruff check` and `uv run ruff format --check` pass on the listed Python files. `openapi_before.json` holds the OpenAPI document of the application before the change. `uv run --package devops pytest backend/devops/tests/api -n 2` fails only on the pinned providers, the `app.state` names, the handler and the async endpoints not built yet.

**Brief:**

Write the tests, first and red, of the `devops` API layer after the change. T1.40 ([roadmap row](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40), [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), criteria 3 and 4) says: 'the routers call the five methods, the file endpoints become async, and the router maps a request to the receipt POST /v1/intake/requests answers'. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) says that `SEOperationNotSupportedError` is answered 405 by a global problem+json handler, and that `openapi.json` and the front ends do not change. D388 ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)) says that the handler is devops's own copy.

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

1. **First, before anything else**, write `tests/api/openapi_before.json` from the application as it is when your task starts: `json.dumps(AppFactory(<config of conf/app.yaml>).build().openapi(), indent=2, sort_keys=True)`, in a one-off run that you do not commit as a script. Then write `test_openapi.py`, which builds the new application and asserts that `app.openapi()` equals that snapshot. This snapshot is criterion 4's proof, since devops commits no `openapi.json` and has no Bruno collection.
2. Write `test_operation_problem_handler.py`: a small FastAPI app with one route that raises `SEOperationNotSupportedError` and the handler registered with `conf/catalogs/error_codes.yaml`. It answers 405 with `application/problem+json`, code `DEVOPS-REQUEST-01` and status 405, and no exception message reaches the body or the logs.
3. Update `test_app_factory.py` and `test_dependencies.py` to the new `app.state` names and providers, and check that an invalid configuration still raises before the application exists.
4. Update the HTTP tests of `tests/api/v1/` only where they name an old class, provider or `app.state` attribute. Every status, body and problem they check stays the same. Add a check that every endpoint function is a coroutine function.

Use no mocks (the GitHub stand-in of `tests/support/stand_in/`, which task K04 owns) and never a union with `|`. Report a blocking file in `blocked_by` (TKT-19).

Interface (the tests and the code meet on it): Paths are under backend/devops/src/erp_devops (P).

P/api/dependencies.py (module-level provider functions, as FastAPI's Depends needs and as today)
def get_logger(request: Request) -> Logger
def get_health_service(request: Request) -> HealthService              (request.app.state.health_service)
def get_request_service(request: Request) -> RequestService            (request.app.state.request_service)
def get_user_ticket_service(request: Request) -> UserTicketService     (request.app.state.user_ticket_service)
def get_user_feature_service(request: Request) -> UserFeatureService   (request.app.state.user_feature_service)
def get_ticket_draft_service(request: Request) -> TicketDraftService   (request.app.state.ticket_draft_service)
The classes are imported from erp_devops.service.health.health_service, erp_devops.service.request.request_service, erp_devops.service.user_ticket.user_ticket_service, erp_devops.service.user_feature.user_feature_service and erp_devops.service.ticket_draft.ticket_draft_service.

P/api/exception_handlers/operation_problem_handler.py
class OperationProblemHandler(ReadProblemHandler)
    ANSWERS: ClassVar[Dict[type, Tuple[str, int]]] = {**ReadProblemHandler.ANSWERS, SEOperationNotSupportedError: (ProblemHandler.REQUEST_CODE, 405)}
    It inherits its constructor and register: OperationProblemHandler(catalog_path: Path, logger: Optional[Logger] = None).register(app: FastAPI) -> None
    An SEOperationNotSupportedError (erp_devops.models.exceptions) raised by an endpoint answers 405, media type application/problem+json, with a body whose code is DEVOPS-REQUEST-01 and whose status is 405.

P/api/app_factory.py
class AppFactory
    create() -> FastAPI, a classmethod with no argument: LogService(Path(cls.LOGGER_PATH)).configure(); then the DevopsConfig of ConfigurationService(Path(cls.CONFIG_PATH), logger=logger).get(None), awaited on its own event loop in a worker thread by a private classmethod (uvicorn calls the factory inside its running loop); then AppFactory(config, logger).build(). An invalid configuration still raises SEDevopsConfigInvalidError before the application exists.
    build() -> FastAPI puts on app.state: logger, health_service (HealthService(logger)), request_service (RequestService(intake, github, logger=logger)), user_ticket_service (UserTicketService(intake, github, logger=logger)), user_feature_service (UserFeatureService(intake, github, logger=logger)) and ticket_draft_service (TicketDraftService(intake, logger=logger)). It registers OperationProblemHandler(&lt;catalogue folder>/error_codes.yaml) in place of ReadProblemHandler, and includes the same four routers.

Routers: every endpoint is an ``async def``. Paths, function names, status codes, response models, tags and the docstring text before ``\f`` are unchanged, so app.openapi() is unchanged.
    POST /v1/intake/requests              submit(submission: IntakeSubmission, service: RequestService, logger) -> IntakeReceipt: item = await service.create(submission); return IntakeReceipt(reference=item.reference, status=item.status)
    GET  /v1/intake/requests              list_requests(request: RequestFilter, service: RequestService, logger) -> ListPage: await service.list(request)
    GET  /v1/intake/requests/{reference}  get_request(reference: str, service: RequestService, logger) -> RequestItem: await service.get(reference); None raises SEReadNotFoundError (404)
    GET  /v1/intake/user-features         list_user_features(request: IssueFilter, service: UserFeatureService, logger) -> ListPage: await service.list(request)
    GET  /v1/intake/user-tickets          list_user_tickets(request: IssueFilter, service: UserTicketService, logger) -> ListPage: await service.list(request)
    GET  /v1/intake/user-tickets/draft    get_draft(service: TicketDraftService, logger) -> TicketDraft: await service.get(None); None raises SEReadNotFoundError (404)
    GET  /v1/intake/user-tickets/{issue}  get_user_ticket(issue: int >= 1, service: UserTicketService, logger) -> UserTicketDetail: await service.get(issue); None raises SEReadNotFoundError (404)
    GET  /v1/health                       health(service: HealthService) -> ServiceHealth: await service.get(None)
SEReadNotFoundError comes from erp_devops.service.exceptions. ProblemHandler.ANSWERS keys come from erp_devops.service.request.exceptions (SEIntakeSendFailedError 503, SEIntakeRefusedError 502, SEScreenshotUnreadableError 422) and ReadProblemHandler.ANSWERS keys from erp_devops.service.exceptions, with the same codes and statuses as today.

### <a id="k09"></a>K09: devops's own bases, NoPayload, SEOperationNotSupportedError and the shared read errors

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K11](#k11), [K12](#k12), [K13](#k13), [K15](#k15), [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/entities/__init__.py`
- `backend/devops/src/erp_devops/entities/base_service.py`
- `backend/devops/src/erp_devops/entities/base_repository.py`
- `backend/devops/src/erp_devops/models/base/__init__.py`
- `backend/devops/src/erp_devops/models/base/no_payload.py`
- `backend/devops/src/erp_devops/models/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/exceptions/operation_errors.py`
- `backend/devops/src/erp_devops/service/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/exceptions/read_errors.py`
- `backend/devops/src/erp_devops/entities/entity_operations.py`
- `backend/devops/tests/entities/test_entity_operations.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/entities backend/devops/tests/models/base backend/devops/tests/models/exceptions backend/devops/tests/service/exceptions -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/devops/tests/boundary -n 2` passes.

**Brief:**

Write the `devops` service's own copies of the two abstract generic bases, of `NoPayload` and of `SEOperationNotSupportedError`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), 'One abstract generic base per layer' and 'The closed devops service'). Write them separately, bound on `pydantic.BaseModel` and the standard library, never copied from or importing `erp_entities` or `erp_models`, because the closed service may not link or copy AGPL code (D388, [docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Also write the read error family that several entities share, in `service/exceptions/read_errors.py`. These are new classes that mirror `service/reads/exceptions/`, which stays until task K19 removes it, so the old code keeps importing. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

Follow AGENT.md and CLAUDE.md:
- one class per file, except the grouped exceptions file of T1.38's shape;
- the banners, with sync methods before async ones;
- Google docstrings with `Attributes:` and `Notes:`;
- the `exception-and-log-messages` skill for each raise and log;
- no `|` union;
- PEP 695 generics with no module-level `TypeVar`.

In `Notes:`, state that these are devops's own copies and why (D388). If the T1.39 layer rules of `tests/conventions/` look for the closed service's copies somewhere else, report it in `blocked_by` instead of editing `tests/conventions/` (TKT-19).

Interface (the tests and the code meet on it): Paths are under backend/devops/src/erp_devops (P below). Both bases are abstract (ABC), generic in PEP 695 syntax (no module-level TypeVar), and all five operations are abstract and async.

P/entities/__init__.py (empty package)
P/entities/base_service.py
class BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)
    logger: Logger   (class-level annotation; each subclass sets self.logger in its own __init__)
    def _unsupported(self, operation: str) -> SEOperationNotSupportedError
        Logs at ERROR (lazy args: the class name and the operation) and returns the error, whose message names the operation and the class. Callers write: raise self._unsupported("update")
    @abstractmethod async def create(self, payload: CreateT) -> ResourceT
    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> ListPage   (ListPage = erp_devops.models.reads.list_page.ListPage)

P/entities/base_repository.py
class BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)
    logger: Logger
    def _unsupported(self, operation: str) -> SEOperationNotSupportedError   (same behaviour as BaseService._unsupported)
    @abstractmethod async def create(self, payload: CreateT) -> RecordT
    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]
    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT
    @abstractmethod async def delete(self, key: KeyT) -> None
    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]

P/models/base/__init__.py, P/models/base/no_payload.py
class NoPayload(BaseModel)
    model_config = ConfigDict(extra="forbid", frozen=True); no field.
    NoPayload() is valid. NoPayload(x=1) raises pydantic.ValidationError.

P/models/exceptions/operation_errors.py, re-exported by P/models/exceptions/__init__.py (sorted __all__)
class SEOperationNotSupportedError(Exception)   (raised by an operation an entity does not support; answered 405)
Import: from erp_devops.models.exceptions import SEOperationNotSupportedError

P/service/exceptions/read_errors.py, re-exported by P/service/exceptions/__init__.py (sorted __all__)
class SEReadError(Exception)
class SEReadInvalidCursorError(SEReadError)
class SEReadInvalidLimitError(SEReadError)
class SEReadInvalidViewError(SEReadError)
class SEReadNotFoundError(SEReadError)
class SEReadSourceNotAnsweringError(SEReadError)
class SEReadSourceRefusedError(SEReadError)
Import: from erp_devops.service.exceptions import SEReadNotFoundError (and the others)

No module under P/entities, P/models/base or P/models/exceptions imports erp_entities, erp_models or any AGPL package (D388).

### <a id="k10"></a>K10: The devops models the new layers carry

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K11](#k11), [K12](#k12), [K13](#k13), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/triage/triage.py`
- `backend/devops/src/erp_devops/models/triage/triage_creation.py`
- `backend/devops/src/erp_devops/models/triage/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/triage/exceptions/triage_exceptions.py`
- `backend/devops/src/erp_devops/models/triage/exceptions/triage_creation_exceptions.py`
- `backend/devops/src/erp_devops/models/reads/read_issue.py`
- `backend/devops/src/erp_devops/models/reads/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/reads/exceptions/read_issue_exceptions.py`
- `backend/devops/src/erp_devops/models/github/issues/github_issue_query.py`
- `backend/devops/src/erp_devops/models/github/issues/github_sub_issue_link.py`
- `backend/devops/src/erp_devops/models/github/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/github/exceptions/github_issue_query_exceptions.py`
- `backend/devops/src/erp_devops/models/github/exceptions/github_sub_issue_link_exceptions.py`
- `backend/devops/src/erp_devops/models/intake/intake_record_query.py`
- `backend/devops/src/erp_devops/models/intake/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/intake/exceptions/intake_record_query_exceptions.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them.

**Brief:**

Build the model changes that the per-entity services and repositories need, in devops's own `models/` package (D388, [docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md); D576, [docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), 'The closed devops service'):
- `Triage` gains `target` and `time_left`, since the roadmap row [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40) says 'the time left and the target become fields of the triage';
- `TriageCreation` is what `TriageService.create` takes;
- `ReadIssue` gains `id` and `html_url`, so that it can be the record of `UserTicketRepository`;
- `GithubIssueQuery`, `GithubSubIssueLink` and `IntakeRecordQuery` are new, because a repository has no public method but the five.

Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it. Put the new exceptions in the grouped files T1.38's shape uses (`exceptions/<model>_exceptions.py`, its base first) and re-export them in each `exceptions/__init__.py` with a sorted `__all__`. If T1.38 named the triage or read-issue exceptions file differently, extend the file T1.38 wrote and report its name.

Follow AGENT.md, Pydantic models: a `Field(description=...)` on every field, a `validate_<field>` with `mode="before"` raising its own exception, field error messages that read `Invalid <field>: {value!r}.` then `Must be ...`, no `|`, and no logging in models.

Do not remove `GithubIssue` yet: the old `GithubAppClient` and `IntakeService` still use it until task K19.

Interface (the tests and the code meet on it): All models: pydantic BaseModel, ConfigDict(extra="forbid", frozen=True). Every field has Field(description=...) and a validate_&lt;field> (mode="before") that raises its own exception. None becomes the default where there is one. A bool is refused where an int is expected. Paths are under backend/devops/src/erp_devops (P).

P/models/triage/triage_creation.py
class TriageCreation(BaseModel)
    TICKET_MIN: ClassVar[int] = 1
    PRIORITY_MIN: ClassVar[int] = 1
    ticket: int (required, >= TICKET_MIN)        -> SETriageCreationInvalidTicket
    severity: Severity = Severity.NORMAL         -> SETriageCreationInvalidSeverity   (Severity from erp_devops.models.triage.enums)
    priority: int (required, >= PRIORITY_MIN)    -> SETriageCreationInvalidPriority
Exceptions in P/models/triage/exceptions/triage_creation_exceptions.py: SEInvalidTriageCreationException(Exception) first, then the three field exceptions, which subclass it. All are re-exported by erp_devops.models.triage.exceptions.

P/models/triage/triage.py: class Triage keeps every field, validator and aware_date it has, and gains:
    target: Optional[TriageTarget] = None   (erp_devops.models.config.triage_targets.triage_target.TriageTarget; accepts a TriageTarget or a dict that validates as one)   -> SETriageInvalidTarget
    time_left: TriageTimeLeft = Field(default_factory=TriageTimeLeft)   (accepts a TriageTimeLeft or a dict; None becomes the default)   -> SETriageInvalidTimeLeft
SETriageInvalidTarget and SETriageInvalidTimeLeft subclass SEInvalidTriageException. They sit in the triage model's exceptions file and are re-exported by erp_devops.models.triage.exceptions.

P/models/reads/read_issue.py: class ReadIssue keeps number, labels and updated_at, and gains:
    id: int = 0 (>= 0)              -> SEReadIssueInvalidId
    html_url: str = "" (text, stripped)   -> SEReadIssueInvalidHtmlUrl
Both exceptions subclass SEInvalidReadIssueException and are re-exported by erp_devops.models.reads.exceptions.

P/models/github/issues/github_issue_query.py
class GithubIssueQuery(BaseModel)
    label: str (required, stripped, not empty)   -> SEGithubIssueQueryInvalidLabel
Exceptions in P/models/github/exceptions/github_issue_query_exceptions.py: SEInvalidGithubIssueQueryException, SEGithubIssueQueryInvalidLabel.

P/models/github/issues/github_sub_issue_link.py
class GithubSubIssueLink(BaseModel)
    SUB_ISSUE_ID_MIN: ClassVar[int] = 1
    sub_issue_id: int (required, >= SUB_ISSUE_ID_MIN)   -> SEGithubSubIssueLinkInvalidSubIssueId
Exceptions in P/models/github/exceptions/github_sub_issue_link_exceptions.py: SEInvalidGithubSubIssueLinkException, SEGithubSubIssueLinkInvalidSubIssueId.
Both github files are re-exported by erp_devops.models.github.exceptions.

P/models/intake/intake_record_query.py
class IntakeRecordQuery(BaseModel)
    recently_changed_first: bool = False   -> SEIntakeRecordQueryInvalidRecentlyChangedFirst
Exceptions in P/models/intake/exceptions/intake_record_query_exceptions.py: SEInvalidIntakeRecordQueryException, SEIntakeRecordQueryInvalidRecentlyChangedFirst. Re-exported by erp_devops.models.intake.exceptions.

GithubIssue (P/models/github/issues/github_issue.py) is removed at the end of the ticket (task K19), and ReadIssue replaces it.

### <a id="k11"></a>K11: RequestRepository and ConfigurationRepository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K09](#k09), [K10](#k10) | [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request/__init__.py`
- `backend/devops/src/erp_devops/storage/request/request_repository.py`
- `backend/devops/src/erp_devops/storage/request/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/request/exceptions/intake_record_errors.py`
- `backend/devops/src/erp_devops/storage/configuration/__init__.py`
- `backend/devops/src/erp_devops/storage/configuration/configuration_repository.py`
- `backend/devops/src/erp_devops/storage/configuration/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/configuration/exceptions/config_storage_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/request backend/devops/tests/storage/configuration -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them.

**Brief:**

Build the two local-disk repositories of `devops` on its own `BaseRepository`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): one `storage/<entity>/<entity>_repository.py` per entity with stored data, only the five methods, an unsupported one raising through `self._unsupported(...)`, and `list` returning every matching record in order. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)): import nothing AGPL. Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

**`RequestRepository`** takes over `IntakeRecordRepository` (`storage/intake/`). Keep:
- its atomic writes and its file layout, so that existing records still read;
- its log lines, which never hold a request's text;
- its exceptions, as new classes in `storage/request/exceptions/intake_record_errors.py`.

`modified_at` becomes the private order of `list(IntakeRecordQuery(recently_changed_first=True))`. Run the blocking file I/O through `asyncio.to_thread` in private sync helpers, declared before the async methods.

**`ConfigurationRepository`** takes over `ConfigFileRepository` (`storage/config/`).

Leave the old `storage/intake/` and `storage/config/` in place: the old services import them until task K19 removes them. Follow AGENT.md and CLAUDE.md: banners, async after sync, Google docstrings with `Notes:`, the logging rules (logger last in the constructor, lazy arguments, ERROR before raising), the `exception-and-log-messages` skill, and no `|`.

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. IntakeRecordQuery: erp_devops.models.intake.intake_record_query.IntakeRecordQuery (recently_changed_first: bool = False). Paths are under backend/devops/src/erp_devops (P).

P/storage/request/__init__.py, P/storage/request/request_repository.py
class RequestRepository(BaseRepository[IntakeRecord, str, IntakeRecord, IntakeRecord, IntakeRecordQuery])
    def __init__(self, records_dir: Path, logger: Optional[Logger] = None) -> None
    async def create(self, payload: IntakeRecord) -> IntakeRecord      Writes the record of payload.submission.submission_id atomically and returns it. SEIntakeRecordUnwritableError when it cannot be written.
    async def read(self, key: str) -> Optional[IntakeRecord]            The record of a submission id, or None when none is stored. SEIntakeRecordUnreadableError when the file is unreadable or invalid.
    async def update(self, key: str, change: IntakeRecord) -> IntakeRecord   Replaces the stored record of key with change atomically and returns it. SEIntakeRecordUnwritableError.
    async def delete(self, key: str) -> None                            SEOperationNotSupportedError
    async def list(self, query: IntakeRecordQuery) -> List[IntakeRecord]   Every stored record by submission id, or the last written first when query.recently_changed_first. SEIntakeRecordUnreadableError.
    Files: the same layout in records_dir as IntakeRecordRepository. The blocking file reads and writes run through asyncio.to_thread in private sync helpers.
Exceptions in P/storage/request/exceptions/intake_record_errors.py, re-exported by erp_devops.storage.request.exceptions: SEIntakeRecordStorageError(Exception), SEIntakeRecordUnreadableError(SEIntakeRecordStorageError), SEIntakeRecordUnwritableError(SEIntakeRecordStorageError).

P/storage/configuration/__init__.py, P/storage/configuration/configuration_repository.py
class ConfigurationRepository(BaseRepository[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])
    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None
    async def read(self, key: None) -> Optional[Dict[str, JsonValue]]   The YAML mapping of path. SEConfigFileUnreadableError when the file is missing, unreadable or not a mapping, as ConfigFileRepository.read did.
    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError
Exceptions in P/storage/configuration/exceptions/config_storage_errors.py, re-exported by erp_devops.storage.configuration.exceptions: SEConfigStorageError(Exception), SEConfigFileUnreadableError(SEConfigStorageError).

### <a id="k12"></a>K12: UserTicketRepository and VulnerabilityRepository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K09](#k09), [K10](#k10) | [K15](#k15), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/user_ticket/__init__.py`
- `backend/devops/src/erp_devops/storage/user_ticket/user_ticket_repository.py`
- `backend/devops/src/erp_devops/storage/vulnerability/__init__.py`
- `backend/devops/src/erp_devops/storage/vulnerability/vulnerability_repository.py`
- `backend/devops/src/erp_devops/storage/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/exceptions/github_errors.py`
- `backend/devops/src/erp_devops/storage/exceptions/secret_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/user_ticket backend/devops/tests/storage/vulnerability -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them.

**Brief:**

Build the two GitHub repositories of `devops`, which replace `GithubAppClient` and `SecretFileReader`, on its own `BaseRepository`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)):
- only the five methods;
- every helper, the private key read included, a private method of each repository, and those private methods may repeat across the two;
- `storage/exceptions/` holding the families both share (GitHub errors and secret errors).

Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)): import nothing AGPL. Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

Port the code of `storage/github/github_app_client.py` and `storage/secrets/secret_file_reader.py`:
- JWT minting, the installation-token exchange, the headers, the calls, the status checks and the answer parsing become private methods;
- `create_issue`, `get_issue`, `add_sub_issue` and `list_issues` become `create`, `read`, `update` and `list` of `UserTicketRepository`;
- `report_vulnerability` becomes `create` of `VulnerabilityRepository`.

Keep every security note: the JWT, the token, the key and a request's text are never logged; an error log holds the exception type or the HTTP status only. Leave the old `storage/github/` and `storage/secrets/` in place until task K19.

Follow AGENT.md and CLAUDE.md: banners, async after sync, Google docstrings, the logging rules, the `exception-and-log-messages` skill, and no `|`.

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Models: ReadIssue (erp_devops.models.reads.read_issue; number, labels, updated_at, id, html_url), GithubIssueDraft (erp_devops.models.github.issues.github_issue_draft), GithubSubIssueLink (erp_devops.models.github.issues.github_sub_issue_link; sub_issue_id), GithubIssueQuery (erp_devops.models.github.issues.github_issue_query; label), GithubAdvisoryDraft and GithubAdvisory (erp_devops.models.github.advisories.*), GithubAppConfig (erp_devops.models.config.intake.github_app_config). Paths are under backend/devops/src/erp_devops (P).

P/storage/user_ticket/__init__.py, P/storage/user_ticket/user_ticket_repository.py
class UserTicketRepository(BaseRepository[ReadIssue, int, GithubIssueDraft, GithubSubIssueLink, GithubIssueQuery])
    API_VERSION, SEARCH_PAGE_SIZE, SEARCH_PAGE_MAX, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient
    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None
    async def create(self, payload: GithubIssueDraft) -> ReadIssue       POST /repos/{owner}/{repo}/issues {title, body, labels}. The answer is read as a ReadIssue with id and html_url.
    async def read(self, key: int) -> Optional[ReadIssue]                GET /repos/{owner}/{repo}/issues/{key}. None on a 404.
    async def update(self, key: int, change: GithubSubIssueLink) -> ReadIssue   POST /repos/{owner}/{repo}/issues/{key}/sub_issues {"sub_issue_id": change.sub_issue_id}. Returns the parent issue of GitHub's answer.
    async def delete(self, key: int) -> None                              SEOperationNotSupportedError
    async def list(self, query: GithubIssueQuery) -> List[ReadIssue]      GET /search/issues for repo:{owner}/{repo} is:issue label:"{query.label}", paged as GithubAppClient.list_issues did.

P/storage/vulnerability/__init__.py, P/storage/vulnerability/vulnerability_repository.py
class VulnerabilityRepository(BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, NoPayload, NoPayload])
    API_VERSION, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient
    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None
    async def create(self, payload: GithubAdvisoryDraft) -> GithubAdvisory   POST /repos/{owner}/{repo}/security-advisories/reports {summary, description} (BR-F25-12, private)
    async def read(self, key: str), update(self, key: str, change: NoPayload), delete(self, key: str), list(self, query: NoPayload)   -> SEOperationNotSupportedError

Both repositories: each call mints the App JWT from the private key read from secrets_dir / config.private_key_key, exchanges it for an installation token, then calls the API (one httpx.AsyncClient per call, nothing cached or retried). These steps are private methods of each class, with no shared helper class. Never logged: the JWT, the token, the key or a request's text.
Errors: SEGithubNotAnsweringError (unreachable, timeout, 5xx, 429), SEGithubRefusedError (a missing setting, another non-2xx status, an invalid answer), SESecretUnreadableError (the key file is missing or unreadable).
Exceptions: P/storage/exceptions/github_errors.py (SEGithubError(Exception), SEGithubNotAnsweringError(SEGithubError), SEGithubRefusedError(SEGithubError)) and P/storage/exceptions/secret_errors.py (SESecretError(Exception), SESecretUnreadableError(SESecretError)), re-exported by erp_devops.storage.exceptions (P/storage/exceptions/__init__.py).

### <a id="k13"></a>K13: TriageService, HealthService and LogService on BaseService

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K07](#k07), [K09](#k09), [K10](#k10) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/triage/triage_service.py`
- `backend/devops/src/erp_devops/service/health/health_service.py`
- `backend/devops/src/erp_devops/service/log/__init__.py`
- `backend/devops/src/erp_devops/service/log/log_service.py`
- `backend/devops/src/erp_devops/service/log/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/log/exceptions/logging_errors.py`
- `backend/devops/src/erp_devops/service/clock/__init__.py`
- `backend/devops/src/erp_devops/service/clock/clock.py`
- `backend/devops/src/erp_devops/service/clock/system_clock.py`
- `backend/devops/src/erp_devops/service/priority/__init__.py`
- `backend/devops/src/erp_devops/service/priority/triage_prioritiser.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/triage backend/devops/tests/service/health backend/devops/tests/service/log -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them. `service/clock/` and `service/priority/` are gone.

**Brief:**

Put three services on devops's own `BaseService`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): five async methods; an unsupported one raises through `self._unsupported(...)`; a single resource answers `get(None)`; named commands are listed in the class docstring's `Notes:`; helpers become private methods. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), roadmap [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

**`TriageService`** (rewrite in place):
- `triage` becomes `create(TriageCreation)`;
- `target_for` and `time_left` become private methods, and their results fill `Triage.target` and `Triage.time_left`;
- `check`, `acknowledge`, `resolve` and `flag_late` stay sync named commands and recompute `time_left`;
- `TriagePrioritiser.rank` becomes the named command `rank`;
- the `Clock` ABC and `SystemClock` become the optional `clock` callable and a private `_now()`.

Delete `service/clock/` and `service/priority/`, which nothing else imports. Keep BR-F25-14 as T1.11 built it.

**`HealthService`**: `check()` becomes `get(None)`.

**`LogService`** replaces `service/logs/logging_service.py`, with `configure()` as a sync named command. Leave `service/logs/` in place: the old `AppFactory` imports it until task K19. Write `LogService`'s exceptions as new classes in `service/log/exceptions/logging_errors.py`.

The old `api/v1/health.py` calls `check()` until task K18 switches it, so the API tests stay red until then. Follow AGENT.md and CLAUDE.md (banners, sync before async, docstrings, logging, no `|`).

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Named commands are sync and are declared before the async five. Paths are under backend/devops/src/erp_devops (P).

P/service/triage/triage_service.py
class TriageService(BaseService[Triage, int, TriageCreation, NoPayload, NoPayload])
    def __init__(self, targets: TriageTargetsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
        clock returns the current timezone-aware time. Without one, a private _now() answers datetime.now(timezone.utc).
    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]   As TriagePrioritiser.rank: lexicographic on companies, users and votes, with the lowest ticket number breaking a tie, giving priorities 1..n.
    def check(self, triage: Triage) -> Triage   The triage with time_left counted at now, and state LATE when a target that still applies has passed. A resolved or already late triage keeps its stage and state.
    def flag_late(self, triages: List[Triage]) -> List[Triage]   The late ones, checked, in the order given (one WARNING per late ticket).
    def acknowledge(self, triage: Triage) -> Triage   SETriageTransitionError unless it is triaged and on time.
    def resolve(self, triage: Triage) -> Triage       SETriageTransitionError unless it is acknowledged or late, and not resolved.
    async def create(self, payload: TriageCreation) -> Triage   (was ``triage``) target = the configured TriageTarget of payload.severity; acknowledge_by and resolve_by counted in whole hours from now; resolve_at_next_release from the target; time_left counted at now.
    async def get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int), list(self, query: NoPayload)   -> SEOperationNotSupportedError
    time_left by stage: TRIAGED gives both targets' seconds left, ACKNOWLEDGED the resolve target's only, RESOLVED an empty TriageTimeLeft() (as TriageService.time_left did).
    Models: Triage (fields target: Optional[TriageTarget], time_left: TriageTimeLeft), TriageCreation (ticket, severity, priority), TriageTimeLeft, TriageTargetsConfig, Reach.
Exceptions: erp_devops.service.triage.exceptions: SETriageError, SETriageTransitionError (unchanged).

P/service/health/health_service.py
class HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload])
    def __init__(self, logger: Optional[Logger] = None) -> None
    async def get(self, key: None) -> Optional[ServiceHealth]   ServiceHealth() with status OK, as check() did.
    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError

P/service/configuration/__init__.py, P/service/configuration/configuration_service.py
class ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload])
    def __init__(self, path: Path, repository: Optional[ConfigurationRepository] = None, logger: Optional[Logger] = None) -> None   (the default is ConfigurationRepository(path), from erp_devops.storage.configuration.configuration_repository)
    async def get(self, key: None) -> Optional[DevopsConfig]   The validated configuration, as ConfigService.load did. SEDevopsConfigInvalidError when the file is unreadable or invalid.
    async def create, update, delete, list   -> SEOperationNotSupportedError
Exceptions: P/service/configuration/exceptions/devops_config_errors.py (SEDevopsConfigError(Exception), SEDevopsConfigInvalidError(SEDevopsConfigError)), re-exported by erp_devops.service.configuration.exceptions.

P/service/log/__init__.py, P/service/log/log_service.py
class LogService(BaseService[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])
    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None
    def configure(self) -> None   A named command, as LoggingService.configure: reads the logging YAML at path and applies it. SELoggingConfigInvalidError.
    async def create, get, update, delete, list   -> SEOperationNotSupportedError
Exceptions: P/service/log/exceptions/logging_errors.py (SELoggingError(Exception), SELoggingConfigInvalidError(SELoggingError)), re-exported by erp_devops.service.log.exceptions.

### <a id="k14"></a>K14: ConfigurationService on BaseService

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K07](#k07), [K11](#k11) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/configuration/__init__.py`
- `backend/devops/src/erp_devops/service/configuration/configuration_service.py`
- `backend/devops/src/erp_devops/service/configuration/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/configuration/exceptions/devops_config_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/configuration -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them.

**Brief:**

Build `ConfigurationService`, the service of the configuration entity. It replaces `service/config/config_service.py` and sits on devops's own `BaseService` and on `ConfigurationRepository` (task K11), as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): a single resource answers `get(None)`, and the other four raise through `self._unsupported(...)`. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it. Port `ConfigService.load`: read through the repository, validate into `DevopsConfig`, and turn a storage error or a validation error into `SEDevopsConfigInvalidError` with its cause kept. Log at ERROR before raising, with only `type(error).__name__`. Write the exceptions as new classes in `service/configuration/exceptions/devops_config_errors.py`. Leave `service/config/` in place until task K19. Follow AGENT.md and CLAUDE.md (no `|`).

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Named commands are sync and are declared before the async five. Paths are under backend/devops/src/erp_devops (P).

P/service/triage/triage_service.py
class TriageService(BaseService[Triage, int, TriageCreation, NoPayload, NoPayload])
    def __init__(self, targets: TriageTargetsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
        clock returns the current timezone-aware time. Without one, a private _now() answers datetime.now(timezone.utc).
    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]   As TriagePrioritiser.rank: lexicographic on companies, users and votes, with the lowest ticket number breaking a tie, giving priorities 1..n.
    def check(self, triage: Triage) -> Triage   The triage with time_left counted at now, and state LATE when a target that still applies has passed. A resolved or already late triage keeps its stage and state.
    def flag_late(self, triages: List[Triage]) -> List[Triage]   The late ones, checked, in the order given (one WARNING per late ticket).
    def acknowledge(self, triage: Triage) -> Triage   SETriageTransitionError unless it is triaged and on time.
    def resolve(self, triage: Triage) -> Triage       SETriageTransitionError unless it is acknowledged or late, and not resolved.
    async def create(self, payload: TriageCreation) -> Triage   (was ``triage``) target = the configured TriageTarget of payload.severity; acknowledge_by and resolve_by counted in whole hours from now; resolve_at_next_release from the target; time_left counted at now.
    async def get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int), list(self, query: NoPayload)   -> SEOperationNotSupportedError
    time_left by stage: TRIAGED gives both targets' seconds left, ACKNOWLEDGED the resolve target's only, RESOLVED an empty TriageTimeLeft() (as TriageService.time_left did).
    Models: Triage (fields target: Optional[TriageTarget], time_left: TriageTimeLeft), TriageCreation (ticket, severity, priority), TriageTimeLeft, TriageTargetsConfig, Reach.
Exceptions: erp_devops.service.triage.exceptions: SETriageError, SETriageTransitionError (unchanged).

P/service/health/health_service.py
class HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload])
    def __init__(self, logger: Optional[Logger] = None) -> None
    async def get(self, key: None) -> Optional[ServiceHealth]   ServiceHealth() with status OK, as check() did.
    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError

P/service/configuration/__init__.py, P/service/configuration/configuration_service.py
class ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload])
    def __init__(self, path: Path, repository: Optional[ConfigurationRepository] = None, logger: Optional[Logger] = None) -> None   (the default is ConfigurationRepository(path), from erp_devops.storage.configuration.configuration_repository)
    async def get(self, key: None) -> Optional[DevopsConfig]   The validated configuration, as ConfigService.load did. SEDevopsConfigInvalidError when the file is unreadable or invalid.
    async def create, update, delete, list   -> SEOperationNotSupportedError
Exceptions: P/service/configuration/exceptions/devops_config_errors.py (SEDevopsConfigError(Exception), SEDevopsConfigInvalidError(SEDevopsConfigError)), re-exported by erp_devops.service.configuration.exceptions.

P/service/log/__init__.py, P/service/log/log_service.py
class LogService(BaseService[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])
    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None
    def configure(self) -> None   A named command, as LoggingService.configure: reads the logging YAML at path and applies it. SELoggingConfigInvalidError.
    async def create, get, update, delete, list   -> SEOperationNotSupportedError
Exceptions: P/service/log/exceptions/logging_errors.py (SELoggingError(Exception), SELoggingConfigInvalidError(SELoggingError)), re-exported by erp_devops.service.log.exceptions.

### <a id="k15"></a>K15: RequestService: intake, sanitising, routing, masking, retries and the request reads in one service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K09](#k09), [K11](#k11), [K12](#k12) | [K18](#k18), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/__init__.py`
- `backend/devops/src/erp_devops/service/request/request_service.py`
- `backend/devops/src/erp_devops/service/request/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/request/exceptions/intake_errors.py`
- `backend/devops/src/erp_devops/service/request/exceptions/screenshot_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request -n 2` passes. `uv run mypy backend/devops/src/erp_devops/service/request` passes. `uv run ruff check` and `uv run ruff format --check` pass on the files.

**Brief:**

Build `RequestService`, the one service of the requests entity, on devops's own `BaseService`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): every helper becomes a private method, with no collaborator class, and a service may call the repositories of other entities. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), roadmap [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

Merge into private methods of `RequestService`:
- `IntakeService.submit`, which becomes `create`;
- `RouteSelector.select`;
- `SummarySanitiser.sanitise` and `title`;
- `ScreenshotMasker.mask`;
- `CallRetrier`;
- `RequestReader._item`, `_ordered`, `list_requests` and `get_request`, which become `list` and `get`;
- `ListPager`.

They call `RequestRepository`, `UserTicketRepository` and `VulnerabilityRepository`. Keep every rule and note of the old classes:
- the record is saved before any GitHub call and after each step, so a resend resumes and never files twice;
- the text, the company and the reporter are never logged, and the screenshot is never sent;
- a security report is private (BR-F25-12);
- the GitHub errors map to `SEIntakeSendFailedError` and `SEIntakeRefusedError` as before.

Write the intake and screenshot error families as new classes in `service/request/exceptions/`. Leave the old `service/intake`, `routing`, `sanitising`, `screenshots`, `retries` and `reads` folders in place until task K19.

The class will be long. Keep each method short, and keep the folder at five Python files at most. Follow AGENT.md and CLAUDE.md (banners, sync helpers before async helpers, docstrings, the logging rules, the `exception-and-log-messages` skill, no `|`).

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Paths are under backend/devops/src/erp_devops (P).

P/service/request/__init__.py, P/service/request/request_service.py
class RequestService(BaseService[RequestItem, str, IntakeSubmission, NoPayload, RequestFilter])
    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state", "company", "kind")
    REFERENCE_PATTERN: ClassVar[re.Pattern[str]] (as RequestReader)
    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, logger: Optional[Logger] = None) -> None
        Loads SanitiserCatalog.load(intake.sanitiser_catalog_path) and SecurityTermCatalog.load(intake.security_terms_path). The default repositories are RequestRepository(intake.records_dir), UserTicketRepository(github, intake.secrets_dir) and VulnerabilityRepository(github, intake.secrets_dir).
    async def create(self, payload: IntakeSubmission) -> RequestItem
        Files or resumes the submission exactly as IntakeService.submit did: the route, the sanitising, the screenshot masking, retries with intake.retry_base_wait_ms, the record saved (requests.create, then requests.update) before each GitHub call and after each step, and the USER feature (user_tickets.create), the USER ticket (user_tickets.create) and its link (user_tickets.update(feature number, GithubSubIssueLink(sub_issue_id=ticket id))), or the private advisory (vulnerabilities.create). Returns the request as get shows it (status RequestState.RECEIVED).
        Raises SEIntakeSendFailedError (GitHub not answering after the retries), SEIntakeRefusedError (GitHub refuses) and SEScreenshotUnreadableError (the screenshot cannot be decoded).
    async def get(self, key: str) -> Optional[RequestItem]   None for an unknown or malformed reference. A security report is private, with no text and no issue (BR-F25-12).
    async def update(self, key: str, change: NoPayload) -> RequestItem   SEOperationNotSupportedError
    async def delete(self, key: str) -> None                             SEOperationNotSupportedError
    async def list(self, query: RequestFilter) -> ListPage   As RequestReader.list_requests(query.cursor, query.limit, query.view, query.filters), reading requests.list(IntakeRecordQuery(recently_changed_first=&lt;view is RECENTLY_CHANGED>)). Raises SEReadInvalidCursorError, SEReadInvalidLimitError and SEReadInvalidViewError (erp_devops.service.exceptions).
    The route selector, sanitiser, screenshot masker, call retrier and list pager are private methods of this class.
Exceptions: P/service/request/exceptions/intake_errors.py (SEIntakeError(Exception), SEIntakeRefusedError(SEIntakeError), SEIntakeSendFailedError(SEIntakeError)) and P/service/request/exceptions/screenshot_errors.py (SEScreenshotError(Exception), SEScreenshotUnreadableError(SEScreenshotError)), re-exported by erp_devops.service.request.exceptions.
Uses: RequestRepository (erp_devops.storage.request.request_repository), UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository), VulnerabilityRepository (erp_devops.storage.vulnerability.vulnerability_repository), IntakeRecordQuery, GithubIssueDraft, GithubSubIssueLink, GithubAdvisoryDraft, RequestFilter (erp_devops.models.reads.filters.request_filter), RequestItem (erp_devops.models.reads.items.request_item), ListPage (erp_devops.models.reads.list_page).

### <a id="k16"></a>K16: UserTicketService and UserFeatureService

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K06](#k06), [K09](#k09), [K11](#k11), [K12](#k12) | [K18](#k18), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/user_ticket/__init__.py`
- `backend/devops/src/erp_devops/service/user_ticket/user_ticket_service.py`
- `backend/devops/src/erp_devops/service/user_feature/__init__.py`
- `backend/devops/src/erp_devops/service/user_feature/user_feature_service.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/user_ticket backend/devops/tests/service/user_feature -n 2` passes. `uv run mypy backend/devops/src/erp_devops/service/user_ticket backend/devops/src/erp_devops/service/user_feature` passes. `uv run ruff check` and `uv run ruff format --check` pass on the files.

**Brief:**

Build the services of the USER tickets and USER features entities on devops's own `BaseService`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): reads go through the five methods; `get` returns None for the router's 404; helpers become private methods, which may repeat across the services of one package; a service may call another entity's repository. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

Port `IssueReader`, `TicketLabelReader` and `ListPager`:
- `list_tickets` and `get_ticket` become `UserTicketService.list` and `get`;
- `list_features` becomes `UserFeatureService.list`;
- the label reading and the pager become private methods of each service that uses them.

They read through `UserTicketRepository.list(GithubIssueQuery(label=...))` and `read(n)`, and `RequestRepository.list(IntakeRecordQuery())`. Map `SEGithubNotAnsweringError` to `SEReadSourceNotAnsweringError`, and any other `SEGithubError` or invalid answer to `SEReadSourceRefusedError` (both from `erp_devops.service.exceptions`), with the cause kept. Security reports are never read (BR-F25-12). Leave `service/reads/` in place until task K19. Follow AGENT.md and CLAUDE.md (no `|`).

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Repositories: UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository; read(int) -> Optional[ReadIssue], list(GithubIssueQuery) -> List[ReadIssue]), RequestRepository (erp_devops.storage.request.request_repository; read(str), list(IntakeRecordQuery) -> List[IntakeRecord]). Paths are under backend/devops/src/erp_devops (P).

P/service/user_ticket/__init__.py, P/service/user_ticket/user_ticket_service.py
class UserTicketService(BaseService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter])
    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)
    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None
        The defaults are UserTicketRepository(github, intake.secrets_dir) and RequestRepository(intake.records_dir).
    async def get(self, key: int) -> Optional[UserTicketDetail]   As IssueReader.get_ticket. None when there is no such filed USER ticket.
    async def list(self, query: IssueFilter) -> ListPage           As IssueReader.list_tickets(query.cursor, query.limit, query.view, query.filters).
    async def create(self, payload: NoPayload), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError
    The ticket labels (component, state, triage summary) and the list pager are private methods.

P/service/user_feature/__init__.py, P/service/user_feature/user_feature_service.py
class UserFeatureService(BaseService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])
    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)
    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None
    async def list(self, query: IssueFilter) -> ListPage   As IssueReader.list_features(query.cursor, query.limit, query.view, query.filters).
    async def create(self, payload: NoPayload), get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError

P/service/ticket_draft/__init__.py, P/service/ticket_draft/ticket_draft_service.py
class TicketDraftService(BaseService[TicketDraft, None, NoPayload, NoPayload, NoPayload])
    def __init__(self, intake: IntakeConfig, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None   (the default is RequestRepository(intake.records_dir))
    async def get(self, key: None) -> Optional[TicketDraft]   As RequestReader.next_draft: the draft of the next waiting public request, or None when none waits. Never a security report (BR-F25-12).
    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError

Errors (erp_devops.service.exceptions): SEReadSourceNotAnsweringError (GitHub not answering), SEReadSourceRefusedError (GitHub refuses or answers invalid data), SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError.
Models: IssueFilter (erp_devops.models.reads.filters.issue_filter), UserTicketDetail and TicketDraft (erp_devops.models.reads.tickets.*), UserFeatureItem (erp_devops.models.reads.items.user_feature_item), ListPage (erp_devops.models.reads.list_page).

### <a id="k17"></a>K17: TicketDraftService

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K06](#k06), [K09](#k09), [K11](#k11) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/ticket_draft/__init__.py`
- `backend/devops/src/erp_devops/service/ticket_draft/ticket_draft_service.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/ticket_draft -n 2` passes. `uv run mypy backend/devops/src/erp_devops/service/ticket_draft` passes. `uv run ruff check` and `uv run ruff format --check` pass on the files.

**Brief:**

Build `TicketDraftService`, the service of the ticket drafts entity, on devops's own `BaseService`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): a single resource answers `get(None)`, and None becomes the router's 404. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it. Port `RequestReader.next_draft` and the helpers it uses as private methods, reading `RequestRepository.list(IntakeRecordQuery())`. A waiting security report is never a draft (BR-F25-12). The other four operations raise through `self._unsupported(...)`. Leave `service/reads/` in place until task K19. Follow AGENT.md and CLAUDE.md (no `|`).

Interface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported("&lt;name>"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Repositories: UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository; read(int) -> Optional[ReadIssue], list(GithubIssueQuery) -> List[ReadIssue]), RequestRepository (erp_devops.storage.request.request_repository; read(str), list(IntakeRecordQuery) -> List[IntakeRecord]). Paths are under backend/devops/src/erp_devops (P).

P/service/user_ticket/__init__.py, P/service/user_ticket/user_ticket_service.py
class UserTicketService(BaseService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter])
    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)
    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None
        The defaults are UserTicketRepository(github, intake.secrets_dir) and RequestRepository(intake.records_dir).
    async def get(self, key: int) -> Optional[UserTicketDetail]   As IssueReader.get_ticket. None when there is no such filed USER ticket.
    async def list(self, query: IssueFilter) -> ListPage           As IssueReader.list_tickets(query.cursor, query.limit, query.view, query.filters).
    async def create(self, payload: NoPayload), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError
    The ticket labels (component, state, triage summary) and the list pager are private methods.

P/service/user_feature/__init__.py, P/service/user_feature/user_feature_service.py
class UserFeatureService(BaseService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])
    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)
    FACETS: ClassVar[Tuple[str, ...]] = ("state",)
    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None
    async def list(self, query: IssueFilter) -> ListPage   As IssueReader.list_features(query.cursor, query.limit, query.view, query.filters).
    async def create(self, payload: NoPayload), get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError

P/service/ticket_draft/__init__.py, P/service/ticket_draft/ticket_draft_service.py
class TicketDraftService(BaseService[TicketDraft, None, NoPayload, NoPayload, NoPayload])
    def __init__(self, intake: IntakeConfig, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None   (the default is RequestRepository(intake.records_dir))
    async def get(self, key: None) -> Optional[TicketDraft]   As RequestReader.next_draft: the draft of the next waiting public request, or None when none waits. Never a security report (BR-F25-12).
    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError

Errors (erp_devops.service.exceptions): SEReadSourceNotAnsweringError (GitHub not answering), SEReadSourceRefusedError (GitHub refuses or answers invalid data), SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError.
Models: IssueFilter (erp_devops.models.reads.filters.issue_filter), UserTicketDetail and TicketDraft (erp_devops.models.reads.tickets.*), UserFeatureItem (erp_devops.models.reads.items.user_feature_item), ListPage (erp_devops.models.reads.list_page).

### <a id="k18"></a>K18: The devops API on the new services: providers, AppFactory, the 405 handler and async routers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K08](#k08), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/src/erp_devops/api/dependencies.py`
- `backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py`
- `backend/devops/src/erp_devops/api/exception_handlers/problem_handler.py`
- `backend/devops/src/erp_devops/api/exception_handlers/read_problem_handler.py`
- `backend/devops/src/erp_devops/api/v1/health.py`
- `backend/devops/src/erp_devops/api/v1/intake/requests.py`
- `backend/devops/src/erp_devops/api/v1/intake/user_features.py`
- `backend/devops/src/erp_devops/api/v1/intake/user_tickets.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api -n 2` passes, `tests/api/test_openapi.py` included. `uv run mypy backend/devops/src/erp_devops/api` passes. `uv run ruff check` and `uv run ruff format --check` pass on the files. `uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8000`, run from `backend/devops/`, starts and answers `GET /v1/health` with 200.

**Brief:**

Move the `devops` API layer onto the new services. T1.40 ([roadmap row](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40), [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md)) says: 'the routers call the five methods, the file endpoints become async, and the router maps a request to the receipt POST /v1/intake/requests answers'. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) says that `SEOperationNotSupportedError` is answered 405 by a global problem+json handler, that `get` returning None answers 404, and that `openapi.json` and the front ends do not change. D388 ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)): the handler is devops's own. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

**Do not change any path, endpoint function name, status code, response model, tag or docstring text before `\f`.** FastAPI builds the operation ids and descriptions from them, and `tests/api/test_openapi.py` compares `app.openapi()` with the snapshot taken before the change. Rewrite only the `Notes:` after `\f` that said 'It is a def and not an async def'.

The api layer imports only `service` and `models`, never `storage`. `AppFactory.create` stays a sync classmethod with no argument. Await the configuration on a private worker-thread event loop (`concurrent.futures.ThreadPoolExecutor` with `asyncio.run`), because uvicorn calls the factory inside its own running loop.

Update the imports of `ProblemHandler` and `ReadProblemHandler` to the new exception packages, with the same codes and statuses. `HealthService.get(None)` is typed Optional: answer a None with `SEReadNotFoundError` so that mypy passes, although it never happens.

Follow AGENT.md and CLAUDE.md (no `|`, docstrings, logging).

Interface (the tests and the code meet on it): Paths are under backend/devops/src/erp_devops (P).

P/api/dependencies.py (module-level provider functions, as FastAPI's Depends needs and as today)
def get_logger(request: Request) -> Logger
def get_health_service(request: Request) -> HealthService              (request.app.state.health_service)
def get_request_service(request: Request) -> RequestService            (request.app.state.request_service)
def get_user_ticket_service(request: Request) -> UserTicketService     (request.app.state.user_ticket_service)
def get_user_feature_service(request: Request) -> UserFeatureService   (request.app.state.user_feature_service)
def get_ticket_draft_service(request: Request) -> TicketDraftService   (request.app.state.ticket_draft_service)
The classes are imported from erp_devops.service.health.health_service, erp_devops.service.request.request_service, erp_devops.service.user_ticket.user_ticket_service, erp_devops.service.user_feature.user_feature_service and erp_devops.service.ticket_draft.ticket_draft_service.

P/api/exception_handlers/operation_problem_handler.py
class OperationProblemHandler(ReadProblemHandler)
    ANSWERS: ClassVar[Dict[type, Tuple[str, int]]] = {**ReadProblemHandler.ANSWERS, SEOperationNotSupportedError: (ProblemHandler.REQUEST_CODE, 405)}
    It inherits its constructor and register: OperationProblemHandler(catalog_path: Path, logger: Optional[Logger] = None).register(app: FastAPI) -> None
    An SEOperationNotSupportedError (erp_devops.models.exceptions) raised by an endpoint answers 405, media type application/problem+json, with a body whose code is DEVOPS-REQUEST-01 and whose status is 405.

P/api/app_factory.py
class AppFactory
    create() -> FastAPI, a classmethod with no argument: LogService(Path(cls.LOGGER_PATH)).configure(); then the DevopsConfig of ConfigurationService(Path(cls.CONFIG_PATH), logger=logger).get(None), awaited on its own event loop in a worker thread by a private classmethod (uvicorn calls the factory inside its running loop); then AppFactory(config, logger).build(). An invalid configuration still raises SEDevopsConfigInvalidError before the application exists.
    build() -> FastAPI puts on app.state: logger, health_service (HealthService(logger)), request_service (RequestService(intake, github, logger=logger)), user_ticket_service (UserTicketService(intake, github, logger=logger)), user_feature_service (UserFeatureService(intake, github, logger=logger)) and ticket_draft_service (TicketDraftService(intake, logger=logger)). It registers OperationProblemHandler(&lt;catalogue folder>/error_codes.yaml) in place of ReadProblemHandler, and includes the same four routers.

Routers: every endpoint is an ``async def``. Paths, function names, status codes, response models, tags and the docstring text before ``\f`` are unchanged, so app.openapi() is unchanged.
    POST /v1/intake/requests              submit(submission: IntakeSubmission, service: RequestService, logger) -> IntakeReceipt: item = await service.create(submission); return IntakeReceipt(reference=item.reference, status=item.status)
    GET  /v1/intake/requests              list_requests(request: RequestFilter, service: RequestService, logger) -> ListPage: await service.list(request)
    GET  /v1/intake/requests/{reference}  get_request(reference: str, service: RequestService, logger) -> RequestItem: await service.get(reference); None raises SEReadNotFoundError (404)
    GET  /v1/intake/user-features         list_user_features(request: IssueFilter, service: UserFeatureService, logger) -> ListPage: await service.list(request)
    GET  /v1/intake/user-tickets          list_user_tickets(request: IssueFilter, service: UserTicketService, logger) -> ListPage: await service.list(request)
    GET  /v1/intake/user-tickets/draft    get_draft(service: TicketDraftService, logger) -> TicketDraft: await service.get(None); None raises SEReadNotFoundError (404)
    GET  /v1/intake/user-tickets/{issue}  get_user_ticket(issue: int >= 1, service: UserTicketService, logger) -> UserTicketDetail: await service.get(issue); None raises SEReadNotFoundError (404)
    GET  /v1/health                       health(service: HealthService) -> ServiceHealth: await service.get(None)
SEReadNotFoundError comes from erp_devops.service.exceptions. ProblemHandler.ANSWERS keys come from erp_devops.service.request.exceptions (SEIntakeSendFailedError 503, SEIntakeRefusedError 502, SEScreenshotUnreadableError 422) and ReadProblemHandler.ANSWERS keys from erp_devops.service.exceptions, with the same codes and statuses as today.

### <a id="k19"></a>K19: Remove the old devops service and storage classes and check the whole service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K18](#k18) | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/intake/`
- `backend/devops/src/erp_devops/service/reads/`
- `backend/devops/src/erp_devops/service/retries/`
- `backend/devops/src/erp_devops/service/routing/`
- `backend/devops/src/erp_devops/service/sanitising/`
- `backend/devops/src/erp_devops/service/screenshots/`
- `backend/devops/src/erp_devops/service/config/`
- `backend/devops/src/erp_devops/service/logs/`
- `backend/devops/src/erp_devops/storage/intake/`
- `backend/devops/src/erp_devops/storage/config/`
- `backend/devops/src/erp_devops/storage/github/`
- `backend/devops/src/erp_devops/storage/secrets/`
- `backend/devops/src/erp_devops/models/github/issues/github_issue.py`
- `backend/devops/src/erp_devops/models/github/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/github/exceptions/github_issue_exceptions.py`
- `backend/devops/src/erp_devops/models/github/issues/exceptions/github_issue_exceptions.py`
- `backend/devops/src/erp_devops/models/github/issues/exceptions/__init__.py`

**Done when:** Every one of these passes:
- `uv run --package devops pytest backend/devops/tests -n 2`, the AGPL boundary test of `tests/boundary` included;
- `uv run mypy backend/devops/src`;
- `uv run ruff check backend/devops` and `uv run ruff format --check backend/devops`;
- `uv run pytest tests/conventions -n 2`, where the T1.39 layer rules find nothing in devops;
- `uv run pytest tests/layout/test_repository_paths.py`;
- `docker build -f backend/devops/Dockerfile .`, which builds the image;
- the Playwright tests of `frontend/devops`, as its `package.json` and `compose.e2e.yaml` run them.

`grep -rnE 'erp_devops\.(service\.(intake|reads|retries|routing|sanitising|screenshots|clock|priority|config|logs)|storage\.(intake|config|github|secrets))\b|\bGithubIssue\b|GithubAppClient|SecretFileReader|IssueReader|RequestReader' backend/devops` prints nothing.

**Brief:**

Finish the conversion of `devops` to one service and one repository per entity, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): no helper or collaborator class is left in `service/` or `storage/`. D388 ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)) applies: the AGPL boundary test keeps passing. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), acceptance criteria 1 to 5.

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

Delete the old modules, now that task K18 has switched the API and nothing imports them:
- `service/intake`, `reads`, `retries`, `routing`, `sanitising`, `screenshots`, `config` and `logs`, with their `exceptions/` folders;
- `storage/intake`, `config`, `github` and `secrets`;
- the `GithubIssue` model, with its exceptions file and its re-export in `models/github/exceptions/__init__.py`. If T1.38 named that exceptions file differently, delete the one it wrote and report its name.

What stays:
- `service/`: `configuration`, `exceptions`, `health`, `log`, `request`, `ticket_draft`, `triage`, `user_feature` and `user_ticket`;
- `storage/`: `configuration`, `exceptions`, `request`, `user_ticket` and `vulnerability`.

Then run the whole service's checks. A failure in a file another task owns goes to that task through `blocked_by`, never worked around (TKT-19). Do not edit `tests/conventions/`: if T1.39's layer rules flag something in `devops`, report it.

Interface (the tests and the code meet on it): K19 creates no module: it deletes modules and rewrites one re-export. Paths are under backend/devops/src/erp_devops (P), or backend/services/devops/src/erp_devops if T1.37 has not moved it.
- P/models/github/issues/github_issue.py is deleted: the class GithubIssue no longer exists, and nothing in backend/devops imports it.
- P/models/github/exceptions/github_issue_exceptions.py, the grouped file T1.38 writes for GithubIssue (SEInvalidGithubIssueException, SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber), is deleted; if T1.38 named it differently, that file is deleted and its name reported.
- P/models/github/exceptions/__init__.py keeps every import and every name of its sorted __all__ but those four classes; every other module of P/models/github/ is unchanged.
- P/service/ holds only configuration, exceptions, health, log, request, ticket_draft, triage, user_feature and user_ticket; P/storage/ holds only configuration, exceptions, request, user_ticket and vulnerability. The modules of service/intake, reads, retries, routing, sanitising, screenshots, config and logs, and of storage/intake, config, github and secrets, are deleted with their exceptions/ folders.
- No public class, signature or exception of the tasks K09 to K18 changes.

Plan change approved by the person on 2026-11-29 (TKT-11): T1.38 put the old GithubIssue exceptions (SEInvalidGithubIssueException, SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber) in `models/github/issues/exceptions/github_issue_exceptions.py`, re-exported by that folder's `__init__.py`, not in `models/github/exceptions/`. You now own both: delete `github_issue_exceptions.py` and remove those four names from the `__init__.py` imports and `__all__` (delete the `__init__.py` too if nothing is left in the folder and nothing imports the package).

### <a id="k20"></a>K20: The devops README and its graph

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 7 | [K19](#k19) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing. `grep -nE 'IntakeService|IssueReader|RequestReader|GithubAppClient|SecretFileReader|TriagePrioritiser|SystemClock|ConfigFileRepository|LoggingService|IntakeRecordRepository|ListPager|TicketLabelReader|CallRetrier|SummarySanitiser|RouteSelector' backend/devops/README.md` prints nothing.

**Brief:**

Update the README of the `devops` service so that it explains the new layout (TKT-29, the `readme` skill in `.claude/skills/readme/`, shaped like the root `README.md`):
- the 8 services (request, user ticket, user feature, ticket draft, triage, health, configuration, log), each in its entity's folder;
- the 4 repositories (request, user ticket, vulnerability, configuration);
- devops's own copies of `BaseService`, `BaseRepository`, `NoPayload`, `SEOperationNotSupportedError` and its 405 handler, and why it writes its own (D388, [docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md));
- the five operations, with `get(None)` for a single resource and an unsupported operation answered 405 (D576, [docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md));
- the triage's `create` and its named commands `rank`, `check`, `acknowledge`, `resolve` and `flag_late`;
- the async routers and the request-to-receipt mapping of `POST /v1/intake/requests`.

Link [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md) and [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).

Work in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.

What to change in the README:
- remove every removed class name (`IntakeService`, `IssueReader`, `RequestReader`, `ListPager`, `TicketLabelReader`, `CallRetrier`, `SummarySanitiser`, `RouteSelector`, `ScreenshotMasker` as a Python class, `TriagePrioritiser`, `Clock`, `SystemClock`, `GithubAppClient`, `IntakeRecordRepository`, `SecretFileReader`, `ConfigFileRepository`, `ConfigService`, `LoggingService`, `GithubIssue`);
- update the status callout;
- update the Mermaid diagram of How it works;
- update the Structure tree, one comment per entry;
- update the Testing section;
- redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.

Do not edit `backend/README.md`, the container READMEs or their `.graphify/` folders: `ticket_tree.py integrate` redraws them (TKT-16, TKT-29). Do not edit `docs/specs/`. If any page of `docs/technical/` names a removed class, report it rather than editing it, because this task owns no such page: a search before planning found none. `frontend/devops/README.md` names `ScreenshotMasker`, the Vue component, which stays. Write in plain British English, with no em dash.

### <a id="k21"></a>K21: Point test_page_filter.py at the code that replaced ListPager

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K10](#k10), [K15](#k15), [K16](#k16) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/reads/filters/test_page_filter.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/reads -n 2` passes with `erp_devops/service/reads/` deleted (run it after K19's deletions are in your tree, or check that the file no longer imports any `erp_devops.service.reads` name); ruff check and ruff format --check pass on the file.

**Brief:**

Plan change approved by the person on 2026-11-29 (TKT-11). K19 deletes the old `erp_devops/service/reads/` package (with `list_pager.py`, class `ListPager`), but `backend/devops/tests/models/reads/filters/test_page_filter.py` still imports `from erp_devops.service.reads.list_pager import ListPager`, and no task owned that file, so K19 stopped (TKT-19).

Fix only that file. Read it, then find where the paging `ListPager` did now lives in the new per-entity services of T1.40 (search `backend/devops/src/erp_devops/service/` and `storage/` for the cursor and limit handling, e.g. `CursorPage` from `erp_models.paging.cursor_page`, `PageFilter` from `erp_devops.models.reads.filters.page_filter`). Then either:
- port the test's paging cases to that replacement (keep every PageFilter validation case), or
- if the paging cases are already covered by the new services' tests (`backend/devops/tests/service/...`), drop only those cases and keep the PageFilter model cases, writing in your report which test covers each dropped case.

Do not touch any other file. Assumption (TKT-8): no specification decides between the two; take whichever keeps the same behaviours tested, and say so.

Interface: `backend/devops/tests/models/reads/filters/test_page_filter.py` imports no deleted module (`erp_devops.service.reads` and its `list_pager` are gone after K19); it tests `erp_devops.models.reads.filters.page_filter.PageFilter` and, if paging is tested there, the class or function of the new per-entity services that replaced `ListPager`.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of devops's own bases, NoPayload, the unsupported-operation error and the shared read errors",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/entities/test_base_service.py",
      "backend/devops/tests/entities/test_base_repository.py",
      "backend/devops/tests/entities/sample_service.py",
      "backend/devops/tests/entities/sample_repository.py",
      "backend/devops/tests/models/base/test_no_payload.py",
      "backend/devops/tests/models/exceptions/test_operation_errors.py",
      "backend/devops/tests/service/exceptions/test_read_errors.py"
    ],
    "brief": "Write the tests, first and red, of the `devops` service's own copies of the two abstract generic bases, of `NoPayload`, of `SEOperationNotSupportedError` and of the read error family that several services share. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), 'One abstract generic base per layer' and 'The closed devops service') says what they are. D388 ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)) says why devops writes its own copies: it may not link or copy AGPL code. Their place in the layout is [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), roadmap row [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).\n\nWork in `backend/devops/`. If T1.37 has not moved it yet, use `backend/services/devops/` and the same paths below it.\n\nWhat to test:\n- **The bases.** `sample_service.py` and `sample_repository.py` are concrete test subclasses, one class per file, that implement the five methods and raise `self._unsupported(...)` for one of them. Test that:\n  - each base cannot be instantiated while a method is abstract;\n  - a subclass works through the five async methods;\n  - `_unsupported` logs at ERROR, using `tests/support/logs/log_capture.py` as the other devops tests do, and returns an `SEOperationNotSupportedError` that the caller raises;\n  - no module of `erp_devops.entities` imports `erp_entities`, `erp_models` or any other AGPL package.\n- **`NoPayload`.** Use the model test set of AGENT.md (Tests): it has no field, `NoPayload()` is valid and frozen, an unknown key raises `pydantic.ValidationError`, and it round-trips.\n- **The errors.** `SEOperationNotSupportedError` is importable from `erp_devops.models.exceptions`. The seven read errors are importable from `erp_devops.service.exceptions`, and every one of them subclasses `SEReadError`.\n\nFollow AGENT.md, Tests: one `Test<Subject>` class per file, test names written as sentences, `pytest.mark.parametrize`, no mocks. Use AGENT.md's typing rules and never write a union with `|`. Do not touch another task's files. If a file you need is held by another task, report it in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Paths are under backend/devops/src/erp_devops (P below). Both bases are abstract (ABC), generic in PEP 695 syntax (no module-level TypeVar), and all five operations are abstract and async.\n\nP/entities/__init__.py (empty package)\nP/entities/base_service.py\nclass BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    logger: Logger   (class-level annotation; each subclass sets self.logger in its own __init__)\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError\n        Logs at ERROR (lazy args: the class name and the operation) and returns the error, whose message names the operation and the class. Callers write: raise self._unsupported(\"update\")\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> ListPage   (ListPage = erp_devops.models.reads.list_page.ListPage)\n\nP/entities/base_repository.py\nclass BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    logger: Logger\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError   (same behaviour as BaseService._unsupported)\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]\n\nP/models/base/__init__.py, P/models/base/no_payload.py\nclass NoPayload(BaseModel)\n    model_config = ConfigDict(extra=\"forbid\", frozen=True); no field.\n    NoPayload() is valid. NoPayload(x=1) raises pydantic.ValidationError.\n\nP/models/exceptions/operation_errors.py, re-exported by P/models/exceptions/__init__.py (sorted __all__)\nclass SEOperationNotSupportedError(Exception)   (raised by an operation an entity does not support; answered 405)\nImport: from erp_devops.models.exceptions import SEOperationNotSupportedError\n\nP/service/exceptions/read_errors.py, re-exported by P/service/exceptions/__init__.py (sorted __all__)\nclass SEReadError(Exception)\nclass SEReadInvalidCursorError(SEReadError)\nclass SEReadInvalidLimitError(SEReadError)\nclass SEReadInvalidViewError(SEReadError)\nclass SEReadNotFoundError(SEReadError)\nclass SEReadSourceNotAnsweringError(SEReadError)\nclass SEReadSourceRefusedError(SEReadError)\nImport: from erp_devops.service.exceptions import SEReadNotFoundError (and the others)\n\nNo module under P/entities, P/models/base or P/models/exceptions imports erp_entities, erp_models or any AGPL package (D388).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/entities backend/devops/tests/models/base backend/devops/tests/models/exceptions backend/devops/tests/service/exceptions -n 2` runs these tests and they fail only because the pinned modules do not exist yet (red first).",
    "interface": "Paths are under backend/devops/src/erp_devops (P below). Both bases are abstract (ABC), generic in PEP 695 syntax (no module-level TypeVar), and all five operations are abstract and async.\n\nP/entities/__init__.py (empty package)\nP/entities/base_service.py\nclass BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    logger: Logger   (class-level annotation; each subclass sets self.logger in its own __init__)\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError\n        Logs at ERROR (lazy args: the class name and the operation) and returns the error, whose message names the operation and the class. Callers write: raise self._unsupported(\"update\")\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> ListPage   (ListPage = erp_devops.models.reads.list_page.ListPage)\n\nP/entities/base_repository.py\nclass BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    logger: Logger\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError   (same behaviour as BaseService._unsupported)\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]\n\nP/models/base/__init__.py, P/models/base/no_payload.py\nclass NoPayload(BaseModel)\n    model_config = ConfigDict(extra=\"forbid\", frozen=True); no field.\n    NoPayload() is valid. NoPayload(x=1) raises pydantic.ValidationError.\n\nP/models/exceptions/operation_errors.py, re-exported by P/models/exceptions/__init__.py (sorted __all__)\nclass SEOperationNotSupportedError(Exception)   (raised by an operation an entity does not support; answered 405)\nImport: from erp_devops.models.exceptions import SEOperationNotSupportedError\n\nP/service/exceptions/read_errors.py, re-exported by P/service/exceptions/__init__.py (sorted __all__)\nclass SEReadError(Exception)\nclass SEReadInvalidCursorError(SEReadError)\nclass SEReadInvalidLimitError(SEReadError)\nclass SEReadInvalidViewError(SEReadError)\nclass SEReadNotFoundError(SEReadError)\nclass SEReadSourceNotAnsweringError(SEReadError)\nclass SEReadSourceRefusedError(SEReadError)\nImport: from erp_devops.service.exceptions import SEReadNotFoundError (and the others)\n\nNo module under P/entities, P/models/base or P/models/exceptions imports erp_entities, erp_models or any AGPL package (D388).",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the new and changed devops models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/triage/test_triage.py",
      "backend/devops/tests/models/triage/test_triage_creation.py",
      "backend/devops/tests/models/reads/test_read_issue.py",
      "backend/devops/tests/models/github/issues/test_github_issue_query.py",
      "backend/devops/tests/models/github/issues/test_github_sub_issue_link.py",
      "backend/devops/tests/models/github/issues/test_github_issue.py",
      "backend/devops/tests/models/intake/test_intake_record_query.py"
    ],
    "brief": "Write the tests, first and red, of the model changes that the per-entity layers need. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) applies: a repository has no public method beyond the five, so the GitHub label search, the sub-issue link and the recently-changed order become models that `list` and `update` take. T1.40 ([roadmap row](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40), [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md)) also says that 'the time left and the target become fields of the triage'. devops keeps its own models (D388, [docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\nWhat to write:\n- Extend the existing `test_triage.py` to cover `target` and `time_left`: their defaults, a valid `TriageTarget` or dict, the refusal of a wrong type with its own exception, and the round trip.\n- Extend `test_read_issue.py` to cover `id` and `html_url`.\n- Write new files with the full model test set of AGENT.md (Tests: defaults, full valid construction, None becomes the default, rejects bad values with the specific exception, rejects unknown keys, round trip) for `TriageCreation`, `GithubIssueQuery`, `GithubSubIssueLink` and `IntakeRecordQuery`.\n- Delete `tests/models/github/issues/test_github_issue.py`: `ReadIssue` replaces `GithubIssue`, and task K19 removes the model itself.\n\nImport exceptions from their package (`erp_devops.models.triage.exceptions`, ...), never from their file. Write one Test class per file and no mocks, and never a union with `|`. Report a blocking file of another task in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): All models: pydantic BaseModel, ConfigDict(extra=\"forbid\", frozen=True). Every field has Field(description=...) and a validate_<field> (mode=\"before\") that raises its own exception. None becomes the default where there is one. A bool is refused where an int is expected. Paths are under backend/devops/src/erp_devops (P).\n\nP/models/triage/triage_creation.py\nclass TriageCreation(BaseModel)\n    TICKET_MIN: ClassVar[int] = 1\n    PRIORITY_MIN: ClassVar[int] = 1\n    ticket: int (required, >= TICKET_MIN)        -> SETriageCreationInvalidTicket\n    severity: Severity = Severity.NORMAL         -> SETriageCreationInvalidSeverity   (Severity from erp_devops.models.triage.enums)\n    priority: int (required, >= PRIORITY_MIN)    -> SETriageCreationInvalidPriority\nExceptions in P/models/triage/exceptions/triage_creation_exceptions.py: SEInvalidTriageCreationException(Exception) first, then the three field exceptions, which subclass it. All are re-exported by erp_devops.models.triage.exceptions.\n\nP/models/triage/triage.py: class Triage keeps every field, validator and aware_date it has, and gains:\n    target: Optional[TriageTarget] = None   (erp_devops.models.config.triage_targets.triage_target.TriageTarget; accepts a TriageTarget or a dict that validates as one)   -> SETriageInvalidTarget\n    time_left: TriageTimeLeft = Field(default_factory=TriageTimeLeft)   (accepts a TriageTimeLeft or a dict; None becomes the default)   -> SETriageInvalidTimeLeft\nSETriageInvalidTarget and SETriageInvalidTimeLeft subclass SEInvalidTriageException. They sit in the triage model's exceptions file and are re-exported by erp_devops.models.triage.exceptions.\n\nP/models/reads/read_issue.py: class ReadIssue keeps number, labels and updated_at, and gains:\n    id: int = 0 (>= 0)              -> SEReadIssueInvalidId\n    html_url: str = \"\" (text, stripped)   -> SEReadIssueInvalidHtmlUrl\nBoth exceptions subclass SEInvalidReadIssueException and are re-exported by erp_devops.models.reads.exceptions.\n\nP/models/github/issues/github_issue_query.py\nclass GithubIssueQuery(BaseModel)\n    label: str (required, stripped, not empty)   -> SEGithubIssueQueryInvalidLabel\nExceptions in P/models/github/exceptions/github_issue_query_exceptions.py: SEInvalidGithubIssueQueryException, SEGithubIssueQueryInvalidLabel.\n\nP/models/github/issues/github_sub_issue_link.py\nclass GithubSubIssueLink(BaseModel)\n    SUB_ISSUE_ID_MIN: ClassVar[int] = 1\n    sub_issue_id: int (required, >= SUB_ISSUE_ID_MIN)   -> SEGithubSubIssueLinkInvalidSubIssueId\nExceptions in P/models/github/exceptions/github_sub_issue_link_exceptions.py: SEInvalidGithubSubIssueLinkException, SEGithubSubIssueLinkInvalidSubIssueId.\nBoth github files are re-exported by erp_devops.models.github.exceptions.\n\nP/models/intake/intake_record_query.py\nclass IntakeRecordQuery(BaseModel)\n    recently_changed_first: bool = False   -> SEIntakeRecordQueryInvalidRecentlyChangedFirst\nExceptions in P/models/intake/exceptions/intake_record_query_exceptions.py: SEInvalidIntakeRecordQueryException, SEIntakeRecordQueryInvalidRecentlyChangedFirst. Re-exported by erp_devops.models.intake.exceptions.\n\nGithubIssue (P/models/github/issues/github_issue.py) is removed at the end of the ticket (task K19), and ReadIssue replaces it.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/models -n 2` fails only on the fields, models and exceptions pinned below that do not exist yet. `test_github_issue.py` is gone.",
    "interface": "All models: pydantic BaseModel, ConfigDict(extra=\"forbid\", frozen=True). Every field has Field(description=...) and a validate_<field> (mode=\"before\") that raises its own exception. None becomes the default where there is one. A bool is refused where an int is expected. Paths are under backend/devops/src/erp_devops (P).\n\nP/models/triage/triage_creation.py\nclass TriageCreation(BaseModel)\n    TICKET_MIN: ClassVar[int] = 1\n    PRIORITY_MIN: ClassVar[int] = 1\n    ticket: int (required, >= TICKET_MIN)        -> SETriageCreationInvalidTicket\n    severity: Severity = Severity.NORMAL         -> SETriageCreationInvalidSeverity   (Severity from erp_devops.models.triage.enums)\n    priority: int (required, >= PRIORITY_MIN)    -> SETriageCreationInvalidPriority\nExceptions in P/models/triage/exceptions/triage_creation_exceptions.py: SEInvalidTriageCreationException(Exception) first, then the three field exceptions, which subclass it. All are re-exported by erp_devops.models.triage.exceptions.\n\nP/models/triage/triage.py: class Triage keeps every field, validator and aware_date it has, and gains:\n    target: Optional[TriageTarget] = None   (erp_devops.models.config.triage_targets.triage_target.TriageTarget; accepts a TriageTarget or a dict that validates as one)   -> SETriageInvalidTarget\n    time_left: TriageTimeLeft = Field(default_factory=TriageTimeLeft)   (accepts a TriageTimeLeft or a dict; None becomes the default)   -> SETriageInvalidTimeLeft\nSETriageInvalidTarget and SETriageInvalidTimeLeft subclass SEInvalidTriageException. They sit in the triage model's exceptions file and are re-exported by erp_devops.models.triage.exceptions.\n\nP/models/reads/read_issue.py: class ReadIssue keeps number, labels and updated_at, and gains:\n    id: int = 0 (>= 0)              -> SEReadIssueInvalidId\n    html_url: str = \"\" (text, stripped)   -> SEReadIssueInvalidHtmlUrl\nBoth exceptions subclass SEInvalidReadIssueException and are re-exported by erp_devops.models.reads.exceptions.\n\nP/models/github/issues/github_issue_query.py\nclass GithubIssueQuery(BaseModel)\n    label: str (required, stripped, not empty)   -> SEGithubIssueQueryInvalidLabel\nExceptions in P/models/github/exceptions/github_issue_query_exceptions.py: SEInvalidGithubIssueQueryException, SEGithubIssueQueryInvalidLabel.\n\nP/models/github/issues/github_sub_issue_link.py\nclass GithubSubIssueLink(BaseModel)\n    SUB_ISSUE_ID_MIN: ClassVar[int] = 1\n    sub_issue_id: int (required, >= SUB_ISSUE_ID_MIN)   -> SEGithubSubIssueLinkInvalidSubIssueId\nExceptions in P/models/github/exceptions/github_sub_issue_link_exceptions.py: SEInvalidGithubSubIssueLinkException, SEGithubSubIssueLinkInvalidSubIssueId.\nBoth github files are re-exported by erp_devops.models.github.exceptions.\n\nP/models/intake/intake_record_query.py\nclass IntakeRecordQuery(BaseModel)\n    recently_changed_first: bool = False   -> SEIntakeRecordQueryInvalidRecentlyChangedFirst\nExceptions in P/models/intake/exceptions/intake_record_query_exceptions.py: SEInvalidIntakeRecordQueryException, SEIntakeRecordQueryInvalidRecentlyChangedFirst. Re-exported by erp_devops.models.intake.exceptions.\n\nGithubIssue (P/models/github/issues/github_issue.py) is removed at the end of the ticket (task K19), and ReadIssue replaces it.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of RequestRepository and ConfigurationRepository",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/request/request_repository/helpers.py",
      "backend/devops/tests/storage/request/request_repository/test_writes.py",
      "backend/devops/tests/storage/request/request_repository/test_reads.py",
      "backend/devops/tests/storage/request/request_repository/test_listing.py",
      "backend/devops/tests/storage/request/request_repository/test_unsupported_operations.py",
      "backend/devops/tests/storage/configuration/test_configuration_repository.py",
      "backend/devops/tests/storage/intake/test_intake_record_repository.py",
      "backend/devops/tests/storage/config/test_config_file_repository.py"
    ],
    "brief": "Write the tests, first and red, of the two repositories of `devops` that keep data on the local disk. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) applies: one `<Entity>Repository` per entity with stored data, on `BaseRepository`, with only the five methods `create`, `read`, `update`, `delete` and `list`. An unsupported operation logs at ERROR and raises `SEOperationNotSupportedError`. `list` returns every matching record in order. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), acceptance criterion 2.\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\n**`RequestRepository`** replaces `IntakeRecordRepository`. Port its tests, and the listing and modified-time tests of `tests/storage/reads/test_intake_record_listing.py` (read that file; task K04 deletes it), to the new class:\n- `create` and `update` write a record atomically, and a write failure raises `SEIntakeRecordUnwritableError`;\n- `read` of an unknown id returns None, and a corrupt file raises `SEIntakeRecordUnreadableError`;\n- `list(IntakeRecordQuery())` returns the records by submission id;\n- `list(IntakeRecordQuery(recently_changed_first=True))` returns the last written first;\n- one parametrised test calls every unsupported operation (`delete`) and expects `SEOperationNotSupportedError`.\n\n**`ConfigurationRepository`** replaces `ConfigFileRepository`. Port its tests to `read(None)`, and add one parametrised test of `create`, `update`, `delete` and `list`, which raise `SEOperationNotSupportedError`.\n\nThen delete the two old test files. Use real temporary folders (`tmp_path`) and no mocks. Async tests need no marker. Never write a union with `|`. Report a blocking file of another task in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. IntakeRecordQuery: erp_devops.models.intake.intake_record_query.IntakeRecordQuery (recently_changed_first: bool = False). Paths are under backend/devops/src/erp_devops (P).\n\nP/storage/request/__init__.py, P/storage/request/request_repository.py\nclass RequestRepository(BaseRepository[IntakeRecord, str, IntakeRecord, IntakeRecord, IntakeRecordQuery])\n    def __init__(self, records_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: IntakeRecord) -> IntakeRecord      Writes the record of payload.submission.submission_id atomically and returns it. SEIntakeRecordUnwritableError when it cannot be written.\n    async def read(self, key: str) -> Optional[IntakeRecord]            The record of a submission id, or None when none is stored. SEIntakeRecordUnreadableError when the file is unreadable or invalid.\n    async def update(self, key: str, change: IntakeRecord) -> IntakeRecord   Replaces the stored record of key with change atomically and returns it. SEIntakeRecordUnwritableError.\n    async def delete(self, key: str) -> None                            SEOperationNotSupportedError\n    async def list(self, query: IntakeRecordQuery) -> List[IntakeRecord]   Every stored record by submission id, or the last written first when query.recently_changed_first. SEIntakeRecordUnreadableError.\n    Files: the same layout in records_dir as IntakeRecordRepository. The blocking file reads and writes run through asyncio.to_thread in private sync helpers.\nExceptions in P/storage/request/exceptions/intake_record_errors.py, re-exported by erp_devops.storage.request.exceptions: SEIntakeRecordStorageError(Exception), SEIntakeRecordUnreadableError(SEIntakeRecordStorageError), SEIntakeRecordUnwritableError(SEIntakeRecordStorageError).\n\nP/storage/configuration/__init__.py, P/storage/configuration/configuration_repository.py\nclass ConfigurationRepository(BaseRepository[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None\n    async def read(self, key: None) -> Optional[Dict[str, JsonValue]]   The YAML mapping of path. SEConfigFileUnreadableError when the file is missing, unreadable or not a mapping, as ConfigFileRepository.read did.\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\nExceptions in P/storage/configuration/exceptions/config_storage_errors.py, re-exported by erp_devops.storage.configuration.exceptions: SEConfigStorageError(Exception), SEConfigFileUnreadableError(SEConfigStorageError).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/storage/request backend/devops/tests/storage/configuration -n 2` fails only because the pinned modules do not exist yet. The two old test files are gone.",
    "interface": "Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. IntakeRecordQuery: erp_devops.models.intake.intake_record_query.IntakeRecordQuery (recently_changed_first: bool = False). Paths are under backend/devops/src/erp_devops (P).\n\nP/storage/request/__init__.py, P/storage/request/request_repository.py\nclass RequestRepository(BaseRepository[IntakeRecord, str, IntakeRecord, IntakeRecord, IntakeRecordQuery])\n    def __init__(self, records_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: IntakeRecord) -> IntakeRecord      Writes the record of payload.submission.submission_id atomically and returns it. SEIntakeRecordUnwritableError when it cannot be written.\n    async def read(self, key: str) -> Optional[IntakeRecord]            The record of a submission id, or None when none is stored. SEIntakeRecordUnreadableError when the file is unreadable or invalid.\n    async def update(self, key: str, change: IntakeRecord) -> IntakeRecord   Replaces the stored record of key with change atomically and returns it. SEIntakeRecordUnwritableError.\n    async def delete(self, key: str) -> None                            SEOperationNotSupportedError\n    async def list(self, query: IntakeRecordQuery) -> List[IntakeRecord]   Every stored record by submission id, or the last written first when query.recently_changed_first. SEIntakeRecordUnreadableError.\n    Files: the same layout in records_dir as IntakeRecordRepository. The blocking file reads and writes run through asyncio.to_thread in private sync helpers.\nExceptions in P/storage/request/exceptions/intake_record_errors.py, re-exported by erp_devops.storage.request.exceptions: SEIntakeRecordStorageError(Exception), SEIntakeRecordUnreadableError(SEIntakeRecordStorageError), SEIntakeRecordUnwritableError(SEIntakeRecordStorageError).\n\nP/storage/configuration/__init__.py, P/storage/configuration/configuration_repository.py\nclass ConfigurationRepository(BaseRepository[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None\n    async def read(self, key: None) -> Optional[Dict[str, JsonValue]]   The YAML mapping of path. SEConfigFileUnreadableError when the file is missing, unreadable or not a mapping, as ConfigFileRepository.read did.\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\nExceptions in P/storage/configuration/exceptions/config_storage_errors.py, re-exported by erp_devops.storage.configuration.exceptions: SEConfigStorageError(Exception), SEConfigFileUnreadableError(SEConfigStorageError).",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of UserTicketRepository and VulnerabilityRepository",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/user_ticket/user_ticket_repository/conftest.py",
      "backend/devops/tests/storage/user_ticket/user_ticket_repository/helpers.py",
      "backend/devops/tests/storage/user_ticket/user_ticket_repository/test_issue_writes.py",
      "backend/devops/tests/storage/user_ticket/user_ticket_repository/test_issue_reads.py",
      "backend/devops/tests/storage/user_ticket/user_ticket_repository/test_installation_tokens.py",
      "backend/devops/tests/storage/user_ticket/user_ticket_repository/test_failures.py",
      "backend/devops/tests/storage/vulnerability/vulnerability_repository/conftest.py",
      "backend/devops/tests/storage/vulnerability/vulnerability_repository/helpers.py",
      "backend/devops/tests/storage/vulnerability/vulnerability_repository/test_advisories.py",
      "backend/devops/tests/storage/vulnerability/vulnerability_repository/test_failures.py",
      "backend/devops/tests/support/stand_in/stand_in_handler.py",
      "backend/devops/tests/support/stand_in/stand_in_state.py",
      "backend/devops/tests/support/stand_in/stand_in_answer.py",
      "backend/devops/tests/storage/github/github_app_client/conftest.py",
      "backend/devops/tests/storage/github/github_app_client/helpers.py",
      "backend/devops/tests/storage/github/github_app_client/test_advisories.py",
      "backend/devops/tests/storage/github/github_app_client/test_failures.py",
      "backend/devops/tests/storage/github/github_app_client/test_installation_tokens.py",
      "backend/devops/tests/storage/github/github_app_client/test_issues.py",
      "backend/devops/tests/storage/secrets/test_secret_file_reader.py",
      "backend/devops/tests/storage/reads/conftest.py",
      "backend/devops/tests/storage/reads/helpers.py",
      "backend/devops/tests/storage/reads/test_github_issue_reads.py",
      "backend/devops/tests/storage/reads/test_intake_record_listing.py"
    ],
    "brief": "Write the tests, first and red, of the two GitHub repositories of `devops`. They replace `GithubAppClient` and `SecretFileReader`: the user tickets entity (issues: features and tickets) and the vulnerabilities entity (private advisories). D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) applies: the five methods only; every helper, including the reading of the App's private key, is a private method, and private methods may repeat across the repositories of one package; an unsupported operation raises `SEOperationNotSupportedError`. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\nPort the tests of `tests/storage/github/github_app_client/`, `tests/storage/secrets/` and `tests/storage/reads/test_github_issue_reads.py` to the new classes. Keep the existing local GitHub stand-in server (`tests/support/stand_in/`).\n\n`UserTicketRepository`:\n- `create(GithubIssueDraft)` returns a `ReadIssue` with `id`, `number` and `html_url`;\n- `read(n)` returns None on a 404;\n- `update(n, GithubSubIssueLink(...))` posts the sub-issue link and returns the parent issue;\n- `list(GithubIssueQuery(label=...))` follows the search pages;\n- the token tests check the JWT and token exchange, and that a missing key file raises `SESecretUnreadableError`;\n- the failure tests cover unreachable, timeout, 5xx and 429 (`SEGithubNotAnsweringError`), and other statuses and invalid answers (`SEGithubRefusedError`);\n- no secret appears in the logs;\n- one parametrised test of `delete`, which raises `SEOperationNotSupportedError`.\n\n`VulnerabilityRepository`:\n- `create(GithubAdvisoryDraft)` returns a `GithubAdvisory`;\n- the failure tests;\n- one parametrised test of `read`, `update`, `delete` and `list`, which raise `SEOperationNotSupportedError`.\n\nYou own `stand_in_handler.py`, `stand_in_state.py` and `stand_in_answer.py`. Change them only as far as the sub-issue answer needs a parent issue body, and keep every answer the other devops tests rely on unchanged.\n\nThen delete the old test files listed in your files: `tests/storage/reads/test_intake_record_listing.py` moves to task K03, which reads it from its own worktree. Use no mocks, never a union with `|`, and one Test class per file. Report a blocking file of another task in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Models: ReadIssue (erp_devops.models.reads.read_issue; number, labels, updated_at, id, html_url), GithubIssueDraft (erp_devops.models.github.issues.github_issue_draft), GithubSubIssueLink (erp_devops.models.github.issues.github_sub_issue_link; sub_issue_id), GithubIssueQuery (erp_devops.models.github.issues.github_issue_query; label), GithubAdvisoryDraft and GithubAdvisory (erp_devops.models.github.advisories.*), GithubAppConfig (erp_devops.models.config.intake.github_app_config). Paths are under backend/devops/src/erp_devops (P).\n\nP/storage/user_ticket/__init__.py, P/storage/user_ticket/user_ticket_repository.py\nclass UserTicketRepository(BaseRepository[ReadIssue, int, GithubIssueDraft, GithubSubIssueLink, GithubIssueQuery])\n    API_VERSION, SEARCH_PAGE_SIZE, SEARCH_PAGE_MAX, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient\n    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: GithubIssueDraft) -> ReadIssue       POST /repos/{owner}/{repo}/issues {title, body, labels}. The answer is read as a ReadIssue with id and html_url.\n    async def read(self, key: int) -> Optional[ReadIssue]                GET /repos/{owner}/{repo}/issues/{key}. None on a 404.\n    async def update(self, key: int, change: GithubSubIssueLink) -> ReadIssue   POST /repos/{owner}/{repo}/issues/{key}/sub_issues {\"sub_issue_id\": change.sub_issue_id}. Returns the parent issue of GitHub's answer.\n    async def delete(self, key: int) -> None                              SEOperationNotSupportedError\n    async def list(self, query: GithubIssueQuery) -> List[ReadIssue]      GET /search/issues for repo:{owner}/{repo} is:issue label:\"{query.label}\", paged as GithubAppClient.list_issues did.\n\nP/storage/vulnerability/__init__.py, P/storage/vulnerability/vulnerability_repository.py\nclass VulnerabilityRepository(BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, NoPayload, NoPayload])\n    API_VERSION, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient\n    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: GithubAdvisoryDraft) -> GithubAdvisory   POST /repos/{owner}/{repo}/security-advisories/reports {summary, description} (BR-F25-12, private)\n    async def read(self, key: str), update(self, key: str, change: NoPayload), delete(self, key: str), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nBoth repositories: each call mints the App JWT from the private key read from secrets_dir / config.private_key_key, exchanges it for an installation token, then calls the API (one httpx.AsyncClient per call, nothing cached or retried). These steps are private methods of each class, with no shared helper class. Never logged: the JWT, the token, the key or a request's text.\nErrors: SEGithubNotAnsweringError (unreachable, timeout, 5xx, 429), SEGithubRefusedError (a missing setting, another non-2xx status, an invalid answer), SESecretUnreadableError (the key file is missing or unreadable).\nExceptions: P/storage/exceptions/github_errors.py (SEGithubError(Exception), SEGithubNotAnsweringError(SEGithubError), SEGithubRefusedError(SEGithubError)) and P/storage/exceptions/secret_errors.py (SESecretError(Exception), SESecretUnreadableError(SESecretError)), re-exported by erp_devops.storage.exceptions (P/storage/exceptions/__init__.py).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/storage/user_ticket backend/devops/tests/storage/vulnerability -n 2` fails only because the pinned modules do not exist yet. The old folders `tests/storage/github/`, `tests/storage/secrets/` and `tests/storage/reads/` hold no test file.",
    "interface": "Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Models: ReadIssue (erp_devops.models.reads.read_issue; number, labels, updated_at, id, html_url), GithubIssueDraft (erp_devops.models.github.issues.github_issue_draft), GithubSubIssueLink (erp_devops.models.github.issues.github_sub_issue_link; sub_issue_id), GithubIssueQuery (erp_devops.models.github.issues.github_issue_query; label), GithubAdvisoryDraft and GithubAdvisory (erp_devops.models.github.advisories.*), GithubAppConfig (erp_devops.models.config.intake.github_app_config). Paths are under backend/devops/src/erp_devops (P).\n\nP/storage/user_ticket/__init__.py, P/storage/user_ticket/user_ticket_repository.py\nclass UserTicketRepository(BaseRepository[ReadIssue, int, GithubIssueDraft, GithubSubIssueLink, GithubIssueQuery])\n    API_VERSION, SEARCH_PAGE_SIZE, SEARCH_PAGE_MAX, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient\n    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: GithubIssueDraft) -> ReadIssue       POST /repos/{owner}/{repo}/issues {title, body, labels}. The answer is read as a ReadIssue with id and html_url.\n    async def read(self, key: int) -> Optional[ReadIssue]                GET /repos/{owner}/{repo}/issues/{key}. None on a 404.\n    async def update(self, key: int, change: GithubSubIssueLink) -> ReadIssue   POST /repos/{owner}/{repo}/issues/{key}/sub_issues {\"sub_issue_id\": change.sub_issue_id}. Returns the parent issue of GitHub's answer.\n    async def delete(self, key: int) -> None                              SEOperationNotSupportedError\n    async def list(self, query: GithubIssueQuery) -> List[ReadIssue]      GET /search/issues for repo:{owner}/{repo} is:issue label:\"{query.label}\", paged as GithubAppClient.list_issues did.\n\nP/storage/vulnerability/__init__.py, P/storage/vulnerability/vulnerability_repository.py\nclass VulnerabilityRepository(BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, NoPayload, NoPayload])\n    API_VERSION, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient\n    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: GithubAdvisoryDraft) -> GithubAdvisory   POST /repos/{owner}/{repo}/security-advisories/reports {summary, description} (BR-F25-12, private)\n    async def read(self, key: str), update(self, key: str, change: NoPayload), delete(self, key: str), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nBoth repositories: each call mints the App JWT from the private key read from secrets_dir / config.private_key_key, exchanges it for an installation token, then calls the API (one httpx.AsyncClient per call, nothing cached or retried). These steps are private methods of each class, with no shared helper class. Never logged: the JWT, the token, the key or a request's text.\nErrors: SEGithubNotAnsweringError (unreachable, timeout, 5xx, 429), SEGithubRefusedError (a missing setting, another non-2xx status, an invalid answer), SESecretUnreadableError (the key file is missing or unreadable).\nExceptions: P/storage/exceptions/github_errors.py (SEGithubError(Exception), SEGithubNotAnsweringError(SEGithubError), SEGithubRefusedError(SEGithubError)) and P/storage/exceptions/secret_errors.py (SESecretError(Exception), SESecretUnreadableError(SESecretError)), re-exported by erp_devops.storage.exceptions (P/storage/exceptions/__init__.py).",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of RequestService",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/request/request_service/conftest.py",
      "backend/devops/tests/service/request/request_service/helpers.py",
      "backend/devops/tests/service/request/request_service/test_reads.py",
      "backend/devops/tests/service/request/request_service/test_unsupported_operations.py",
      "backend/devops/tests/service/request/request_service/creation/conftest.py",
      "backend/devops/tests/service/request/request_service/creation/test_bug_reports.py",
      "backend/devops/tests/service/request/request_service/creation/test_feature_requests.py",
      "backend/devops/tests/service/request/request_service/creation/test_private_routes.py",
      "backend/devops/tests/service/request/request_service/creation/test_failed_sends.py",
      "backend/devops/tests/service/request/request_service/creation/test_sanitising_and_masking.py",
      "backend/devops/tests/service/intake/intake_service/conftest.py",
      "backend/devops/tests/service/intake/intake_service/helpers.py",
      "backend/devops/tests/service/intake/intake_service/test_bug_reports.py",
      "backend/devops/tests/service/intake/intake_service/test_failed_sends.py",
      "backend/devops/tests/service/intake/intake_service/test_feature_requests.py",
      "backend/devops/tests/service/intake/intake_service/test_private_routes.py",
      "backend/devops/tests/service/routing/test_route_selector.py",
      "backend/devops/tests/service/sanitising/test_summary_sanitiser.py",
      "backend/devops/tests/service/screenshots/test_screenshot_masker.py",
      "backend/devops/tests/service/retries/test_call_retrier.py"
    ],
    "brief": "Write the tests, first and red, of `RequestService`, the one service of the requests entity. It merges `IntakeService` (filing a request), `RequestReader`'s list and get, and the helper classes `RouteSelector`, `SummarySanitiser`, `ScreenshotMasker`, `CallRetrier` and `ListPager`, which become its private methods. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), 'One service and one repository per entity') applies. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), roadmap [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\n**Keep every behaviour** the old tests prove (BR-F25-02, BR-F25-12):\n- the record is saved before any GitHub call, and a resend resumes and never files twice;\n- bug and feature routes, private security routes (an advisory, no issue);\n- the text sanitised and the screenshot masked and never sent;\n- retries, then `SEIntakeSendFailedError` and `SEIntakeRefusedError`, and `SEScreenshotUnreadableError`;\n- no personal data in the logs.\n\nNow test them through the public surface only:\n- `create(submission)`, which returns a `RequestItem` (reference, status RECEIVED, private for a security report);\n- `get(reference)` and `list(RequestFilter(...))`, ported from `tests/service/reads/test_request_reader.py` (read it; task K06 deletes it);\n- one parametrised test of `update` and `delete`, which raise `SEOperationNotSupportedError`.\n\nTest the private behaviour of the old helper classes through `create`, and keep the cases of their old tests where they still apply. Use the GitHub stand-in of `tests/support/stand_in/` and real temporary folders, and no mocks. Task K04 owns the stand-in files: report any change you need in `blocked_by`.\n\nThen delete the old test files listed in your files. Each folder holds at most five Python files besides `conftest.py`. Never write a union with `|`. Report a blocking file in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Paths are under backend/devops/src/erp_devops (P).\n\nP/service/request/__init__.py, P/service/request/request_service.py\nclass RequestService(BaseService[RequestItem, str, IntakeSubmission, NoPayload, RequestFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"company\", \"kind\")\n    REFERENCE_PATTERN: ClassVar[re.Pattern[str]] (as RequestReader)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, logger: Optional[Logger] = None) -> None\n        Loads SanitiserCatalog.load(intake.sanitiser_catalog_path) and SecurityTermCatalog.load(intake.security_terms_path). The default repositories are RequestRepository(intake.records_dir), UserTicketRepository(github, intake.secrets_dir) and VulnerabilityRepository(github, intake.secrets_dir).\n    async def create(self, payload: IntakeSubmission) -> RequestItem\n        Files or resumes the submission exactly as IntakeService.submit did: the route, the sanitising, the screenshot masking, retries with intake.retry_base_wait_ms, the record saved (requests.create, then requests.update) before each GitHub call and after each step, and the USER feature (user_tickets.create), the USER ticket (user_tickets.create) and its link (user_tickets.update(feature number, GithubSubIssueLink(sub_issue_id=ticket id))), or the private advisory (vulnerabilities.create). Returns the request as get shows it (status RequestState.RECEIVED).\n        Raises SEIntakeSendFailedError (GitHub not answering after the retries), SEIntakeRefusedError (GitHub refuses) and SEScreenshotUnreadableError (the screenshot cannot be decoded).\n    async def get(self, key: str) -> Optional[RequestItem]   None for an unknown or malformed reference. A security report is private, with no text and no issue (BR-F25-12).\n    async def update(self, key: str, change: NoPayload) -> RequestItem   SEOperationNotSupportedError\n    async def delete(self, key: str) -> None                             SEOperationNotSupportedError\n    async def list(self, query: RequestFilter) -> ListPage   As RequestReader.list_requests(query.cursor, query.limit, query.view, query.filters), reading requests.list(IntakeRecordQuery(recently_changed_first=<view is RECENTLY_CHANGED>)). Raises SEReadInvalidCursorError, SEReadInvalidLimitError and SEReadInvalidViewError (erp_devops.service.exceptions).\n    The route selector, sanitiser, screenshot masker, call retrier and list pager are private methods of this class.\nExceptions: P/service/request/exceptions/intake_errors.py (SEIntakeError(Exception), SEIntakeRefusedError(SEIntakeError), SEIntakeSendFailedError(SEIntakeError)) and P/service/request/exceptions/screenshot_errors.py (SEScreenshotError(Exception), SEScreenshotUnreadableError(SEScreenshotError)), re-exported by erp_devops.service.request.exceptions.\nUses: RequestRepository (erp_devops.storage.request.request_repository), UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository), VulnerabilityRepository (erp_devops.storage.vulnerability.vulnerability_repository), IntakeRecordQuery, GithubIssueDraft, GithubSubIssueLink, GithubAdvisoryDraft, RequestFilter (erp_devops.models.reads.filters.request_filter), RequestItem (erp_devops.models.reads.items.request_item), ListPage (erp_devops.models.reads.list_page).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/service/request -n 2` fails only because the pinned modules do not exist yet. The old folders `tests/service/intake`, `routing`, `sanitising`, `screenshots` and `retries` hold no test file.",
    "interface": "Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Paths are under backend/devops/src/erp_devops (P).\n\nP/service/request/__init__.py, P/service/request/request_service.py\nclass RequestService(BaseService[RequestItem, str, IntakeSubmission, NoPayload, RequestFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"company\", \"kind\")\n    REFERENCE_PATTERN: ClassVar[re.Pattern[str]] (as RequestReader)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, logger: Optional[Logger] = None) -> None\n        Loads SanitiserCatalog.load(intake.sanitiser_catalog_path) and SecurityTermCatalog.load(intake.security_terms_path). The default repositories are RequestRepository(intake.records_dir), UserTicketRepository(github, intake.secrets_dir) and VulnerabilityRepository(github, intake.secrets_dir).\n    async def create(self, payload: IntakeSubmission) -> RequestItem\n        Files or resumes the submission exactly as IntakeService.submit did: the route, the sanitising, the screenshot masking, retries with intake.retry_base_wait_ms, the record saved (requests.create, then requests.update) before each GitHub call and after each step, and the USER feature (user_tickets.create), the USER ticket (user_tickets.create) and its link (user_tickets.update(feature number, GithubSubIssueLink(sub_issue_id=ticket id))), or the private advisory (vulnerabilities.create). Returns the request as get shows it (status RequestState.RECEIVED).\n        Raises SEIntakeSendFailedError (GitHub not answering after the retries), SEIntakeRefusedError (GitHub refuses) and SEScreenshotUnreadableError (the screenshot cannot be decoded).\n    async def get(self, key: str) -> Optional[RequestItem]   None for an unknown or malformed reference. A security report is private, with no text and no issue (BR-F25-12).\n    async def update(self, key: str, change: NoPayload) -> RequestItem   SEOperationNotSupportedError\n    async def delete(self, key: str) -> None                             SEOperationNotSupportedError\n    async def list(self, query: RequestFilter) -> ListPage   As RequestReader.list_requests(query.cursor, query.limit, query.view, query.filters), reading requests.list(IntakeRecordQuery(recently_changed_first=<view is RECENTLY_CHANGED>)). Raises SEReadInvalidCursorError, SEReadInvalidLimitError and SEReadInvalidViewError (erp_devops.service.exceptions).\n    The route selector, sanitiser, screenshot masker, call retrier and list pager are private methods of this class.\nExceptions: P/service/request/exceptions/intake_errors.py (SEIntakeError(Exception), SEIntakeRefusedError(SEIntakeError), SEIntakeSendFailedError(SEIntakeError)) and P/service/request/exceptions/screenshot_errors.py (SEScreenshotError(Exception), SEScreenshotUnreadableError(SEScreenshotError)), re-exported by erp_devops.service.request.exceptions.\nUses: RequestRepository (erp_devops.storage.request.request_repository), UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository), VulnerabilityRepository (erp_devops.storage.vulnerability.vulnerability_repository), IntakeRecordQuery, GithubIssueDraft, GithubSubIssueLink, GithubAdvisoryDraft, RequestFilter (erp_devops.models.reads.filters.request_filter), RequestItem (erp_devops.models.reads.items.request_item), ListPage (erp_devops.models.reads.list_page).",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests of UserTicketService, UserFeatureService and TicketDraftService",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/user_ticket/user_ticket_service/conftest.py",
      "backend/devops/tests/service/user_ticket/user_ticket_service/helpers.py",
      "backend/devops/tests/service/user_ticket/user_ticket_service/test_lists.py",
      "backend/devops/tests/service/user_ticket/user_ticket_service/test_reads.py",
      "backend/devops/tests/service/user_ticket/user_ticket_service/test_unsupported_operations.py",
      "backend/devops/tests/service/user_feature/conftest.py",
      "backend/devops/tests/service/user_feature/test_user_feature_service.py",
      "backend/devops/tests/service/ticket_draft/conftest.py",
      "backend/devops/tests/service/ticket_draft/test_ticket_draft_service.py",
      "backend/devops/tests/service/reads/conftest.py",
      "backend/devops/tests/service/reads/helpers.py",
      "backend/devops/tests/service/reads/test_issue_reader.py",
      "backend/devops/tests/service/reads/test_request_reader.py"
    ],
    "brief": "Write the tests, first and red, of the three read services that replace `IssueReader`, `TicketLabelReader`, `ListPager` and `RequestReader.next_draft`:\n- `UserTicketService` (USER tickets: list and get);\n- `UserFeatureService` (USER features: list);\n- `TicketDraftService` (the draft of the next waiting request: `get(None)`).\n\nD576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) applies: one service per entity on `BaseService`; reads go through the five methods; `get` returns None for the router's 404; a single resource answers `get(None)`; helpers become private methods; an unsupported operation raises `SEOperationNotSupportedError`. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\nPort `tests/service/reads/test_issue_reader.py` (features and tickets lists, views, facets, filters, cursors, the ticket detail with its features and triage, GitHub failures mapped to `SEReadSourceNotAnsweringError` and `SEReadSourceRefusedError`, security reports never read under BR-F25-12) to `UserTicketService` and `UserFeatureService`. Port the `next_draft` cases of `test_request_reader.py` to `TicketDraftService.get(None)`. Each class has one parametrised test of its unsupported operations.\n\nUse the GitHub stand-in of `tests/support/stand_in/`, which task K04 owns (report a change you need in `blocked_by`), and real temporary record folders. No mocks. Then delete the old files of `tests/service/reads/`; task K05 ports the list and get tests of `test_request_reader.py`. Never write a union with `|`. Report a blocking file in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Repositories: UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository; read(int) -> Optional[ReadIssue], list(GithubIssueQuery) -> List[ReadIssue]), RequestRepository (erp_devops.storage.request.request_repository; read(str), list(IntakeRecordQuery) -> List[IntakeRecord]). Paths are under backend/devops/src/erp_devops (P).\n\nP/service/user_ticket/__init__.py, P/service/user_ticket/user_ticket_service.py\nclass UserTicketService(BaseService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n        The defaults are UserTicketRepository(github, intake.secrets_dir) and RequestRepository(intake.records_dir).\n    async def get(self, key: int) -> Optional[UserTicketDetail]   As IssueReader.get_ticket. None when there is no such filed USER ticket.\n    async def list(self, query: IssueFilter) -> ListPage           As IssueReader.list_tickets(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n    The ticket labels (component, state, triage summary) and the list pager are private methods.\n\nP/service/user_feature/__init__.py, P/service/user_feature/user_feature_service.py\nclass UserFeatureService(BaseService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n    async def list(self, query: IssueFilter) -> ListPage   As IssueReader.list_features(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n\nP/service/ticket_draft/__init__.py, P/service/ticket_draft/ticket_draft_service.py\nclass TicketDraftService(BaseService[TicketDraft, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, intake: IntakeConfig, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None   (the default is RequestRepository(intake.records_dir))\n    async def get(self, key: None) -> Optional[TicketDraft]   As RequestReader.next_draft: the draft of the next waiting public request, or None when none waits. Never a security report (BR-F25-12).\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nErrors (erp_devops.service.exceptions): SEReadSourceNotAnsweringError (GitHub not answering), SEReadSourceRefusedError (GitHub refuses or answers invalid data), SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError.\nModels: IssueFilter (erp_devops.models.reads.filters.issue_filter), UserTicketDetail and TicketDraft (erp_devops.models.reads.tickets.*), UserFeatureItem (erp_devops.models.reads.items.user_feature_item), ListPage (erp_devops.models.reads.list_page).",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/service/user_ticket backend/devops/tests/service/user_feature backend/devops/tests/service/ticket_draft -n 2` fails only because the pinned modules do not exist yet. `tests/service/reads/` holds no file.",
    "interface": "Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Repositories: UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository; read(int) -> Optional[ReadIssue], list(GithubIssueQuery) -> List[ReadIssue]), RequestRepository (erp_devops.storage.request.request_repository; read(str), list(IntakeRecordQuery) -> List[IntakeRecord]). Paths are under backend/devops/src/erp_devops (P).\n\nP/service/user_ticket/__init__.py, P/service/user_ticket/user_ticket_service.py\nclass UserTicketService(BaseService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n        The defaults are UserTicketRepository(github, intake.secrets_dir) and RequestRepository(intake.records_dir).\n    async def get(self, key: int) -> Optional[UserTicketDetail]   As IssueReader.get_ticket. None when there is no such filed USER ticket.\n    async def list(self, query: IssueFilter) -> ListPage           As IssueReader.list_tickets(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n    The ticket labels (component, state, triage summary) and the list pager are private methods.\n\nP/service/user_feature/__init__.py, P/service/user_feature/user_feature_service.py\nclass UserFeatureService(BaseService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n    async def list(self, query: IssueFilter) -> ListPage   As IssueReader.list_features(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n\nP/service/ticket_draft/__init__.py, P/service/ticket_draft/ticket_draft_service.py\nclass TicketDraftService(BaseService[TicketDraft, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, intake: IntakeConfig, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None   (the default is RequestRepository(intake.records_dir))\n    async def get(self, key: None) -> Optional[TicketDraft]   As RequestReader.next_draft: the draft of the next waiting public request, or None when none waits. Never a security report (BR-F25-12).\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nErrors (erp_devops.service.exceptions): SEReadSourceNotAnsweringError (GitHub not answering), SEReadSourceRefusedError (GitHub refuses or answers invalid data), SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError.\nModels: IssueFilter (erp_devops.models.reads.filters.issue_filter), UserTicketDetail and TicketDraft (erp_devops.models.reads.tickets.*), UserFeatureItem (erp_devops.models.reads.items.user_feature_item), ListPage (erp_devops.models.reads.list_page).",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests of TriageService, HealthService, ConfigurationService and LogService",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/triage/triage_service/conftest.py",
      "backend/devops/tests/service/triage/triage_service/fixed_clock.py",
      "backend/devops/tests/service/triage/triage_service/test_operations.py",
      "backend/devops/tests/service/triage/triage_service/test_lifecycle.py",
      "backend/devops/tests/service/triage/triage_service/test_lateness.py",
      "backend/devops/tests/service/triage/triage_service/test_ranking.py",
      "backend/devops/tests/service/triage/triage_service/test_targets.py",
      "backend/devops/tests/service/triage/triage_service/test_time_left.py",
      "backend/devops/tests/service/priority/test_triage_prioritiser.py",
      "backend/devops/tests/service/clock/test_clock.py",
      "backend/devops/tests/service/clock/test_system_clock.py",
      "backend/devops/tests/service/clock/fixed_clock.py",
      "backend/devops/tests/service/health/test_health_service.py",
      "backend/devops/tests/service/configuration/test_configuration_service.py",
      "backend/devops/tests/service/config/test_config_service.py",
      "backend/devops/tests/service/log/test_log_service.py",
      "backend/devops/tests/service/logs/test_logging_service.py"
    ],
    "brief": "Write the tests, first and red, of four services.\n\n**Triage.** T1.11's triage takes the per-entity shape. The roadmap row [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40) says: '`triage` becomes `create`, the time left and the target become fields of the triage, and `check`, `acknowledge`, `resolve` and `flag_late` stay named commands'. `TriagePrioritiser.rank` and the `Clock`/`SystemClock` classes become part of `TriageService` (see the interface).\n\n**Health, configuration and logs.** `HealthService.get(None)`, `ConfigurationService.get(None)` (it replaces `ConfigService.load`, on `ConfigurationRepository`), and `LogService` with its named command `configure()` (it replaces `LoggingService`).\n\nD576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) applies. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\nTriage tests, in `tests/service/triage/triage_service/`, with the fixed clock passed as `clock=FixedClock(...).now`:\n- `test_operations.py`: `create` sets the configured target of each severity, `acknowledge_by` and `resolve_by` in hours from now, and `time_left`; plus one parametrised test of `get`, `update`, `delete` and `list`, which raise `SEOperationNotSupportedError`. It replaces `test_targets.py`.\n- `test_lifecycle.py`: `acknowledge` and `resolve`, with `SETriageTransitionError`.\n- `test_lateness.py`: `check` and `flag_late`, with `time_left` recomputed. It absorbs `test_time_left.py`.\n- `test_ranking.py`: `rank`, from `test_triage_prioritiser.py`.\n\nHealth, configuration and log tests: port the existing ones. Each class has one parametrised test of its unsupported operations (all five for `LogService`).\n\nDelete the old files listed in your files that the new ones replace: `test_targets.py`, `test_time_left.py`, `tests/service/priority/`, `tests/service/clock/`, `tests/service/config/` and `tests/service/logs/`. Keep the behaviour of BR-F25-14 as T1.11's tests prove it. Use no mocks and never a union with `|`. Report a blocking file in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Named commands are sync and are declared before the async five. Paths are under backend/devops/src/erp_devops (P).\n\nP/service/triage/triage_service.py\nclass TriageService(BaseService[Triage, int, TriageCreation, NoPayload, NoPayload])\n    def __init__(self, targets: TriageTargetsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n        clock returns the current timezone-aware time. Without one, a private _now() answers datetime.now(timezone.utc).\n    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]   As TriagePrioritiser.rank: lexicographic on companies, users and votes, with the lowest ticket number breaking a tie, giving priorities 1..n.\n    def check(self, triage: Triage) -> Triage   The triage with time_left counted at now, and state LATE when a target that still applies has passed. A resolved or already late triage keeps its stage and state.\n    def flag_late(self, triages: List[Triage]) -> List[Triage]   The late ones, checked, in the order given (one WARNING per late ticket).\n    def acknowledge(self, triage: Triage) -> Triage   SETriageTransitionError unless it is triaged and on time.\n    def resolve(self, triage: Triage) -> Triage       SETriageTransitionError unless it is acknowledged or late, and not resolved.\n    async def create(self, payload: TriageCreation) -> Triage   (was ``triage``) target = the configured TriageTarget of payload.severity; acknowledge_by and resolve_by counted in whole hours from now; resolve_at_next_release from the target; time_left counted at now.\n    async def get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n    time_left by stage: TRIAGED gives both targets' seconds left, ACKNOWLEDGED the resolve target's only, RESOLVED an empty TriageTimeLeft() (as TriageService.time_left did).\n    Models: Triage (fields target: Optional[TriageTarget], time_left: TriageTimeLeft), TriageCreation (ticket, severity, priority), TriageTimeLeft, TriageTargetsConfig, Reach.\nExceptions: erp_devops.service.triage.exceptions: SETriageError, SETriageTransitionError (unchanged).\n\nP/service/health/health_service.py\nclass HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    async def get(self, key: None) -> Optional[ServiceHealth]   ServiceHealth() with status OK, as check() did.\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nP/service/configuration/__init__.py, P/service/configuration/configuration_service.py\nclass ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, repository: Optional[ConfigurationRepository] = None, logger: Optional[Logger] = None) -> None   (the default is ConfigurationRepository(path), from erp_devops.storage.configuration.configuration_repository)\n    async def get(self, key: None) -> Optional[DevopsConfig]   The validated configuration, as ConfigService.load did. SEDevopsConfigInvalidError when the file is unreadable or invalid.\n    async def create, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/configuration/exceptions/devops_config_errors.py (SEDevopsConfigError(Exception), SEDevopsConfigInvalidError(SEDevopsConfigError)), re-exported by erp_devops.service.configuration.exceptions.\n\nP/service/log/__init__.py, P/service/log/log_service.py\nclass LogService(BaseService[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None\n    def configure(self) -> None   A named command, as LoggingService.configure: reads the logging YAML at path and applies it. SELoggingConfigInvalidError.\n    async def create, get, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/log/exceptions/logging_errors.py (SELoggingError(Exception), SELoggingConfigInvalidError(SELoggingError)), re-exported by erp_devops.service.log.exceptions.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed files. `uv run --package devops pytest backend/devops/tests/service/triage backend/devops/tests/service/health backend/devops/tests/service/configuration backend/devops/tests/service/log -n 2` fails only on the pinned classes, fields and methods not built yet. The old priority, clock, config and logs test folders are gone.",
    "interface": "Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Named commands are sync and are declared before the async five. Paths are under backend/devops/src/erp_devops (P).\n\nP/service/triage/triage_service.py\nclass TriageService(BaseService[Triage, int, TriageCreation, NoPayload, NoPayload])\n    def __init__(self, targets: TriageTargetsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n        clock returns the current timezone-aware time. Without one, a private _now() answers datetime.now(timezone.utc).\n    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]   As TriagePrioritiser.rank: lexicographic on companies, users and votes, with the lowest ticket number breaking a tie, giving priorities 1..n.\n    def check(self, triage: Triage) -> Triage   The triage with time_left counted at now, and state LATE when a target that still applies has passed. A resolved or already late triage keeps its stage and state.\n    def flag_late(self, triages: List[Triage]) -> List[Triage]   The late ones, checked, in the order given (one WARNING per late ticket).\n    def acknowledge(self, triage: Triage) -> Triage   SETriageTransitionError unless it is triaged and on time.\n    def resolve(self, triage: Triage) -> Triage       SETriageTransitionError unless it is acknowledged or late, and not resolved.\n    async def create(self, payload: TriageCreation) -> Triage   (was ``triage``) target = the configured TriageTarget of payload.severity; acknowledge_by and resolve_by counted in whole hours from now; resolve_at_next_release from the target; time_left counted at now.\n    async def get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n    time_left by stage: TRIAGED gives both targets' seconds left, ACKNOWLEDGED the resolve target's only, RESOLVED an empty TriageTimeLeft() (as TriageService.time_left did).\n    Models: Triage (fields target: Optional[TriageTarget], time_left: TriageTimeLeft), TriageCreation (ticket, severity, priority), TriageTimeLeft, TriageTargetsConfig, Reach.\nExceptions: erp_devops.service.triage.exceptions: SETriageError, SETriageTransitionError (unchanged).\n\nP/service/health/health_service.py\nclass HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    async def get(self, key: None) -> Optional[ServiceHealth]   ServiceHealth() with status OK, as check() did.\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nP/service/configuration/__init__.py, P/service/configuration/configuration_service.py\nclass ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, repository: Optional[ConfigurationRepository] = None, logger: Optional[Logger] = None) -> None   (the default is ConfigurationRepository(path), from erp_devops.storage.configuration.configuration_repository)\n    async def get(self, key: None) -> Optional[DevopsConfig]   The validated configuration, as ConfigService.load did. SEDevopsConfigInvalidError when the file is unreadable or invalid.\n    async def create, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/configuration/exceptions/devops_config_errors.py (SEDevopsConfigError(Exception), SEDevopsConfigInvalidError(SEDevopsConfigError)), re-exported by erp_devops.service.configuration.exceptions.\n\nP/service/log/__init__.py, P/service/log/log_service.py\nclass LogService(BaseService[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None\n    def configure(self) -> None   A named command, as LoggingService.configure: reads the logging YAML at path and applies it. SELoggingConfigInvalidError.\n    async def create, get, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/log/exceptions/logging_errors.py (SELoggingError(Exception), SELoggingConfigInvalidError(SELoggingError)), re-exported by erp_devops.service.log.exceptions.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests of the devops API layer, its 405 handler and the unchanged OpenAPI document",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/test_app_factory.py",
      "backend/devops/tests/api/test_dependencies.py",
      "backend/devops/tests/api/test_openapi.py",
      "backend/devops/tests/api/openapi_before.json",
      "backend/devops/tests/api/exception_handlers/test_operation_problem_handler.py",
      "backend/devops/tests/api/v1/test_health.py",
      "backend/devops/tests/api/v1/intake/conftest.py",
      "backend/devops/tests/api/v1/intake/helpers.py",
      "backend/devops/tests/api/v1/intake/test_user_features.py",
      "backend/devops/tests/api/v1/intake/requests/conftest.py",
      "backend/devops/tests/api/v1/intake/requests/helpers.py",
      "backend/devops/tests/api/v1/intake/requests/test_requests_reads.py",
      "backend/devops/tests/api/v1/intake/requests/test_requests_submit.py",
      "backend/devops/tests/api/v1/intake/requests/test_requests_submit_failures.py",
      "backend/devops/tests/api/v1/intake/user_tickets/test_user_tickets_lists.py",
      "backend/devops/tests/api/v1/intake/user_tickets/test_user_tickets_reads.py"
    ],
    "brief": "Write the tests, first and red, of the `devops` API layer after the change. T1.40 ([roadmap row](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40), [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), criteria 3 and 4) says: 'the routers call the five methods, the file endpoints become async, and the router maps a request to the receipt POST /v1/intake/requests answers'. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) says that `SEOperationNotSupportedError` is answered 405 by a global problem+json handler, and that `openapi.json` and the front ends do not change. D388 ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)) says that the handler is devops's own copy.\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\n1. **First, before anything else**, write `tests/api/openapi_before.json` from the application as it is when your task starts: `json.dumps(AppFactory(<config of conf/app.yaml>).build().openapi(), indent=2, sort_keys=True)`, in a one-off run that you do not commit as a script. Then write `test_openapi.py`, which builds the new application and asserts that `app.openapi()` equals that snapshot. This snapshot is criterion 4's proof, since devops commits no `openapi.json` and has no Bruno collection.\n2. Write `test_operation_problem_handler.py`: a small FastAPI app with one route that raises `SEOperationNotSupportedError` and the handler registered with `conf/catalogs/error_codes.yaml`. It answers 405 with `application/problem+json`, code `DEVOPS-REQUEST-01` and status 405, and no exception message reaches the body or the logs.\n3. Update `test_app_factory.py` and `test_dependencies.py` to the new `app.state` names and providers, and check that an invalid configuration still raises before the application exists.\n4. Update the HTTP tests of `tests/api/v1/` only where they name an old class, provider or `app.state` attribute. Every status, body and problem they check stays the same. Add a check that every endpoint function is a coroutine function.\n\nUse no mocks (the GitHub stand-in of `tests/support/stand_in/`, which task K04 owns) and never a union with `|`. Report a blocking file in `blocked_by` (TKT-19).\n\nInterface (the tests and the code meet on it): Paths are under backend/devops/src/erp_devops (P).\n\nP/api/dependencies.py (module-level provider functions, as FastAPI's Depends needs and as today)\ndef get_logger(request: Request) -> Logger\ndef get_health_service(request: Request) -> HealthService              (request.app.state.health_service)\ndef get_request_service(request: Request) -> RequestService            (request.app.state.request_service)\ndef get_user_ticket_service(request: Request) -> UserTicketService     (request.app.state.user_ticket_service)\ndef get_user_feature_service(request: Request) -> UserFeatureService   (request.app.state.user_feature_service)\ndef get_ticket_draft_service(request: Request) -> TicketDraftService   (request.app.state.ticket_draft_service)\nThe classes are imported from erp_devops.service.health.health_service, erp_devops.service.request.request_service, erp_devops.service.user_ticket.user_ticket_service, erp_devops.service.user_feature.user_feature_service and erp_devops.service.ticket_draft.ticket_draft_service.\n\nP/api/exception_handlers/operation_problem_handler.py\nclass OperationProblemHandler(ReadProblemHandler)\n    ANSWERS: ClassVar[Dict[type, Tuple[str, int]]] = {**ReadProblemHandler.ANSWERS, SEOperationNotSupportedError: (ProblemHandler.REQUEST_CODE, 405)}\n    It inherits its constructor and register: OperationProblemHandler(catalog_path: Path, logger: Optional[Logger] = None).register(app: FastAPI) -> None\n    An SEOperationNotSupportedError (erp_devops.models.exceptions) raised by an endpoint answers 405, media type application/problem+json, with a body whose code is DEVOPS-REQUEST-01 and whose status is 405.\n\nP/api/app_factory.py\nclass AppFactory\n    create() -> FastAPI, a classmethod with no argument: LogService(Path(cls.LOGGER_PATH)).configure(); then the DevopsConfig of ConfigurationService(Path(cls.CONFIG_PATH), logger=logger).get(None), awaited on its own event loop in a worker thread by a private classmethod (uvicorn calls the factory inside its running loop); then AppFactory(config, logger).build(). An invalid configuration still raises SEDevopsConfigInvalidError before the application exists.\n    build() -> FastAPI puts on app.state: logger, health_service (HealthService(logger)), request_service (RequestService(intake, github, logger=logger)), user_ticket_service (UserTicketService(intake, github, logger=logger)), user_feature_service (UserFeatureService(intake, github, logger=logger)) and ticket_draft_service (TicketDraftService(intake, logger=logger)). It registers OperationProblemHandler(<catalogue folder>/error_codes.yaml) in place of ReadProblemHandler, and includes the same four routers.\n\nRouters: every endpoint is an ``async def``. Paths, function names, status codes, response models, tags and the docstring text before ``\\f`` are unchanged, so app.openapi() is unchanged.\n    POST /v1/intake/requests              submit(submission: IntakeSubmission, service: RequestService, logger) -> IntakeReceipt: item = await service.create(submission); return IntakeReceipt(reference=item.reference, status=item.status)\n    GET  /v1/intake/requests              list_requests(request: RequestFilter, service: RequestService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/requests/{reference}  get_request(reference: str, service: RequestService, logger) -> RequestItem: await service.get(reference); None raises SEReadNotFoundError (404)\n    GET  /v1/intake/user-features         list_user_features(request: IssueFilter, service: UserFeatureService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/user-tickets          list_user_tickets(request: IssueFilter, service: UserTicketService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/user-tickets/draft    get_draft(service: TicketDraftService, logger) -> TicketDraft: await service.get(None); None raises SEReadNotFoundError (404)\n    GET  /v1/intake/user-tickets/{issue}  get_user_ticket(issue: int >= 1, service: UserTicketService, logger) -> UserTicketDetail: await service.get(issue); None raises SEReadNotFoundError (404)\n    GET  /v1/health                       health(service: HealthService) -> ServiceHealth: await service.get(None)\nSEReadNotFoundError comes from erp_devops.service.exceptions. ProblemHandler.ANSWERS keys come from erp_devops.service.request.exceptions (SEIntakeSendFailedError 503, SEIntakeRefusedError 502, SEScreenshotUnreadableError 422) and ReadProblemHandler.ANSWERS keys from erp_devops.service.exceptions, with the same codes and statuses as today.",
    "done_when": "`uv run ruff check` and `uv run ruff format --check` pass on the listed Python files. `openapi_before.json` holds the OpenAPI document of the application before the change. `uv run --package devops pytest backend/devops/tests/api -n 2` fails only on the pinned providers, the `app.state` names, the handler and the async endpoints not built yet.",
    "interface": "Paths are under backend/devops/src/erp_devops (P).\n\nP/api/dependencies.py (module-level provider functions, as FastAPI's Depends needs and as today)\ndef get_logger(request: Request) -> Logger\ndef get_health_service(request: Request) -> HealthService              (request.app.state.health_service)\ndef get_request_service(request: Request) -> RequestService            (request.app.state.request_service)\ndef get_user_ticket_service(request: Request) -> UserTicketService     (request.app.state.user_ticket_service)\ndef get_user_feature_service(request: Request) -> UserFeatureService   (request.app.state.user_feature_service)\ndef get_ticket_draft_service(request: Request) -> TicketDraftService   (request.app.state.ticket_draft_service)\nThe classes are imported from erp_devops.service.health.health_service, erp_devops.service.request.request_service, erp_devops.service.user_ticket.user_ticket_service, erp_devops.service.user_feature.user_feature_service and erp_devops.service.ticket_draft.ticket_draft_service.\n\nP/api/exception_handlers/operation_problem_handler.py\nclass OperationProblemHandler(ReadProblemHandler)\n    ANSWERS: ClassVar[Dict[type, Tuple[str, int]]] = {**ReadProblemHandler.ANSWERS, SEOperationNotSupportedError: (ProblemHandler.REQUEST_CODE, 405)}\n    It inherits its constructor and register: OperationProblemHandler(catalog_path: Path, logger: Optional[Logger] = None).register(app: FastAPI) -> None\n    An SEOperationNotSupportedError (erp_devops.models.exceptions) raised by an endpoint answers 405, media type application/problem+json, with a body whose code is DEVOPS-REQUEST-01 and whose status is 405.\n\nP/api/app_factory.py\nclass AppFactory\n    create() -> FastAPI, a classmethod with no argument: LogService(Path(cls.LOGGER_PATH)).configure(); then the DevopsConfig of ConfigurationService(Path(cls.CONFIG_PATH), logger=logger).get(None), awaited on its own event loop in a worker thread by a private classmethod (uvicorn calls the factory inside its running loop); then AppFactory(config, logger).build(). An invalid configuration still raises SEDevopsConfigInvalidError before the application exists.\n    build() -> FastAPI puts on app.state: logger, health_service (HealthService(logger)), request_service (RequestService(intake, github, logger=logger)), user_ticket_service (UserTicketService(intake, github, logger=logger)), user_feature_service (UserFeatureService(intake, github, logger=logger)) and ticket_draft_service (TicketDraftService(intake, logger=logger)). It registers OperationProblemHandler(<catalogue folder>/error_codes.yaml) in place of ReadProblemHandler, and includes the same four routers.\n\nRouters: every endpoint is an ``async def``. Paths, function names, status codes, response models, tags and the docstring text before ``\\f`` are unchanged, so app.openapi() is unchanged.\n    POST /v1/intake/requests              submit(submission: IntakeSubmission, service: RequestService, logger) -> IntakeReceipt: item = await service.create(submission); return IntakeReceipt(reference=item.reference, status=item.status)\n    GET  /v1/intake/requests              list_requests(request: RequestFilter, service: RequestService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/requests/{reference}  get_request(reference: str, service: RequestService, logger) -> RequestItem: await service.get(reference); None raises SEReadNotFoundError (404)\n    GET  /v1/intake/user-features         list_user_features(request: IssueFilter, service: UserFeatureService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/user-tickets          list_user_tickets(request: IssueFilter, service: UserTicketService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/user-tickets/draft    get_draft(service: TicketDraftService, logger) -> TicketDraft: await service.get(None); None raises SEReadNotFoundError (404)\n    GET  /v1/intake/user-tickets/{issue}  get_user_ticket(issue: int >= 1, service: UserTicketService, logger) -> UserTicketDetail: await service.get(issue); None raises SEReadNotFoundError (404)\n    GET  /v1/health                       health(service: HealthService) -> ServiceHealth: await service.get(None)\nSEReadNotFoundError comes from erp_devops.service.exceptions. ProblemHandler.ANSWERS keys come from erp_devops.service.request.exceptions (SEIntakeSendFailedError 503, SEIntakeRefusedError 502, SEScreenshotUnreadableError 422) and ReadProblemHandler.ANSWERS keys from erp_devops.service.exceptions, with the same codes and statuses as today.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "devops's own bases, NoPayload, SEOperationNotSupportedError and the shared read errors",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/src/erp_devops/entities/__init__.py",
      "backend/devops/src/erp_devops/entities/base_service.py",
      "backend/devops/src/erp_devops/entities/base_repository.py",
      "backend/devops/src/erp_devops/models/base/__init__.py",
      "backend/devops/src/erp_devops/models/base/no_payload.py",
      "backend/devops/src/erp_devops/models/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/exceptions/operation_errors.py",
      "backend/devops/src/erp_devops/service/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/exceptions/read_errors.py",
      "backend/devops/src/erp_devops/entities/entity_operations.py",
      "backend/devops/tests/entities/test_entity_operations.py"
    ],
    "brief": "Write the `devops` service's own copies of the two abstract generic bases, of `NoPayload` and of `SEOperationNotSupportedError`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), 'One abstract generic base per layer' and 'The closed devops service'). Write them separately, bound on `pydantic.BaseModel` and the standard library, never copied from or importing `erp_entities` or `erp_models`, because the closed service may not link or copy AGPL code (D388, [docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Also write the read error family that several entities share, in `service/exceptions/read_errors.py`. These are new classes that mirror `service/reads/exceptions/`, which stays until task K19 removes it, so the old code keeps importing. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\nFollow AGENT.md and CLAUDE.md:\n- one class per file, except the grouped exceptions file of T1.38's shape;\n- the banners, with sync methods before async ones;\n- Google docstrings with `Attributes:` and `Notes:`;\n- the `exception-and-log-messages` skill for each raise and log;\n- no `|` union;\n- PEP 695 generics with no module-level `TypeVar`.\n\nIn `Notes:`, state that these are devops's own copies and why (D388). If the T1.39 layer rules of `tests/conventions/` look for the closed service's copies somewhere else, report it in `blocked_by` instead of editing `tests/conventions/` (TKT-19).\n\nInterface (the tests and the code meet on it): Paths are under backend/devops/src/erp_devops (P below). Both bases are abstract (ABC), generic in PEP 695 syntax (no module-level TypeVar), and all five operations are abstract and async.\n\nP/entities/__init__.py (empty package)\nP/entities/base_service.py\nclass BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    logger: Logger   (class-level annotation; each subclass sets self.logger in its own __init__)\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError\n        Logs at ERROR (lazy args: the class name and the operation) and returns the error, whose message names the operation and the class. Callers write: raise self._unsupported(\"update\")\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> ListPage   (ListPage = erp_devops.models.reads.list_page.ListPage)\n\nP/entities/base_repository.py\nclass BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    logger: Logger\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError   (same behaviour as BaseService._unsupported)\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]\n\nP/models/base/__init__.py, P/models/base/no_payload.py\nclass NoPayload(BaseModel)\n    model_config = ConfigDict(extra=\"forbid\", frozen=True); no field.\n    NoPayload() is valid. NoPayload(x=1) raises pydantic.ValidationError.\n\nP/models/exceptions/operation_errors.py, re-exported by P/models/exceptions/__init__.py (sorted __all__)\nclass SEOperationNotSupportedError(Exception)   (raised by an operation an entity does not support; answered 405)\nImport: from erp_devops.models.exceptions import SEOperationNotSupportedError\n\nP/service/exceptions/read_errors.py, re-exported by P/service/exceptions/__init__.py (sorted __all__)\nclass SEReadError(Exception)\nclass SEReadInvalidCursorError(SEReadError)\nclass SEReadInvalidLimitError(SEReadError)\nclass SEReadInvalidViewError(SEReadError)\nclass SEReadNotFoundError(SEReadError)\nclass SEReadSourceNotAnsweringError(SEReadError)\nclass SEReadSourceRefusedError(SEReadError)\nImport: from erp_devops.service.exceptions import SEReadNotFoundError (and the others)\n\nNo module under P/entities, P/models/base or P/models/exceptions imports erp_entities, erp_models or any AGPL package (D388).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/entities backend/devops/tests/models/base backend/devops/tests/models/exceptions backend/devops/tests/service/exceptions -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them. `uv run --package devops pytest backend/devops/tests/boundary -n 2` passes.",
    "interface": "Paths are under backend/devops/src/erp_devops (P below). Both bases are abstract (ABC), generic in PEP 695 syntax (no module-level TypeVar), and all five operations are abstract and async.\n\nP/entities/__init__.py (empty package)\nP/entities/base_service.py\nclass BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    logger: Logger   (class-level annotation; each subclass sets self.logger in its own __init__)\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError\n        Logs at ERROR (lazy args: the class name and the operation) and returns the error, whose message names the operation and the class. Callers write: raise self._unsupported(\"update\")\n    @abstractmethod async def create(self, payload: CreateT) -> ResourceT\n    @abstractmethod async def get(self, key: KeyT) -> Optional[ResourceT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> ResourceT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> ListPage   (ListPage = erp_devops.models.reads.list_page.ListPage)\n\nP/entities/base_repository.py\nclass BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT](ABC)\n    logger: Logger\n    def _unsupported(self, operation: str) -> SEOperationNotSupportedError   (same behaviour as BaseService._unsupported)\n    @abstractmethod async def create(self, payload: CreateT) -> RecordT\n    @abstractmethod async def read(self, key: KeyT) -> Optional[RecordT]\n    @abstractmethod async def update(self, key: KeyT, change: ChangeT) -> RecordT\n    @abstractmethod async def delete(self, key: KeyT) -> None\n    @abstractmethod async def list(self, query: QueryT) -> List[RecordT]\n\nP/models/base/__init__.py, P/models/base/no_payload.py\nclass NoPayload(BaseModel)\n    model_config = ConfigDict(extra=\"forbid\", frozen=True); no field.\n    NoPayload() is valid. NoPayload(x=1) raises pydantic.ValidationError.\n\nP/models/exceptions/operation_errors.py, re-exported by P/models/exceptions/__init__.py (sorted __all__)\nclass SEOperationNotSupportedError(Exception)   (raised by an operation an entity does not support; answered 405)\nImport: from erp_devops.models.exceptions import SEOperationNotSupportedError\n\nP/service/exceptions/read_errors.py, re-exported by P/service/exceptions/__init__.py (sorted __all__)\nclass SEReadError(Exception)\nclass SEReadInvalidCursorError(SEReadError)\nclass SEReadInvalidLimitError(SEReadError)\nclass SEReadInvalidViewError(SEReadError)\nclass SEReadNotFoundError(SEReadError)\nclass SEReadSourceNotAnsweringError(SEReadError)\nclass SEReadSourceRefusedError(SEReadError)\nImport: from erp_devops.service.exceptions import SEReadNotFoundError (and the others)\n\nNo module under P/entities, P/models/base or P/models/exceptions imports erp_entities, erp_models or any AGPL package (D388).",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "The devops models the new layers carry",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/triage/triage.py",
      "backend/devops/src/erp_devops/models/triage/triage_creation.py",
      "backend/devops/src/erp_devops/models/triage/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/triage/exceptions/triage_exceptions.py",
      "backend/devops/src/erp_devops/models/triage/exceptions/triage_creation_exceptions.py",
      "backend/devops/src/erp_devops/models/reads/read_issue.py",
      "backend/devops/src/erp_devops/models/reads/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/reads/exceptions/read_issue_exceptions.py",
      "backend/devops/src/erp_devops/models/github/issues/github_issue_query.py",
      "backend/devops/src/erp_devops/models/github/issues/github_sub_issue_link.py",
      "backend/devops/src/erp_devops/models/github/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/github/exceptions/github_issue_query_exceptions.py",
      "backend/devops/src/erp_devops/models/github/exceptions/github_sub_issue_link_exceptions.py",
      "backend/devops/src/erp_devops/models/intake/intake_record_query.py",
      "backend/devops/src/erp_devops/models/intake/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/intake/exceptions/intake_record_query_exceptions.py"
    ],
    "brief": "Build the model changes that the per-entity services and repositories need, in devops's own `models/` package (D388, [docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md); D576, [docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), 'The closed devops service'):\n- `Triage` gains `target` and `time_left`, since the roadmap row [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40) says 'the time left and the target become fields of the triage';\n- `TriageCreation` is what `TriageService.create` takes;\n- `ReadIssue` gains `id` and `html_url`, so that it can be the record of `UserTicketRepository`;\n- `GithubIssueQuery`, `GithubSubIssueLink` and `IntakeRecordQuery` are new, because a repository has no public method but the five.\n\nTicket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it. Put the new exceptions in the grouped files T1.38's shape uses (`exceptions/<model>_exceptions.py`, its base first) and re-export them in each `exceptions/__init__.py` with a sorted `__all__`. If T1.38 named the triage or read-issue exceptions file differently, extend the file T1.38 wrote and report its name.\n\nFollow AGENT.md, Pydantic models: a `Field(description=...)` on every field, a `validate_<field>` with `mode=\"before\"` raising its own exception, field error messages that read `Invalid <field>: {value!r}.` then `Must be ...`, no `|`, and no logging in models.\n\nDo not remove `GithubIssue` yet: the old `GithubAppClient` and `IntakeService` still use it until task K19.\n\nInterface (the tests and the code meet on it): All models: pydantic BaseModel, ConfigDict(extra=\"forbid\", frozen=True). Every field has Field(description=...) and a validate_<field> (mode=\"before\") that raises its own exception. None becomes the default where there is one. A bool is refused where an int is expected. Paths are under backend/devops/src/erp_devops (P).\n\nP/models/triage/triage_creation.py\nclass TriageCreation(BaseModel)\n    TICKET_MIN: ClassVar[int] = 1\n    PRIORITY_MIN: ClassVar[int] = 1\n    ticket: int (required, >= TICKET_MIN)        -> SETriageCreationInvalidTicket\n    severity: Severity = Severity.NORMAL         -> SETriageCreationInvalidSeverity   (Severity from erp_devops.models.triage.enums)\n    priority: int (required, >= PRIORITY_MIN)    -> SETriageCreationInvalidPriority\nExceptions in P/models/triage/exceptions/triage_creation_exceptions.py: SEInvalidTriageCreationException(Exception) first, then the three field exceptions, which subclass it. All are re-exported by erp_devops.models.triage.exceptions.\n\nP/models/triage/triage.py: class Triage keeps every field, validator and aware_date it has, and gains:\n    target: Optional[TriageTarget] = None   (erp_devops.models.config.triage_targets.triage_target.TriageTarget; accepts a TriageTarget or a dict that validates as one)   -> SETriageInvalidTarget\n    time_left: TriageTimeLeft = Field(default_factory=TriageTimeLeft)   (accepts a TriageTimeLeft or a dict; None becomes the default)   -> SETriageInvalidTimeLeft\nSETriageInvalidTarget and SETriageInvalidTimeLeft subclass SEInvalidTriageException. They sit in the triage model's exceptions file and are re-exported by erp_devops.models.triage.exceptions.\n\nP/models/reads/read_issue.py: class ReadIssue keeps number, labels and updated_at, and gains:\n    id: int = 0 (>= 0)              -> SEReadIssueInvalidId\n    html_url: str = \"\" (text, stripped)   -> SEReadIssueInvalidHtmlUrl\nBoth exceptions subclass SEInvalidReadIssueException and are re-exported by erp_devops.models.reads.exceptions.\n\nP/models/github/issues/github_issue_query.py\nclass GithubIssueQuery(BaseModel)\n    label: str (required, stripped, not empty)   -> SEGithubIssueQueryInvalidLabel\nExceptions in P/models/github/exceptions/github_issue_query_exceptions.py: SEInvalidGithubIssueQueryException, SEGithubIssueQueryInvalidLabel.\n\nP/models/github/issues/github_sub_issue_link.py\nclass GithubSubIssueLink(BaseModel)\n    SUB_ISSUE_ID_MIN: ClassVar[int] = 1\n    sub_issue_id: int (required, >= SUB_ISSUE_ID_MIN)   -> SEGithubSubIssueLinkInvalidSubIssueId\nExceptions in P/models/github/exceptions/github_sub_issue_link_exceptions.py: SEInvalidGithubSubIssueLinkException, SEGithubSubIssueLinkInvalidSubIssueId.\nBoth github files are re-exported by erp_devops.models.github.exceptions.\n\nP/models/intake/intake_record_query.py\nclass IntakeRecordQuery(BaseModel)\n    recently_changed_first: bool = False   -> SEIntakeRecordQueryInvalidRecentlyChangedFirst\nExceptions in P/models/intake/exceptions/intake_record_query_exceptions.py: SEInvalidIntakeRecordQueryException, SEIntakeRecordQueryInvalidRecentlyChangedFirst. Re-exported by erp_devops.models.intake.exceptions.\n\nGithubIssue (P/models/github/issues/github_issue.py) is removed at the end of the ticket (task K19), and ReadIssue replaces it.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them.",
    "interface": "All models: pydantic BaseModel, ConfigDict(extra=\"forbid\", frozen=True). Every field has Field(description=...) and a validate_<field> (mode=\"before\") that raises its own exception. None becomes the default where there is one. A bool is refused where an int is expected. Paths are under backend/devops/src/erp_devops (P).\n\nP/models/triage/triage_creation.py\nclass TriageCreation(BaseModel)\n    TICKET_MIN: ClassVar[int] = 1\n    PRIORITY_MIN: ClassVar[int] = 1\n    ticket: int (required, >= TICKET_MIN)        -> SETriageCreationInvalidTicket\n    severity: Severity = Severity.NORMAL         -> SETriageCreationInvalidSeverity   (Severity from erp_devops.models.triage.enums)\n    priority: int (required, >= PRIORITY_MIN)    -> SETriageCreationInvalidPriority\nExceptions in P/models/triage/exceptions/triage_creation_exceptions.py: SEInvalidTriageCreationException(Exception) first, then the three field exceptions, which subclass it. All are re-exported by erp_devops.models.triage.exceptions.\n\nP/models/triage/triage.py: class Triage keeps every field, validator and aware_date it has, and gains:\n    target: Optional[TriageTarget] = None   (erp_devops.models.config.triage_targets.triage_target.TriageTarget; accepts a TriageTarget or a dict that validates as one)   -> SETriageInvalidTarget\n    time_left: TriageTimeLeft = Field(default_factory=TriageTimeLeft)   (accepts a TriageTimeLeft or a dict; None becomes the default)   -> SETriageInvalidTimeLeft\nSETriageInvalidTarget and SETriageInvalidTimeLeft subclass SEInvalidTriageException. They sit in the triage model's exceptions file and are re-exported by erp_devops.models.triage.exceptions.\n\nP/models/reads/read_issue.py: class ReadIssue keeps number, labels and updated_at, and gains:\n    id: int = 0 (>= 0)              -> SEReadIssueInvalidId\n    html_url: str = \"\" (text, stripped)   -> SEReadIssueInvalidHtmlUrl\nBoth exceptions subclass SEInvalidReadIssueException and are re-exported by erp_devops.models.reads.exceptions.\n\nP/models/github/issues/github_issue_query.py\nclass GithubIssueQuery(BaseModel)\n    label: str (required, stripped, not empty)   -> SEGithubIssueQueryInvalidLabel\nExceptions in P/models/github/exceptions/github_issue_query_exceptions.py: SEInvalidGithubIssueQueryException, SEGithubIssueQueryInvalidLabel.\n\nP/models/github/issues/github_sub_issue_link.py\nclass GithubSubIssueLink(BaseModel)\n    SUB_ISSUE_ID_MIN: ClassVar[int] = 1\n    sub_issue_id: int (required, >= SUB_ISSUE_ID_MIN)   -> SEGithubSubIssueLinkInvalidSubIssueId\nExceptions in P/models/github/exceptions/github_sub_issue_link_exceptions.py: SEInvalidGithubSubIssueLinkException, SEGithubSubIssueLinkInvalidSubIssueId.\nBoth github files are re-exported by erp_devops.models.github.exceptions.\n\nP/models/intake/intake_record_query.py\nclass IntakeRecordQuery(BaseModel)\n    recently_changed_first: bool = False   -> SEIntakeRecordQueryInvalidRecentlyChangedFirst\nExceptions in P/models/intake/exceptions/intake_record_query_exceptions.py: SEInvalidIntakeRecordQueryException, SEIntakeRecordQueryInvalidRecentlyChangedFirst. Re-exported by erp_devops.models.intake.exceptions.\n\nGithubIssue (P/models/github/issues/github_issue.py) is removed at the end of the ticket (task K19), and ReadIssue replaces it.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "RequestRepository and ConfigurationRepository",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K09",
      "K10"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request/__init__.py",
      "backend/devops/src/erp_devops/storage/request/request_repository.py",
      "backend/devops/src/erp_devops/storage/request/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/request/exceptions/intake_record_errors.py",
      "backend/devops/src/erp_devops/storage/configuration/__init__.py",
      "backend/devops/src/erp_devops/storage/configuration/configuration_repository.py",
      "backend/devops/src/erp_devops/storage/configuration/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/configuration/exceptions/config_storage_errors.py"
    ],
    "brief": "Build the two local-disk repositories of `devops` on its own `BaseRepository`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): one `storage/<entity>/<entity>_repository.py` per entity with stored data, only the five methods, an unsupported one raising through `self._unsupported(...)`, and `list` returning every matching record in order. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)): import nothing AGPL. Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\n**`RequestRepository`** takes over `IntakeRecordRepository` (`storage/intake/`). Keep:\n- its atomic writes and its file layout, so that existing records still read;\n- its log lines, which never hold a request's text;\n- its exceptions, as new classes in `storage/request/exceptions/intake_record_errors.py`.\n\n`modified_at` becomes the private order of `list(IntakeRecordQuery(recently_changed_first=True))`. Run the blocking file I/O through `asyncio.to_thread` in private sync helpers, declared before the async methods.\n\n**`ConfigurationRepository`** takes over `ConfigFileRepository` (`storage/config/`).\n\nLeave the old `storage/intake/` and `storage/config/` in place: the old services import them until task K19 removes them. Follow AGENT.md and CLAUDE.md: banners, async after sync, Google docstrings with `Notes:`, the logging rules (logger last in the constructor, lazy arguments, ERROR before raising), the `exception-and-log-messages` skill, and no `|`.\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. IntakeRecordQuery: erp_devops.models.intake.intake_record_query.IntakeRecordQuery (recently_changed_first: bool = False). Paths are under backend/devops/src/erp_devops (P).\n\nP/storage/request/__init__.py, P/storage/request/request_repository.py\nclass RequestRepository(BaseRepository[IntakeRecord, str, IntakeRecord, IntakeRecord, IntakeRecordQuery])\n    def __init__(self, records_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: IntakeRecord) -> IntakeRecord      Writes the record of payload.submission.submission_id atomically and returns it. SEIntakeRecordUnwritableError when it cannot be written.\n    async def read(self, key: str) -> Optional[IntakeRecord]            The record of a submission id, or None when none is stored. SEIntakeRecordUnreadableError when the file is unreadable or invalid.\n    async def update(self, key: str, change: IntakeRecord) -> IntakeRecord   Replaces the stored record of key with change atomically and returns it. SEIntakeRecordUnwritableError.\n    async def delete(self, key: str) -> None                            SEOperationNotSupportedError\n    async def list(self, query: IntakeRecordQuery) -> List[IntakeRecord]   Every stored record by submission id, or the last written first when query.recently_changed_first. SEIntakeRecordUnreadableError.\n    Files: the same layout in records_dir as IntakeRecordRepository. The blocking file reads and writes run through asyncio.to_thread in private sync helpers.\nExceptions in P/storage/request/exceptions/intake_record_errors.py, re-exported by erp_devops.storage.request.exceptions: SEIntakeRecordStorageError(Exception), SEIntakeRecordUnreadableError(SEIntakeRecordStorageError), SEIntakeRecordUnwritableError(SEIntakeRecordStorageError).\n\nP/storage/configuration/__init__.py, P/storage/configuration/configuration_repository.py\nclass ConfigurationRepository(BaseRepository[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None\n    async def read(self, key: None) -> Optional[Dict[str, JsonValue]]   The YAML mapping of path. SEConfigFileUnreadableError when the file is missing, unreadable or not a mapping, as ConfigFileRepository.read did.\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\nExceptions in P/storage/configuration/exceptions/config_storage_errors.py, re-exported by erp_devops.storage.configuration.exceptions: SEConfigStorageError(Exception), SEConfigFileUnreadableError(SEConfigStorageError).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/request backend/devops/tests/storage/configuration -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them.",
    "interface": "Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. IntakeRecordQuery: erp_devops.models.intake.intake_record_query.IntakeRecordQuery (recently_changed_first: bool = False). Paths are under backend/devops/src/erp_devops (P).\n\nP/storage/request/__init__.py, P/storage/request/request_repository.py\nclass RequestRepository(BaseRepository[IntakeRecord, str, IntakeRecord, IntakeRecord, IntakeRecordQuery])\n    def __init__(self, records_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: IntakeRecord) -> IntakeRecord      Writes the record of payload.submission.submission_id atomically and returns it. SEIntakeRecordUnwritableError when it cannot be written.\n    async def read(self, key: str) -> Optional[IntakeRecord]            The record of a submission id, or None when none is stored. SEIntakeRecordUnreadableError when the file is unreadable or invalid.\n    async def update(self, key: str, change: IntakeRecord) -> IntakeRecord   Replaces the stored record of key with change atomically and returns it. SEIntakeRecordUnwritableError.\n    async def delete(self, key: str) -> None                            SEOperationNotSupportedError\n    async def list(self, query: IntakeRecordQuery) -> List[IntakeRecord]   Every stored record by submission id, or the last written first when query.recently_changed_first. SEIntakeRecordUnreadableError.\n    Files: the same layout in records_dir as IntakeRecordRepository. The blocking file reads and writes run through asyncio.to_thread in private sync helpers.\nExceptions in P/storage/request/exceptions/intake_record_errors.py, re-exported by erp_devops.storage.request.exceptions: SEIntakeRecordStorageError(Exception), SEIntakeRecordUnreadableError(SEIntakeRecordStorageError), SEIntakeRecordUnwritableError(SEIntakeRecordStorageError).\n\nP/storage/configuration/__init__.py, P/storage/configuration/configuration_repository.py\nclass ConfigurationRepository(BaseRepository[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None\n    async def read(self, key: None) -> Optional[Dict[str, JsonValue]]   The YAML mapping of path. SEConfigFileUnreadableError when the file is missing, unreadable or not a mapping, as ConfigFileRepository.read did.\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\nExceptions in P/storage/configuration/exceptions/config_storage_errors.py, re-exported by erp_devops.storage.configuration.exceptions: SEConfigStorageError(Exception), SEConfigFileUnreadableError(SEConfigStorageError).",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "UserTicketRepository and VulnerabilityRepository",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K09",
      "K10"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/user_ticket/__init__.py",
      "backend/devops/src/erp_devops/storage/user_ticket/user_ticket_repository.py",
      "backend/devops/src/erp_devops/storage/vulnerability/__init__.py",
      "backend/devops/src/erp_devops/storage/vulnerability/vulnerability_repository.py",
      "backend/devops/src/erp_devops/storage/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/exceptions/github_errors.py",
      "backend/devops/src/erp_devops/storage/exceptions/secret_errors.py"
    ],
    "brief": "Build the two GitHub repositories of `devops`, which replace `GithubAppClient` and `SecretFileReader`, on its own `BaseRepository`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)):\n- only the five methods;\n- every helper, the private key read included, a private method of each repository, and those private methods may repeat across the two;\n- `storage/exceptions/` holding the families both share (GitHub errors and secret errors).\n\nLayout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)): import nothing AGPL. Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\nPort the code of `storage/github/github_app_client.py` and `storage/secrets/secret_file_reader.py`:\n- JWT minting, the installation-token exchange, the headers, the calls, the status checks and the answer parsing become private methods;\n- `create_issue`, `get_issue`, `add_sub_issue` and `list_issues` become `create`, `read`, `update` and `list` of `UserTicketRepository`;\n- `report_vulnerability` becomes `create` of `VulnerabilityRepository`.\n\nKeep every security note: the JWT, the token, the key and a request's text are never logged; an error log holds the exception type or the HTTP status only. Leave the old `storage/github/` and `storage/secrets/` in place until task K19.\n\nFollow AGENT.md and CLAUDE.md: banners, async after sync, Google docstrings, the logging rules, the `exception-and-log-messages` skill, and no `|`.\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Models: ReadIssue (erp_devops.models.reads.read_issue; number, labels, updated_at, id, html_url), GithubIssueDraft (erp_devops.models.github.issues.github_issue_draft), GithubSubIssueLink (erp_devops.models.github.issues.github_sub_issue_link; sub_issue_id), GithubIssueQuery (erp_devops.models.github.issues.github_issue_query; label), GithubAdvisoryDraft and GithubAdvisory (erp_devops.models.github.advisories.*), GithubAppConfig (erp_devops.models.config.intake.github_app_config). Paths are under backend/devops/src/erp_devops (P).\n\nP/storage/user_ticket/__init__.py, P/storage/user_ticket/user_ticket_repository.py\nclass UserTicketRepository(BaseRepository[ReadIssue, int, GithubIssueDraft, GithubSubIssueLink, GithubIssueQuery])\n    API_VERSION, SEARCH_PAGE_SIZE, SEARCH_PAGE_MAX, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient\n    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: GithubIssueDraft) -> ReadIssue       POST /repos/{owner}/{repo}/issues {title, body, labels}. The answer is read as a ReadIssue with id and html_url.\n    async def read(self, key: int) -> Optional[ReadIssue]                GET /repos/{owner}/{repo}/issues/{key}. None on a 404.\n    async def update(self, key: int, change: GithubSubIssueLink) -> ReadIssue   POST /repos/{owner}/{repo}/issues/{key}/sub_issues {\"sub_issue_id\": change.sub_issue_id}. Returns the parent issue of GitHub's answer.\n    async def delete(self, key: int) -> None                              SEOperationNotSupportedError\n    async def list(self, query: GithubIssueQuery) -> List[ReadIssue]      GET /search/issues for repo:{owner}/{repo} is:issue label:\"{query.label}\", paged as GithubAppClient.list_issues did.\n\nP/storage/vulnerability/__init__.py, P/storage/vulnerability/vulnerability_repository.py\nclass VulnerabilityRepository(BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, NoPayload, NoPayload])\n    API_VERSION, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient\n    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: GithubAdvisoryDraft) -> GithubAdvisory   POST /repos/{owner}/{repo}/security-advisories/reports {summary, description} (BR-F25-12, private)\n    async def read(self, key: str), update(self, key: str, change: NoPayload), delete(self, key: str), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nBoth repositories: each call mints the App JWT from the private key read from secrets_dir / config.private_key_key, exchanges it for an installation token, then calls the API (one httpx.AsyncClient per call, nothing cached or retried). These steps are private methods of each class, with no shared helper class. Never logged: the JWT, the token, the key or a request's text.\nErrors: SEGithubNotAnsweringError (unreachable, timeout, 5xx, 429), SEGithubRefusedError (a missing setting, another non-2xx status, an invalid answer), SESecretUnreadableError (the key file is missing or unreadable).\nExceptions: P/storage/exceptions/github_errors.py (SEGithubError(Exception), SEGithubNotAnsweringError(SEGithubError), SEGithubRefusedError(SEGithubError)) and P/storage/exceptions/secret_errors.py (SESecretError(Exception), SESecretUnreadableError(SESecretError)), re-exported by erp_devops.storage.exceptions (P/storage/exceptions/__init__.py).",
    "interface": "Bases: erp_devops.entities.base_repository.BaseRepository (create, read, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Models: ReadIssue (erp_devops.models.reads.read_issue; number, labels, updated_at, id, html_url), GithubIssueDraft (erp_devops.models.github.issues.github_issue_draft), GithubSubIssueLink (erp_devops.models.github.issues.github_sub_issue_link; sub_issue_id), GithubIssueQuery (erp_devops.models.github.issues.github_issue_query; label), GithubAdvisoryDraft and GithubAdvisory (erp_devops.models.github.advisories.*), GithubAppConfig (erp_devops.models.config.intake.github_app_config). Paths are under backend/devops/src/erp_devops (P).\n\nP/storage/user_ticket/__init__.py, P/storage/user_ticket/user_ticket_repository.py\nclass UserTicketRepository(BaseRepository[ReadIssue, int, GithubIssueDraft, GithubSubIssueLink, GithubIssueQuery])\n    API_VERSION, SEARCH_PAGE_SIZE, SEARCH_PAGE_MAX, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient\n    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: GithubIssueDraft) -> ReadIssue       POST /repos/{owner}/{repo}/issues {title, body, labels}. The answer is read as a ReadIssue with id and html_url.\n    async def read(self, key: int) -> Optional[ReadIssue]                GET /repos/{owner}/{repo}/issues/{key}. None on a 404.\n    async def update(self, key: int, change: GithubSubIssueLink) -> ReadIssue   POST /repos/{owner}/{repo}/issues/{key}/sub_issues {\"sub_issue_id\": change.sub_issue_id}. Returns the parent issue of GitHub's answer.\n    async def delete(self, key: int) -> None                              SEOperationNotSupportedError\n    async def list(self, query: GithubIssueQuery) -> List[ReadIssue]      GET /search/issues for repo:{owner}/{repo} is:issue label:\"{query.label}\", paged as GithubAppClient.list_issues did.\n\nP/storage/vulnerability/__init__.py, P/storage/vulnerability/vulnerability_repository.py\nclass VulnerabilityRepository(BaseRepository[GithubAdvisory, str, GithubAdvisoryDraft, NoPayload, NoPayload])\n    API_VERSION, JWT_BACKDATE_S, JWT_LIFETIME_S: ClassVar, with the values of GithubAppClient\n    def __init__(self, config: GithubAppConfig, secrets_dir: Path, logger: Optional[Logger] = None) -> None\n    async def create(self, payload: GithubAdvisoryDraft) -> GithubAdvisory   POST /repos/{owner}/{repo}/security-advisories/reports {summary, description} (BR-F25-12, private)\n    async def read(self, key: str), update(self, key: str, change: NoPayload), delete(self, key: str), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nBoth repositories: each call mints the App JWT from the private key read from secrets_dir / config.private_key_key, exchanges it for an installation token, then calls the API (one httpx.AsyncClient per call, nothing cached or retried). These steps are private methods of each class, with no shared helper class. Never logged: the JWT, the token, the key or a request's text.\nErrors: SEGithubNotAnsweringError (unreachable, timeout, 5xx, 429), SEGithubRefusedError (a missing setting, another non-2xx status, an invalid answer), SESecretUnreadableError (the key file is missing or unreadable).\nExceptions: P/storage/exceptions/github_errors.py (SEGithubError(Exception), SEGithubNotAnsweringError(SEGithubError), SEGithubRefusedError(SEGithubError)) and P/storage/exceptions/secret_errors.py (SESecretError(Exception), SESecretUnreadableError(SESecretError)), re-exported by erp_devops.storage.exceptions (P/storage/exceptions/__init__.py).",
    "wave": 3,
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/user_ticket backend/devops/tests/storage/vulnerability -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them."
  },
  {
    "id": "K13",
    "title": "TriageService, HealthService and LogService on BaseService",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K09",
      "K10"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/triage/triage_service.py",
      "backend/devops/src/erp_devops/service/health/health_service.py",
      "backend/devops/src/erp_devops/service/log/__init__.py",
      "backend/devops/src/erp_devops/service/log/log_service.py",
      "backend/devops/src/erp_devops/service/log/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/log/exceptions/logging_errors.py",
      "backend/devops/src/erp_devops/service/clock/__init__.py",
      "backend/devops/src/erp_devops/service/clock/clock.py",
      "backend/devops/src/erp_devops/service/clock/system_clock.py",
      "backend/devops/src/erp_devops/service/priority/__init__.py",
      "backend/devops/src/erp_devops/service/priority/triage_prioritiser.py"
    ],
    "brief": "Put three services on devops's own `BaseService`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): five async methods; an unsupported one raises through `self._unsupported(...)`; a single resource answers `get(None)`; named commands are listed in the class docstring's `Notes:`; helpers become private methods. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), roadmap [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\n**`TriageService`** (rewrite in place):\n- `triage` becomes `create(TriageCreation)`;\n- `target_for` and `time_left` become private methods, and their results fill `Triage.target` and `Triage.time_left`;\n- `check`, `acknowledge`, `resolve` and `flag_late` stay sync named commands and recompute `time_left`;\n- `TriagePrioritiser.rank` becomes the named command `rank`;\n- the `Clock` ABC and `SystemClock` become the optional `clock` callable and a private `_now()`.\n\nDelete `service/clock/` and `service/priority/`, which nothing else imports. Keep BR-F25-14 as T1.11 built it.\n\n**`HealthService`**: `check()` becomes `get(None)`.\n\n**`LogService`** replaces `service/logs/logging_service.py`, with `configure()` as a sync named command. Leave `service/logs/` in place: the old `AppFactory` imports it until task K19. Write `LogService`'s exceptions as new classes in `service/log/exceptions/logging_errors.py`.\n\nThe old `api/v1/health.py` calls `check()` until task K18 switches it, so the API tests stay red until then. Follow AGENT.md and CLAUDE.md (banners, sync before async, docstrings, logging, no `|`).\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Named commands are sync and are declared before the async five. Paths are under backend/devops/src/erp_devops (P).\n\nP/service/triage/triage_service.py\nclass TriageService(BaseService[Triage, int, TriageCreation, NoPayload, NoPayload])\n    def __init__(self, targets: TriageTargetsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n        clock returns the current timezone-aware time. Without one, a private _now() answers datetime.now(timezone.utc).\n    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]   As TriagePrioritiser.rank: lexicographic on companies, users and votes, with the lowest ticket number breaking a tie, giving priorities 1..n.\n    def check(self, triage: Triage) -> Triage   The triage with time_left counted at now, and state LATE when a target that still applies has passed. A resolved or already late triage keeps its stage and state.\n    def flag_late(self, triages: List[Triage]) -> List[Triage]   The late ones, checked, in the order given (one WARNING per late ticket).\n    def acknowledge(self, triage: Triage) -> Triage   SETriageTransitionError unless it is triaged and on time.\n    def resolve(self, triage: Triage) -> Triage       SETriageTransitionError unless it is acknowledged or late, and not resolved.\n    async def create(self, payload: TriageCreation) -> Triage   (was ``triage``) target = the configured TriageTarget of payload.severity; acknowledge_by and resolve_by counted in whole hours from now; resolve_at_next_release from the target; time_left counted at now.\n    async def get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n    time_left by stage: TRIAGED gives both targets' seconds left, ACKNOWLEDGED the resolve target's only, RESOLVED an empty TriageTimeLeft() (as TriageService.time_left did).\n    Models: Triage (fields target: Optional[TriageTarget], time_left: TriageTimeLeft), TriageCreation (ticket, severity, priority), TriageTimeLeft, TriageTargetsConfig, Reach.\nExceptions: erp_devops.service.triage.exceptions: SETriageError, SETriageTransitionError (unchanged).\n\nP/service/health/health_service.py\nclass HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    async def get(self, key: None) -> Optional[ServiceHealth]   ServiceHealth() with status OK, as check() did.\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nP/service/configuration/__init__.py, P/service/configuration/configuration_service.py\nclass ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, repository: Optional[ConfigurationRepository] = None, logger: Optional[Logger] = None) -> None   (the default is ConfigurationRepository(path), from erp_devops.storage.configuration.configuration_repository)\n    async def get(self, key: None) -> Optional[DevopsConfig]   The validated configuration, as ConfigService.load did. SEDevopsConfigInvalidError when the file is unreadable or invalid.\n    async def create, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/configuration/exceptions/devops_config_errors.py (SEDevopsConfigError(Exception), SEDevopsConfigInvalidError(SEDevopsConfigError)), re-exported by erp_devops.service.configuration.exceptions.\n\nP/service/log/__init__.py, P/service/log/log_service.py\nclass LogService(BaseService[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None\n    def configure(self) -> None   A named command, as LoggingService.configure: reads the logging YAML at path and applies it. SELoggingConfigInvalidError.\n    async def create, get, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/log/exceptions/logging_errors.py (SELoggingError(Exception), SELoggingConfigInvalidError(SELoggingError)), re-exported by erp_devops.service.log.exceptions.",
    "wave": 3,
    "interface": "Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Named commands are sync and are declared before the async five. Paths are under backend/devops/src/erp_devops (P).\n\nP/service/triage/triage_service.py\nclass TriageService(BaseService[Triage, int, TriageCreation, NoPayload, NoPayload])\n    def __init__(self, targets: TriageTargetsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n        clock returns the current timezone-aware time. Without one, a private _now() answers datetime.now(timezone.utc).\n    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]   As TriagePrioritiser.rank: lexicographic on companies, users and votes, with the lowest ticket number breaking a tie, giving priorities 1..n.\n    def check(self, triage: Triage) -> Triage   The triage with time_left counted at now, and state LATE when a target that still applies has passed. A resolved or already late triage keeps its stage and state.\n    def flag_late(self, triages: List[Triage]) -> List[Triage]   The late ones, checked, in the order given (one WARNING per late ticket).\n    def acknowledge(self, triage: Triage) -> Triage   SETriageTransitionError unless it is triaged and on time.\n    def resolve(self, triage: Triage) -> Triage       SETriageTransitionError unless it is acknowledged or late, and not resolved.\n    async def create(self, payload: TriageCreation) -> Triage   (was ``triage``) target = the configured TriageTarget of payload.severity; acknowledge_by and resolve_by counted in whole hours from now; resolve_at_next_release from the target; time_left counted at now.\n    async def get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n    time_left by stage: TRIAGED gives both targets' seconds left, ACKNOWLEDGED the resolve target's only, RESOLVED an empty TriageTimeLeft() (as TriageService.time_left did).\n    Models: Triage (fields target: Optional[TriageTarget], time_left: TriageTimeLeft), TriageCreation (ticket, severity, priority), TriageTimeLeft, TriageTargetsConfig, Reach.\nExceptions: erp_devops.service.triage.exceptions: SETriageError, SETriageTransitionError (unchanged).\n\nP/service/health/health_service.py\nclass HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    async def get(self, key: None) -> Optional[ServiceHealth]   ServiceHealth() with status OK, as check() did.\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nP/service/configuration/__init__.py, P/service/configuration/configuration_service.py\nclass ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, repository: Optional[ConfigurationRepository] = None, logger: Optional[Logger] = None) -> None   (the default is ConfigurationRepository(path), from erp_devops.storage.configuration.configuration_repository)\n    async def get(self, key: None) -> Optional[DevopsConfig]   The validated configuration, as ConfigService.load did. SEDevopsConfigInvalidError when the file is unreadable or invalid.\n    async def create, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/configuration/exceptions/devops_config_errors.py (SEDevopsConfigError(Exception), SEDevopsConfigInvalidError(SEDevopsConfigError)), re-exported by erp_devops.service.configuration.exceptions.\n\nP/service/log/__init__.py, P/service/log/log_service.py\nclass LogService(BaseService[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None\n    def configure(self) -> None   A named command, as LoggingService.configure: reads the logging YAML at path and applies it. SELoggingConfigInvalidError.\n    async def create, get, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/log/exceptions/logging_errors.py (SELoggingError(Exception), SELoggingConfigInvalidError(SELoggingError)), re-exported by erp_devops.service.log.exceptions.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/triage backend/devops/tests/service/health backend/devops/tests/service/log -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them. `service/clock/` and `service/priority/` are gone."
  },
  {
    "id": "K14",
    "title": "ConfigurationService on BaseService",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K11"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/configuration/__init__.py",
      "backend/devops/src/erp_devops/service/configuration/configuration_service.py",
      "backend/devops/src/erp_devops/service/configuration/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/configuration/exceptions/devops_config_errors.py"
    ],
    "brief": "Build `ConfigurationService`, the service of the configuration entity. It replaces `service/config/config_service.py` and sits on devops's own `BaseService` and on `ConfigurationRepository` (task K11), as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): a single resource answers `get(None)`, and the other four raise through `self._unsupported(...)`. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it. Port `ConfigService.load`: read through the repository, validate into `DevopsConfig`, and turn a storage error or a validation error into `SEDevopsConfigInvalidError` with its cause kept. Log at ERROR before raising, with only `type(error).__name__`. Write the exceptions as new classes in `service/configuration/exceptions/devops_config_errors.py`. Leave `service/config/` in place until task K19. Follow AGENT.md and CLAUDE.md (no `|`).\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Named commands are sync and are declared before the async five. Paths are under backend/devops/src/erp_devops (P).\n\nP/service/triage/triage_service.py\nclass TriageService(BaseService[Triage, int, TriageCreation, NoPayload, NoPayload])\n    def __init__(self, targets: TriageTargetsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n        clock returns the current timezone-aware time. Without one, a private _now() answers datetime.now(timezone.utc).\n    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]   As TriagePrioritiser.rank: lexicographic on companies, users and votes, with the lowest ticket number breaking a tie, giving priorities 1..n.\n    def check(self, triage: Triage) -> Triage   The triage with time_left counted at now, and state LATE when a target that still applies has passed. A resolved or already late triage keeps its stage and state.\n    def flag_late(self, triages: List[Triage]) -> List[Triage]   The late ones, checked, in the order given (one WARNING per late ticket).\n    def acknowledge(self, triage: Triage) -> Triage   SETriageTransitionError unless it is triaged and on time.\n    def resolve(self, triage: Triage) -> Triage       SETriageTransitionError unless it is acknowledged or late, and not resolved.\n    async def create(self, payload: TriageCreation) -> Triage   (was ``triage``) target = the configured TriageTarget of payload.severity; acknowledge_by and resolve_by counted in whole hours from now; resolve_at_next_release from the target; time_left counted at now.\n    async def get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n    time_left by stage: TRIAGED gives both targets' seconds left, ACKNOWLEDGED the resolve target's only, RESOLVED an empty TriageTimeLeft() (as TriageService.time_left did).\n    Models: Triage (fields target: Optional[TriageTarget], time_left: TriageTimeLeft), TriageCreation (ticket, severity, priority), TriageTimeLeft, TriageTargetsConfig, Reach.\nExceptions: erp_devops.service.triage.exceptions: SETriageError, SETriageTransitionError (unchanged).\n\nP/service/health/health_service.py\nclass HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    async def get(self, key: None) -> Optional[ServiceHealth]   ServiceHealth() with status OK, as check() did.\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nP/service/configuration/__init__.py, P/service/configuration/configuration_service.py\nclass ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, repository: Optional[ConfigurationRepository] = None, logger: Optional[Logger] = None) -> None   (the default is ConfigurationRepository(path), from erp_devops.storage.configuration.configuration_repository)\n    async def get(self, key: None) -> Optional[DevopsConfig]   The validated configuration, as ConfigService.load did. SEDevopsConfigInvalidError when the file is unreadable or invalid.\n    async def create, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/configuration/exceptions/devops_config_errors.py (SEDevopsConfigError(Exception), SEDevopsConfigInvalidError(SEDevopsConfigError)), re-exported by erp_devops.service.configuration.exceptions.\n\nP/service/log/__init__.py, P/service/log/log_service.py\nclass LogService(BaseService[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None\n    def configure(self) -> None   A named command, as LoggingService.configure: reads the logging YAML at path and applies it. SELoggingConfigInvalidError.\n    async def create, get, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/log/exceptions/logging_errors.py (SELoggingError(Exception), SELoggingConfigInvalidError(SELoggingError)), re-exported by erp_devops.service.log.exceptions.",
    "wave": 4,
    "interface": "Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Named commands are sync and are declared before the async five. Paths are under backend/devops/src/erp_devops (P).\n\nP/service/triage/triage_service.py\nclass TriageService(BaseService[Triage, int, TriageCreation, NoPayload, NoPayload])\n    def __init__(self, targets: TriageTargetsConfig, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n        clock returns the current timezone-aware time. Without one, a private _now() answers datetime.now(timezone.utc).\n    def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]   As TriagePrioritiser.rank: lexicographic on companies, users and votes, with the lowest ticket number breaking a tie, giving priorities 1..n.\n    def check(self, triage: Triage) -> Triage   The triage with time_left counted at now, and state LATE when a target that still applies has passed. A resolved or already late triage keeps its stage and state.\n    def flag_late(self, triages: List[Triage]) -> List[Triage]   The late ones, checked, in the order given (one WARNING per late ticket).\n    def acknowledge(self, triage: Triage) -> Triage   SETriageTransitionError unless it is triaged and on time.\n    def resolve(self, triage: Triage) -> Triage       SETriageTransitionError unless it is acknowledged or late, and not resolved.\n    async def create(self, payload: TriageCreation) -> Triage   (was ``triage``) target = the configured TriageTarget of payload.severity; acknowledge_by and resolve_by counted in whole hours from now; resolve_at_next_release from the target; time_left counted at now.\n    async def get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n    time_left by stage: TRIAGED gives both targets' seconds left, ACKNOWLEDGED the resolve target's only, RESOLVED an empty TriageTimeLeft() (as TriageService.time_left did).\n    Models: Triage (fields target: Optional[TriageTarget], time_left: TriageTimeLeft), TriageCreation (ticket, severity, priority), TriageTimeLeft, TriageTargetsConfig, Reach.\nExceptions: erp_devops.service.triage.exceptions: SETriageError, SETriageTransitionError (unchanged).\n\nP/service/health/health_service.py\nclass HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    async def get(self, key: None) -> Optional[ServiceHealth]   ServiceHealth() with status OK, as check() did.\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nP/service/configuration/__init__.py, P/service/configuration/configuration_service.py\nclass ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, repository: Optional[ConfigurationRepository] = None, logger: Optional[Logger] = None) -> None   (the default is ConfigurationRepository(path), from erp_devops.storage.configuration.configuration_repository)\n    async def get(self, key: None) -> Optional[DevopsConfig]   The validated configuration, as ConfigService.load did. SEDevopsConfigInvalidError when the file is unreadable or invalid.\n    async def create, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/configuration/exceptions/devops_config_errors.py (SEDevopsConfigError(Exception), SEDevopsConfigInvalidError(SEDevopsConfigError)), re-exported by erp_devops.service.configuration.exceptions.\n\nP/service/log/__init__.py, P/service/log/log_service.py\nclass LogService(BaseService[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, path: Path, logger: Optional[Logger] = None) -> None\n    def configure(self) -> None   A named command, as LoggingService.configure: reads the logging YAML at path and applies it. SELoggingConfigInvalidError.\n    async def create, get, update, delete, list   -> SEOperationNotSupportedError\nExceptions: P/service/log/exceptions/logging_errors.py (SELoggingError(Exception), SELoggingConfigInvalidError(SELoggingError)), re-exported by erp_devops.service.log.exceptions.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/configuration -n 2` passes. `uv run mypy backend/devops/src` reports nothing in these files. `uv run ruff check` and `uv run ruff format --check` pass on them."
  },
  {
    "id": "K15",
    "title": "RequestService: intake, sanitising, routing, masking, retries and the request reads in one service",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K09",
      "K11",
      "K12"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/__init__.py",
      "backend/devops/src/erp_devops/service/request/request_service.py",
      "backend/devops/src/erp_devops/service/request/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/request/exceptions/intake_errors.py",
      "backend/devops/src/erp_devops/service/request/exceptions/screenshot_errors.py"
    ],
    "brief": "Build `RequestService`, the one service of the requests entity, on devops's own `BaseService`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): every helper becomes a private method, with no collaborator class, and a service may call the repositories of other entities. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), roadmap [T1.40](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\nMerge into private methods of `RequestService`:\n- `IntakeService.submit`, which becomes `create`;\n- `RouteSelector.select`;\n- `SummarySanitiser.sanitise` and `title`;\n- `ScreenshotMasker.mask`;\n- `CallRetrier`;\n- `RequestReader._item`, `_ordered`, `list_requests` and `get_request`, which become `list` and `get`;\n- `ListPager`.\n\nThey call `RequestRepository`, `UserTicketRepository` and `VulnerabilityRepository`. Keep every rule and note of the old classes:\n- the record is saved before any GitHub call and after each step, so a resend resumes and never files twice;\n- the text, the company and the reporter are never logged, and the screenshot is never sent;\n- a security report is private (BR-F25-12);\n- the GitHub errors map to `SEIntakeSendFailedError` and `SEIntakeRefusedError` as before.\n\nWrite the intake and screenshot error families as new classes in `service/request/exceptions/`. Leave the old `service/intake`, `routing`, `sanitising`, `screenshots`, `retries` and `reads` folders in place until task K19.\n\nThe class will be long. Keep each method short, and keep the folder at five Python files at most. Follow AGENT.md and CLAUDE.md (banners, sync helpers before async helpers, docstrings, the logging rules, the `exception-and-log-messages` skill, no `|`).\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Paths are under backend/devops/src/erp_devops (P).\n\nP/service/request/__init__.py, P/service/request/request_service.py\nclass RequestService(BaseService[RequestItem, str, IntakeSubmission, NoPayload, RequestFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"company\", \"kind\")\n    REFERENCE_PATTERN: ClassVar[re.Pattern[str]] (as RequestReader)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, logger: Optional[Logger] = None) -> None\n        Loads SanitiserCatalog.load(intake.sanitiser_catalog_path) and SecurityTermCatalog.load(intake.security_terms_path). The default repositories are RequestRepository(intake.records_dir), UserTicketRepository(github, intake.secrets_dir) and VulnerabilityRepository(github, intake.secrets_dir).\n    async def create(self, payload: IntakeSubmission) -> RequestItem\n        Files or resumes the submission exactly as IntakeService.submit did: the route, the sanitising, the screenshot masking, retries with intake.retry_base_wait_ms, the record saved (requests.create, then requests.update) before each GitHub call and after each step, and the USER feature (user_tickets.create), the USER ticket (user_tickets.create) and its link (user_tickets.update(feature number, GithubSubIssueLink(sub_issue_id=ticket id))), or the private advisory (vulnerabilities.create). Returns the request as get shows it (status RequestState.RECEIVED).\n        Raises SEIntakeSendFailedError (GitHub not answering after the retries), SEIntakeRefusedError (GitHub refuses) and SEScreenshotUnreadableError (the screenshot cannot be decoded).\n    async def get(self, key: str) -> Optional[RequestItem]   None for an unknown or malformed reference. A security report is private, with no text and no issue (BR-F25-12).\n    async def update(self, key: str, change: NoPayload) -> RequestItem   SEOperationNotSupportedError\n    async def delete(self, key: str) -> None                             SEOperationNotSupportedError\n    async def list(self, query: RequestFilter) -> ListPage   As RequestReader.list_requests(query.cursor, query.limit, query.view, query.filters), reading requests.list(IntakeRecordQuery(recently_changed_first=<view is RECENTLY_CHANGED>)). Raises SEReadInvalidCursorError, SEReadInvalidLimitError and SEReadInvalidViewError (erp_devops.service.exceptions).\n    The route selector, sanitiser, screenshot masker, call retrier and list pager are private methods of this class.\nExceptions: P/service/request/exceptions/intake_errors.py (SEIntakeError(Exception), SEIntakeRefusedError(SEIntakeError), SEIntakeSendFailedError(SEIntakeError)) and P/service/request/exceptions/screenshot_errors.py (SEScreenshotError(Exception), SEScreenshotUnreadableError(SEScreenshotError)), re-exported by erp_devops.service.request.exceptions.\nUses: RequestRepository (erp_devops.storage.request.request_repository), UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository), VulnerabilityRepository (erp_devops.storage.vulnerability.vulnerability_repository), IntakeRecordQuery, GithubIssueDraft, GithubSubIssueLink, GithubAdvisoryDraft, RequestFilter (erp_devops.models.reads.filters.request_filter), RequestItem (erp_devops.models.reads.items.request_item), ListPage (erp_devops.models.reads.list_page).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request -n 2` passes. `uv run mypy backend/devops/src/erp_devops/service/request` passes. `uv run ruff check` and `uv run ruff format --check` pass on the files.",
    "interface": "Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Paths are under backend/devops/src/erp_devops (P).\n\nP/service/request/__init__.py, P/service/request/request_service.py\nclass RequestService(BaseService[RequestItem, str, IntakeSubmission, NoPayload, RequestFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"company\", \"kind\")\n    REFERENCE_PATTERN: ClassVar[re.Pattern[str]] (as RequestReader)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, requests: Optional[RequestRepository] = None, user_tickets: Optional[UserTicketRepository] = None, vulnerabilities: Optional[VulnerabilityRepository] = None, logger: Optional[Logger] = None) -> None\n        Loads SanitiserCatalog.load(intake.sanitiser_catalog_path) and SecurityTermCatalog.load(intake.security_terms_path). The default repositories are RequestRepository(intake.records_dir), UserTicketRepository(github, intake.secrets_dir) and VulnerabilityRepository(github, intake.secrets_dir).\n    async def create(self, payload: IntakeSubmission) -> RequestItem\n        Files or resumes the submission exactly as IntakeService.submit did: the route, the sanitising, the screenshot masking, retries with intake.retry_base_wait_ms, the record saved (requests.create, then requests.update) before each GitHub call and after each step, and the USER feature (user_tickets.create), the USER ticket (user_tickets.create) and its link (user_tickets.update(feature number, GithubSubIssueLink(sub_issue_id=ticket id))), or the private advisory (vulnerabilities.create). Returns the request as get shows it (status RequestState.RECEIVED).\n        Raises SEIntakeSendFailedError (GitHub not answering after the retries), SEIntakeRefusedError (GitHub refuses) and SEScreenshotUnreadableError (the screenshot cannot be decoded).\n    async def get(self, key: str) -> Optional[RequestItem]   None for an unknown or malformed reference. A security report is private, with no text and no issue (BR-F25-12).\n    async def update(self, key: str, change: NoPayload) -> RequestItem   SEOperationNotSupportedError\n    async def delete(self, key: str) -> None                             SEOperationNotSupportedError\n    async def list(self, query: RequestFilter) -> ListPage   As RequestReader.list_requests(query.cursor, query.limit, query.view, query.filters), reading requests.list(IntakeRecordQuery(recently_changed_first=<view is RECENTLY_CHANGED>)). Raises SEReadInvalidCursorError, SEReadInvalidLimitError and SEReadInvalidViewError (erp_devops.service.exceptions).\n    The route selector, sanitiser, screenshot masker, call retrier and list pager are private methods of this class.\nExceptions: P/service/request/exceptions/intake_errors.py (SEIntakeError(Exception), SEIntakeRefusedError(SEIntakeError), SEIntakeSendFailedError(SEIntakeError)) and P/service/request/exceptions/screenshot_errors.py (SEScreenshotError(Exception), SEScreenshotUnreadableError(SEScreenshotError)), re-exported by erp_devops.service.request.exceptions.\nUses: RequestRepository (erp_devops.storage.request.request_repository), UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository), VulnerabilityRepository (erp_devops.storage.vulnerability.vulnerability_repository), IntakeRecordQuery, GithubIssueDraft, GithubSubIssueLink, GithubAdvisoryDraft, RequestFilter (erp_devops.models.reads.filters.request_filter), RequestItem (erp_devops.models.reads.items.request_item), ListPage (erp_devops.models.reads.list_page).",
    "wave": 4
  },
  {
    "id": "K16",
    "title": "UserTicketService and UserFeatureService",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K09",
      "K11",
      "K12"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/user_ticket/__init__.py",
      "backend/devops/src/erp_devops/service/user_ticket/user_ticket_service.py",
      "backend/devops/src/erp_devops/service/user_feature/__init__.py",
      "backend/devops/src/erp_devops/service/user_feature/user_feature_service.py"
    ],
    "brief": "Build the services of the USER tickets and USER features entities on devops's own `BaseService`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): reads go through the five methods; `get` returns None for the router's 404; helpers become private methods, which may repeat across the services of one package; a service may call another entity's repository. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\nPort `IssueReader`, `TicketLabelReader` and `ListPager`:\n- `list_tickets` and `get_ticket` become `UserTicketService.list` and `get`;\n- `list_features` becomes `UserFeatureService.list`;\n- the label reading and the pager become private methods of each service that uses them.\n\nThey read through `UserTicketRepository.list(GithubIssueQuery(label=...))` and `read(n)`, and `RequestRepository.list(IntakeRecordQuery())`. Map `SEGithubNotAnsweringError` to `SEReadSourceNotAnsweringError`, and any other `SEGithubError` or invalid answer to `SEReadSourceRefusedError` (both from `erp_devops.service.exceptions`), with the cause kept. Security reports are never read (BR-F25-12). Leave `service/reads/` in place until task K19. Follow AGENT.md and CLAUDE.md (no `|`).\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Repositories: UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository; read(int) -> Optional[ReadIssue], list(GithubIssueQuery) -> List[ReadIssue]), RequestRepository (erp_devops.storage.request.request_repository; read(str), list(IntakeRecordQuery) -> List[IntakeRecord]). Paths are under backend/devops/src/erp_devops (P).\n\nP/service/user_ticket/__init__.py, P/service/user_ticket/user_ticket_service.py\nclass UserTicketService(BaseService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n        The defaults are UserTicketRepository(github, intake.secrets_dir) and RequestRepository(intake.records_dir).\n    async def get(self, key: int) -> Optional[UserTicketDetail]   As IssueReader.get_ticket. None when there is no such filed USER ticket.\n    async def list(self, query: IssueFilter) -> ListPage           As IssueReader.list_tickets(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n    The ticket labels (component, state, triage summary) and the list pager are private methods.\n\nP/service/user_feature/__init__.py, P/service/user_feature/user_feature_service.py\nclass UserFeatureService(BaseService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n    async def list(self, query: IssueFilter) -> ListPage   As IssueReader.list_features(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n\nP/service/ticket_draft/__init__.py, P/service/ticket_draft/ticket_draft_service.py\nclass TicketDraftService(BaseService[TicketDraft, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, intake: IntakeConfig, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None   (the default is RequestRepository(intake.records_dir))\n    async def get(self, key: None) -> Optional[TicketDraft]   As RequestReader.next_draft: the draft of the next waiting public request, or None when none waits. Never a security report (BR-F25-12).\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nErrors (erp_devops.service.exceptions): SEReadSourceNotAnsweringError (GitHub not answering), SEReadSourceRefusedError (GitHub refuses or answers invalid data), SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError.\nModels: IssueFilter (erp_devops.models.reads.filters.issue_filter), UserTicketDetail and TicketDraft (erp_devops.models.reads.tickets.*), UserFeatureItem (erp_devops.models.reads.items.user_feature_item), ListPage (erp_devops.models.reads.list_page).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/user_ticket backend/devops/tests/service/user_feature -n 2` passes. `uv run mypy backend/devops/src/erp_devops/service/user_ticket backend/devops/src/erp_devops/service/user_feature` passes. `uv run ruff check` and `uv run ruff format --check` pass on the files.",
    "interface": "Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Repositories: UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository; read(int) -> Optional[ReadIssue], list(GithubIssueQuery) -> List[ReadIssue]), RequestRepository (erp_devops.storage.request.request_repository; read(str), list(IntakeRecordQuery) -> List[IntakeRecord]). Paths are under backend/devops/src/erp_devops (P).\n\nP/service/user_ticket/__init__.py, P/service/user_ticket/user_ticket_service.py\nclass UserTicketService(BaseService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n        The defaults are UserTicketRepository(github, intake.secrets_dir) and RequestRepository(intake.records_dir).\n    async def get(self, key: int) -> Optional[UserTicketDetail]   As IssueReader.get_ticket. None when there is no such filed USER ticket.\n    async def list(self, query: IssueFilter) -> ListPage           As IssueReader.list_tickets(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n    The ticket labels (component, state, triage summary) and the list pager are private methods.\n\nP/service/user_feature/__init__.py, P/service/user_feature/user_feature_service.py\nclass UserFeatureService(BaseService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n    async def list(self, query: IssueFilter) -> ListPage   As IssueReader.list_features(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n\nP/service/ticket_draft/__init__.py, P/service/ticket_draft/ticket_draft_service.py\nclass TicketDraftService(BaseService[TicketDraft, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, intake: IntakeConfig, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None   (the default is RequestRepository(intake.records_dir))\n    async def get(self, key: None) -> Optional[TicketDraft]   As RequestReader.next_draft: the draft of the next waiting public request, or None when none waits. Never a security report (BR-F25-12).\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nErrors (erp_devops.service.exceptions): SEReadSourceNotAnsweringError (GitHub not answering), SEReadSourceRefusedError (GitHub refuses or answers invalid data), SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError.\nModels: IssueFilter (erp_devops.models.reads.filters.issue_filter), UserTicketDetail and TicketDraft (erp_devops.models.reads.tickets.*), UserFeatureItem (erp_devops.models.reads.items.user_feature_item), ListPage (erp_devops.models.reads.list_page).",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "TicketDraftService",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K09",
      "K11"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/ticket_draft/__init__.py",
      "backend/devops/src/erp_devops/service/ticket_draft/ticket_draft_service.py"
    ],
    "brief": "Build `TicketDraftService`, the service of the ticket drafts entity, on devops's own `BaseService`, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): a single resource answers `get(None)`, and None becomes the router's 404. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). D388 applies ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it. Port `RequestReader.next_draft` and the helpers it uses as private methods, reading `RequestRepository.list(IntakeRecordQuery())`. A waiting security report is never a draft (BR-F25-12). The other four operations raise through `self._unsupported(...)`. Leave `service/reads/` in place until task K19. Follow AGENT.md and CLAUDE.md (no `|`).\n\nInterface (the tests and the code meet on it): Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Repositories: UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository; read(int) -> Optional[ReadIssue], list(GithubIssueQuery) -> List[ReadIssue]), RequestRepository (erp_devops.storage.request.request_repository; read(str), list(IntakeRecordQuery) -> List[IntakeRecord]). Paths are under backend/devops/src/erp_devops (P).\n\nP/service/user_ticket/__init__.py, P/service/user_ticket/user_ticket_service.py\nclass UserTicketService(BaseService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n        The defaults are UserTicketRepository(github, intake.secrets_dir) and RequestRepository(intake.records_dir).\n    async def get(self, key: int) -> Optional[UserTicketDetail]   As IssueReader.get_ticket. None when there is no such filed USER ticket.\n    async def list(self, query: IssueFilter) -> ListPage           As IssueReader.list_tickets(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n    The ticket labels (component, state, triage summary) and the list pager are private methods.\n\nP/service/user_feature/__init__.py, P/service/user_feature/user_feature_service.py\nclass UserFeatureService(BaseService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n    async def list(self, query: IssueFilter) -> ListPage   As IssueReader.list_features(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n\nP/service/ticket_draft/__init__.py, P/service/ticket_draft/ticket_draft_service.py\nclass TicketDraftService(BaseService[TicketDraft, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, intake: IntakeConfig, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None   (the default is RequestRepository(intake.records_dir))\n    async def get(self, key: None) -> Optional[TicketDraft]   As RequestReader.next_draft: the draft of the next waiting public request, or None when none waits. Never a security report (BR-F25-12).\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nErrors (erp_devops.service.exceptions): SEReadSourceNotAnsweringError (GitHub not answering), SEReadSourceRefusedError (GitHub refuses or answers invalid data), SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError.\nModels: IssueFilter (erp_devops.models.reads.filters.issue_filter), UserTicketDetail and TicketDraft (erp_devops.models.reads.tickets.*), UserFeatureItem (erp_devops.models.reads.items.user_feature_item), ListPage (erp_devops.models.reads.list_page).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/ticket_draft -n 2` passes. `uv run mypy backend/devops/src/erp_devops/service/ticket_draft` passes. `uv run ruff check` and `uv run ruff format --check` pass on the files.",
    "interface": "Bases: erp_devops.entities.base_service.BaseService (create, get, update, delete and list, all async). An unsupported operation does raise self._unsupported(\"<name>\"), which logs at ERROR and gives SEOperationNotSupportedError (erp_devops.models.exceptions). NoPayload: erp_devops.models.base.no_payload.NoPayload. Repositories: UserTicketRepository (erp_devops.storage.user_ticket.user_ticket_repository; read(int) -> Optional[ReadIssue], list(GithubIssueQuery) -> List[ReadIssue]), RequestRepository (erp_devops.storage.request.request_repository; read(str), list(IntakeRecordQuery) -> List[IntakeRecord]). Paths are under backend/devops/src/erp_devops (P).\n\nP/service/user_ticket/__init__.py, P/service/user_ticket/user_ticket_service.py\nclass UserTicketService(BaseService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.NEEDS_ATTENTION, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n        The defaults are UserTicketRepository(github, intake.secrets_dir) and RequestRepository(intake.records_dir).\n    async def get(self, key: int) -> Optional[UserTicketDetail]   As IssueReader.get_ticket. None when there is no such filed USER ticket.\n    async def list(self, query: IssueFilter) -> ListPage           As IssueReader.list_tickets(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n    The ticket labels (component, state, triage summary) and the list pager are private methods.\n\nP/service/user_feature/__init__.py, P/service/user_feature/user_feature_service.py\nclass UserFeatureService(BaseService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])\n    VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)\n    FACETS: ClassVar[Tuple[str, ...]] = (\"state\",)\n    def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository] = None, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None\n    async def list(self, query: IssueFilter) -> ListPage   As IssueReader.list_features(query.cursor, query.limit, query.view, query.filters).\n    async def create(self, payload: NoPayload), get(self, key: int), update(self, key: int, change: NoPayload), delete(self, key: int)   -> SEOperationNotSupportedError\n\nP/service/ticket_draft/__init__.py, P/service/ticket_draft/ticket_draft_service.py\nclass TicketDraftService(BaseService[TicketDraft, None, NoPayload, NoPayload, NoPayload])\n    def __init__(self, intake: IntakeConfig, requests: Optional[RequestRepository] = None, logger: Optional[Logger] = None) -> None   (the default is RequestRepository(intake.records_dir))\n    async def get(self, key: None) -> Optional[TicketDraft]   As RequestReader.next_draft: the draft of the next waiting public request, or None when none waits. Never a security report (BR-F25-12).\n    async def create(self, payload: NoPayload), update(self, key: None, change: NoPayload), delete(self, key: None), list(self, query: NoPayload)   -> SEOperationNotSupportedError\n\nErrors (erp_devops.service.exceptions): SEReadSourceNotAnsweringError (GitHub not answering), SEReadSourceRefusedError (GitHub refuses or answers invalid data), SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError.\nModels: IssueFilter (erp_devops.models.reads.filters.issue_filter), UserTicketDetail and TicketDraft (erp_devops.models.reads.tickets.*), UserFeatureItem (erp_devops.models.reads.items.user_feature_item), ListPage (erp_devops.models.reads.list_page).",
    "wave": 4
  },
  {
    "id": "K18",
    "title": "The devops API on the new services: providers, AppFactory, the 405 handler and async routers",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K13",
      "K14",
      "K15",
      "K16",
      "K17"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/src/erp_devops/api/dependencies.py",
      "backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py",
      "backend/devops/src/erp_devops/api/exception_handlers/problem_handler.py",
      "backend/devops/src/erp_devops/api/exception_handlers/read_problem_handler.py",
      "backend/devops/src/erp_devops/api/v1/health.py",
      "backend/devops/src/erp_devops/api/v1/intake/requests.py",
      "backend/devops/src/erp_devops/api/v1/intake/user_features.py",
      "backend/devops/src/erp_devops/api/v1/intake/user_tickets.py"
    ],
    "brief": "Move the `devops` API layer onto the new services. T1.40 ([roadmap row](docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40), [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md)) says: 'the routers call the five methods, the file endpoints become async, and the router maps a request to the receipt POST /v1/intake/requests answers'. D576 ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)) says that `SEOperationNotSupportedError` is answered 405 by a global problem+json handler, that `get` returning None answers 404, and that `openapi.json` and the front ends do not change. D388 ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)): the handler is devops's own. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\n**Do not change any path, endpoint function name, status code, response model, tag or docstring text before `\\f`.** FastAPI builds the operation ids and descriptions from them, and `tests/api/test_openapi.py` compares `app.openapi()` with the snapshot taken before the change. Rewrite only the `Notes:` after `\\f` that said 'It is a def and not an async def'.\n\nThe api layer imports only `service` and `models`, never `storage`. `AppFactory.create` stays a sync classmethod with no argument. Await the configuration on a private worker-thread event loop (`concurrent.futures.ThreadPoolExecutor` with `asyncio.run`), because uvicorn calls the factory inside its own running loop.\n\nUpdate the imports of `ProblemHandler` and `ReadProblemHandler` to the new exception packages, with the same codes and statuses. `HealthService.get(None)` is typed Optional: answer a None with `SEReadNotFoundError` so that mypy passes, although it never happens.\n\nFollow AGENT.md and CLAUDE.md (no `|`, docstrings, logging).\n\nInterface (the tests and the code meet on it): Paths are under backend/devops/src/erp_devops (P).\n\nP/api/dependencies.py (module-level provider functions, as FastAPI's Depends needs and as today)\ndef get_logger(request: Request) -> Logger\ndef get_health_service(request: Request) -> HealthService              (request.app.state.health_service)\ndef get_request_service(request: Request) -> RequestService            (request.app.state.request_service)\ndef get_user_ticket_service(request: Request) -> UserTicketService     (request.app.state.user_ticket_service)\ndef get_user_feature_service(request: Request) -> UserFeatureService   (request.app.state.user_feature_service)\ndef get_ticket_draft_service(request: Request) -> TicketDraftService   (request.app.state.ticket_draft_service)\nThe classes are imported from erp_devops.service.health.health_service, erp_devops.service.request.request_service, erp_devops.service.user_ticket.user_ticket_service, erp_devops.service.user_feature.user_feature_service and erp_devops.service.ticket_draft.ticket_draft_service.\n\nP/api/exception_handlers/operation_problem_handler.py\nclass OperationProblemHandler(ReadProblemHandler)\n    ANSWERS: ClassVar[Dict[type, Tuple[str, int]]] = {**ReadProblemHandler.ANSWERS, SEOperationNotSupportedError: (ProblemHandler.REQUEST_CODE, 405)}\n    It inherits its constructor and register: OperationProblemHandler(catalog_path: Path, logger: Optional[Logger] = None).register(app: FastAPI) -> None\n    An SEOperationNotSupportedError (erp_devops.models.exceptions) raised by an endpoint answers 405, media type application/problem+json, with a body whose code is DEVOPS-REQUEST-01 and whose status is 405.\n\nP/api/app_factory.py\nclass AppFactory\n    create() -> FastAPI, a classmethod with no argument: LogService(Path(cls.LOGGER_PATH)).configure(); then the DevopsConfig of ConfigurationService(Path(cls.CONFIG_PATH), logger=logger).get(None), awaited on its own event loop in a worker thread by a private classmethod (uvicorn calls the factory inside its running loop); then AppFactory(config, logger).build(). An invalid configuration still raises SEDevopsConfigInvalidError before the application exists.\n    build() -> FastAPI puts on app.state: logger, health_service (HealthService(logger)), request_service (RequestService(intake, github, logger=logger)), user_ticket_service (UserTicketService(intake, github, logger=logger)), user_feature_service (UserFeatureService(intake, github, logger=logger)) and ticket_draft_service (TicketDraftService(intake, logger=logger)). It registers OperationProblemHandler(<catalogue folder>/error_codes.yaml) in place of ReadProblemHandler, and includes the same four routers.\n\nRouters: every endpoint is an ``async def``. Paths, function names, status codes, response models, tags and the docstring text before ``\\f`` are unchanged, so app.openapi() is unchanged.\n    POST /v1/intake/requests              submit(submission: IntakeSubmission, service: RequestService, logger) -> IntakeReceipt: item = await service.create(submission); return IntakeReceipt(reference=item.reference, status=item.status)\n    GET  /v1/intake/requests              list_requests(request: RequestFilter, service: RequestService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/requests/{reference}  get_request(reference: str, service: RequestService, logger) -> RequestItem: await service.get(reference); None raises SEReadNotFoundError (404)\n    GET  /v1/intake/user-features         list_user_features(request: IssueFilter, service: UserFeatureService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/user-tickets          list_user_tickets(request: IssueFilter, service: UserTicketService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/user-tickets/draft    get_draft(service: TicketDraftService, logger) -> TicketDraft: await service.get(None); None raises SEReadNotFoundError (404)\n    GET  /v1/intake/user-tickets/{issue}  get_user_ticket(issue: int >= 1, service: UserTicketService, logger) -> UserTicketDetail: await service.get(issue); None raises SEReadNotFoundError (404)\n    GET  /v1/health                       health(service: HealthService) -> ServiceHealth: await service.get(None)\nSEReadNotFoundError comes from erp_devops.service.exceptions. ProblemHandler.ANSWERS keys come from erp_devops.service.request.exceptions (SEIntakeSendFailedError 503, SEIntakeRefusedError 502, SEScreenshotUnreadableError 422) and ReadProblemHandler.ANSWERS keys from erp_devops.service.exceptions, with the same codes and statuses as today.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api -n 2` passes, `tests/api/test_openapi.py` included. `uv run mypy backend/devops/src/erp_devops/api` passes. `uv run ruff check` and `uv run ruff format --check` pass on the files. `uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8000`, run from `backend/devops/`, starts and answers `GET /v1/health` with 200.",
    "interface": "Paths are under backend/devops/src/erp_devops (P).\n\nP/api/dependencies.py (module-level provider functions, as FastAPI's Depends needs and as today)\ndef get_logger(request: Request) -> Logger\ndef get_health_service(request: Request) -> HealthService              (request.app.state.health_service)\ndef get_request_service(request: Request) -> RequestService            (request.app.state.request_service)\ndef get_user_ticket_service(request: Request) -> UserTicketService     (request.app.state.user_ticket_service)\ndef get_user_feature_service(request: Request) -> UserFeatureService   (request.app.state.user_feature_service)\ndef get_ticket_draft_service(request: Request) -> TicketDraftService   (request.app.state.ticket_draft_service)\nThe classes are imported from erp_devops.service.health.health_service, erp_devops.service.request.request_service, erp_devops.service.user_ticket.user_ticket_service, erp_devops.service.user_feature.user_feature_service and erp_devops.service.ticket_draft.ticket_draft_service.\n\nP/api/exception_handlers/operation_problem_handler.py\nclass OperationProblemHandler(ReadProblemHandler)\n    ANSWERS: ClassVar[Dict[type, Tuple[str, int]]] = {**ReadProblemHandler.ANSWERS, SEOperationNotSupportedError: (ProblemHandler.REQUEST_CODE, 405)}\n    It inherits its constructor and register: OperationProblemHandler(catalog_path: Path, logger: Optional[Logger] = None).register(app: FastAPI) -> None\n    An SEOperationNotSupportedError (erp_devops.models.exceptions) raised by an endpoint answers 405, media type application/problem+json, with a body whose code is DEVOPS-REQUEST-01 and whose status is 405.\n\nP/api/app_factory.py\nclass AppFactory\n    create() -> FastAPI, a classmethod with no argument: LogService(Path(cls.LOGGER_PATH)).configure(); then the DevopsConfig of ConfigurationService(Path(cls.CONFIG_PATH), logger=logger).get(None), awaited on its own event loop in a worker thread by a private classmethod (uvicorn calls the factory inside its running loop); then AppFactory(config, logger).build(). An invalid configuration still raises SEDevopsConfigInvalidError before the application exists.\n    build() -> FastAPI puts on app.state: logger, health_service (HealthService(logger)), request_service (RequestService(intake, github, logger=logger)), user_ticket_service (UserTicketService(intake, github, logger=logger)), user_feature_service (UserFeatureService(intake, github, logger=logger)) and ticket_draft_service (TicketDraftService(intake, logger=logger)). It registers OperationProblemHandler(<catalogue folder>/error_codes.yaml) in place of ReadProblemHandler, and includes the same four routers.\n\nRouters: every endpoint is an ``async def``. Paths, function names, status codes, response models, tags and the docstring text before ``\\f`` are unchanged, so app.openapi() is unchanged.\n    POST /v1/intake/requests              submit(submission: IntakeSubmission, service: RequestService, logger) -> IntakeReceipt: item = await service.create(submission); return IntakeReceipt(reference=item.reference, status=item.status)\n    GET  /v1/intake/requests              list_requests(request: RequestFilter, service: RequestService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/requests/{reference}  get_request(reference: str, service: RequestService, logger) -> RequestItem: await service.get(reference); None raises SEReadNotFoundError (404)\n    GET  /v1/intake/user-features         list_user_features(request: IssueFilter, service: UserFeatureService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/user-tickets          list_user_tickets(request: IssueFilter, service: UserTicketService, logger) -> ListPage: await service.list(request)\n    GET  /v1/intake/user-tickets/draft    get_draft(service: TicketDraftService, logger) -> TicketDraft: await service.get(None); None raises SEReadNotFoundError (404)\n    GET  /v1/intake/user-tickets/{issue}  get_user_ticket(issue: int >= 1, service: UserTicketService, logger) -> UserTicketDetail: await service.get(issue); None raises SEReadNotFoundError (404)\n    GET  /v1/health                       health(service: HealthService) -> ServiceHealth: await service.get(None)\nSEReadNotFoundError comes from erp_devops.service.exceptions. ProblemHandler.ANSWERS keys come from erp_devops.service.request.exceptions (SEIntakeSendFailedError 503, SEIntakeRefusedError 502, SEScreenshotUnreadableError 422) and ReadProblemHandler.ANSWERS keys from erp_devops.service.exceptions, with the same codes and statuses as today.",
    "wave": 5
  },
  {
    "id": "K19",
    "title": "Remove the old devops service and storage classes and check the whole service",
    "agent": "implementer",
    "depends_on": [
      "K18"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/intake/",
      "backend/devops/src/erp_devops/service/reads/",
      "backend/devops/src/erp_devops/service/retries/",
      "backend/devops/src/erp_devops/service/routing/",
      "backend/devops/src/erp_devops/service/sanitising/",
      "backend/devops/src/erp_devops/service/screenshots/",
      "backend/devops/src/erp_devops/service/config/",
      "backend/devops/src/erp_devops/service/logs/",
      "backend/devops/src/erp_devops/storage/intake/",
      "backend/devops/src/erp_devops/storage/config/",
      "backend/devops/src/erp_devops/storage/github/",
      "backend/devops/src/erp_devops/storage/secrets/",
      "backend/devops/src/erp_devops/models/github/issues/github_issue.py",
      "backend/devops/src/erp_devops/models/github/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/github/exceptions/github_issue_exceptions.py",
      "backend/devops/src/erp_devops/models/github/issues/exceptions/github_issue_exceptions.py",
      "backend/devops/src/erp_devops/models/github/issues/exceptions/__init__.py"
    ],
    "brief": "Finish the conversion of `devops` to one service and one repository per entity, as D576 decides ([docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)): no helper or collaborator class is left in `service/` or `storage/`. D388 ([docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)) applies: the AGPL boundary test keeps passing. Layout: [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md). Ticket: [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md), acceptance criteria 1 to 5.\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\nDelete the old modules, now that task K18 has switched the API and nothing imports them:\n- `service/intake`, `reads`, `retries`, `routing`, `sanitising`, `screenshots`, `config` and `logs`, with their `exceptions/` folders;\n- `storage/intake`, `config`, `github` and `secrets`;\n- the `GithubIssue` model, with its exceptions file and its re-export in `models/github/exceptions/__init__.py`. If T1.38 named that exceptions file differently, delete the one it wrote and report its name.\n\nWhat stays:\n- `service/`: `configuration`, `exceptions`, `health`, `log`, `request`, `ticket_draft`, `triage`, `user_feature` and `user_ticket`;\n- `storage/`: `configuration`, `exceptions`, `request`, `user_ticket` and `vulnerability`.\n\nThen run the whole service's checks. A failure in a file another task owns goes to that task through `blocked_by`, never worked around (TKT-19). Do not edit `tests/conventions/`: if T1.39's layer rules flag something in `devops`, report it.\n\nInterface (the tests and the code meet on it): K19 creates no module: it deletes modules and rewrites one re-export. Paths are under backend/devops/src/erp_devops (P), or backend/services/devops/src/erp_devops if T1.37 has not moved it.\n- P/models/github/issues/github_issue.py is deleted: the class GithubIssue no longer exists, and nothing in backend/devops imports it.\n- P/models/github/exceptions/github_issue_exceptions.py, the grouped file T1.38 writes for GithubIssue (SEInvalidGithubIssueException, SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber), is deleted; if T1.38 named it differently, that file is deleted and its name reported.\n- P/models/github/exceptions/__init__.py keeps every import and every name of its sorted __all__ but those four classes; every other module of P/models/github/ is unchanged.\n- P/service/ holds only configuration, exceptions, health, log, request, ticket_draft, triage, user_feature and user_ticket; P/storage/ holds only configuration, exceptions, request, user_ticket and vulnerability. The modules of service/intake, reads, retries, routing, sanitising, screenshots, config and logs, and of storage/intake, config, github and secrets, are deleted with their exceptions/ folders.\n- No public class, signature or exception of the tasks K09 to K18 changes.\n\nPlan change approved by the person on 2026-11-29 (TKT-11): T1.38 put the old GithubIssue exceptions (SEInvalidGithubIssueException, SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber) in `models/github/issues/exceptions/github_issue_exceptions.py`, re-exported by that folder's `__init__.py`, not in `models/github/exceptions/`. You now own both: delete `github_issue_exceptions.py` and remove those four names from the `__init__.py` imports and `__all__` (delete the `__init__.py` too if nothing is left in the folder and nothing imports the package).",
    "done_when": "Every one of these passes:\n- `uv run --package devops pytest backend/devops/tests -n 2`, the AGPL boundary test of `tests/boundary` included;\n- `uv run mypy backend/devops/src`;\n- `uv run ruff check backend/devops` and `uv run ruff format --check backend/devops`;\n- `uv run pytest tests/conventions -n 2`, where the T1.39 layer rules find nothing in devops;\n- `uv run pytest tests/layout/test_repository_paths.py`;\n- `docker build -f backend/devops/Dockerfile .`, which builds the image;\n- the Playwright tests of `frontend/devops`, as its `package.json` and `compose.e2e.yaml` run them.\n\n`grep -rnE 'erp_devops\\.(service\\.(intake|reads|retries|routing|sanitising|screenshots|clock|priority|config|logs)|storage\\.(intake|config|github|secrets))\\b|\\bGithubIssue\\b|GithubAppClient|SecretFileReader|IssueReader|RequestReader' backend/devops` prints nothing.",
    "interface": "K19 creates no module: it deletes modules and rewrites one re-export. Paths are under backend/devops/src/erp_devops (P), or backend/services/devops/src/erp_devops if T1.37 has not moved it.\n- P/models/github/issues/github_issue.py is deleted: the class GithubIssue no longer exists, and nothing in backend/devops imports it.\n- P/models/github/exceptions/github_issue_exceptions.py, the grouped file T1.38 writes for GithubIssue (SEInvalidGithubIssueException, SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber), is deleted; if T1.38 named it differently, that file is deleted and its name reported.\n- P/models/github/exceptions/__init__.py keeps every import and every name of its sorted __all__ but those four classes; every other module of P/models/github/ is unchanged.\n- P/service/ holds only configuration, exceptions, health, log, request, ticket_draft, triage, user_feature and user_ticket; P/storage/ holds only configuration, exceptions, request, user_ticket and vulnerability. The modules of service/intake, reads, retries, routing, sanitising, screenshots, config and logs, and of storage/intake, config, github and secrets, are deleted with their exceptions/ folders.\n- No public class, signature or exception of the tasks K09 to K18 changes.",
    "wave": 6
  },
  {
    "id": "K20",
    "title": "The devops README and its graph",
    "agent": "doc-writer",
    "depends_on": [
      "K19"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update the README of the `devops` service so that it explains the new layout (TKT-29, the `readme` skill in `.claude/skills/readme/`, shaped like the root `README.md`):\n- the 8 services (request, user ticket, user feature, ticket draft, triage, health, configuration, log), each in its entity's folder;\n- the 4 repositories (request, user ticket, vulnerability, configuration);\n- devops's own copies of `BaseService`, `BaseRepository`, `NoPayload`, `SEOperationNotSupportedError` and its 405 handler, and why it writes its own (D388, [docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md](docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md));\n- the five operations, with `get(None)` for a single resource and an unsupported operation answered 405 (D576, [docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md](docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md));\n- the triage's `create` and its named commands `rank`, `check`, `acknowledge`, `resolve` and `flag_late`;\n- the async routers and the request-to-receipt mapping of `POST /v1/intake/requests`.\n\nLink [docs/technical/architecture/repository-layout.md](docs/technical/architecture/repository-layout.md) and [docs/tickets/T1.40/TICKET.md](docs/tickets/T1.40/TICKET.md).\n\nWork in `backend/devops/`, or `backend/services/devops/` if T1.37 has not moved it.\n\nWhat to change in the README:\n- remove every removed class name (`IntakeService`, `IssueReader`, `RequestReader`, `ListPager`, `TicketLabelReader`, `CallRetrier`, `SummarySanitiser`, `RouteSelector`, `ScreenshotMasker` as a Python class, `TriagePrioritiser`, `Clock`, `SystemClock`, `GithubAppClient`, `IntakeRecordRepository`, `SecretFileReader`, `ConfigFileRepository`, `ConfigService`, `LoggingService`, `GithubIssue`);\n- update the status callout;\n- update the Mermaid diagram of How it works;\n- update the Structure tree, one comment per entry;\n- update the Testing section;\n- redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.\n\nDo not edit `backend/README.md`, the container READMEs or their `.graphify/` folders: `ticket_tree.py integrate` redraws them (TKT-16, TKT-29). Do not edit `docs/specs/`. If any page of `docs/technical/` names a removed class, report it rather than editing it, because this task owns no such page: a search before planning found none. `frontend/devops/README.md` names `ScreenshotMasker`, the Vue component, which stays. Write in plain British English, with no em dash.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing. `grep -nE 'IntakeService|IssueReader|RequestReader|GithubAppClient|SecretFileReader|TriagePrioritiser|SystemClock|ConfigFileRepository|LoggingService|IntakeRecordRepository|ListPager|TicketLabelReader|CallRetrier|SummarySanitiser|RouteSelector' backend/devops/README.md` prints nothing.",
    "interface": "",
    "wave": 7
  },
  {
    "id": "K21",
    "title": "Point test_page_filter.py at the code that replaced ListPager",
    "agent": "implementer",
    "depends_on": [
      "K10",
      "K15",
      "K16"
    ],
    "files": [
      "backend/devops/tests/models/reads/filters/test_page_filter.py"
    ],
    "brief": "Plan change approved by the person on 2026-11-29 (TKT-11). K19 deletes the old `erp_devops/service/reads/` package (with `list_pager.py`, class `ListPager`), but `backend/devops/tests/models/reads/filters/test_page_filter.py` still imports `from erp_devops.service.reads.list_pager import ListPager`, and no task owned that file, so K19 stopped (TKT-19).\n\nFix only that file. Read it, then find where the paging `ListPager` did now lives in the new per-entity services of T1.40 (search `backend/devops/src/erp_devops/service/` and `storage/` for the cursor and limit handling, e.g. `CursorPage` from `erp_models.paging.cursor_page`, `PageFilter` from `erp_devops.models.reads.filters.page_filter`). Then either:\n- port the test's paging cases to that replacement (keep every PageFilter validation case), or\n- if the paging cases are already covered by the new services' tests (`backend/devops/tests/service/...`), drop only those cases and keep the PageFilter model cases, writing in your report which test covers each dropped case.\n\nDo not touch any other file. Assumption (TKT-8): no specification decides between the two; take whichever keeps the same behaviours tested, and say so.\n\nInterface: `backend/devops/tests/models/reads/filters/test_page_filter.py` imports no deleted module (`erp_devops.service.reads` and its `list_pager` are gone after K19); it tests `erp_devops.models.reads.filters.page_filter.PageFilter` and, if paging is tested there, the class or function of the new per-entity services that replaced `ListPager`.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/reads -n 2` passes with `erp_devops/service/reads/` deleted (run it after K19's deletions are in your tree, or check that the file no longer imports any `erp_devops.service.reads` name); ruff check and ruff format --check pass on the file.",
    "interface": "`backend/devops/tests/models/reads/filters/test_page_filter.py` imports no deleted module (`erp_devops.service.reads` and its `list_pager` are gone after K19); it tests `erp_devops.models.reads.filters.page_filter.PageFilter` and, if paging is tested there, the class or function of the new per-entity services that replaced `ListPager`.",
    "wave": 6
  }
]
```

</details>
