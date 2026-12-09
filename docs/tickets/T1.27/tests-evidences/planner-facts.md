# 🧭 Planner facts: T1.27

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `98eb5718b` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket wait for its holder: plan around them.

- **T1.28** (open): `backend/devops/.graphify/GRAPH_REPORT.md`, `backend/devops/.graphify/graph.svg`, `backend/devops/README.md`, `backend/devops/conf/app.yaml`, `backend/devops/src/erp_devops/api/app.py`, `backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`, `backend/devops/src/erp_devops/api/lifespan.py`, `backend/devops/src/erp_devops/api/v1/vulnerability_case/__init__.py`, `backend/devops/src/erp_devops/api/v1/vulnerability_case/vulnerability_case.py`, `backend/devops/src/erp_devops/service/factories/vulnerability_deadline_alert_job.py`, `backend/devops/src/erp_devops/service/github/exceptions/__init__.py`, `backend/devops/src/erp_devops/service/github/exceptions/vulnerability_case_errors.py`, `backend/devops/src/erp_devops/service/github/vulnerability_case.py`, `backend/devops/src/erp_devops/service/jobs/vulnerability_deadline_alert_job.py`, `backend/devops/src/erp_devops/storage/github/exceptions/__init__.py`, `backend/devops/src/erp_devops/storage/github/exceptions/vulnerability_case_storage_errors.py`, `backend/devops/src/erp_devops/storage/github/vulnerability.py`, `backend/devops/src/erp_devops/storage/github/vulnerability_case.py`, `backend/devops/tests/api/openapi-before.json`, `backend/devops/tests/api/test_app.py`, `backend/devops/tests/api/test_lifespan_run.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/conftest.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/helpers.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_actions.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_create.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_reads.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_rights.py`, `backend/devops/tests/service/factories/test_vulnerability_deadline_alert_job.py`, `backend/devops/tests/service/github/vulnerability_case/conftest.py`, `backend/devops/tests/service/github/vulnerability_case/helpers.py`, `backend/devops/tests/service/github/vulnerability_case/test_deadlines.py`, `backend/devops/tests/service/github/vulnerability_case/test_lifecycle.py`, `backend/devops/tests/service/github/vulnerability_case/test_list.py`, `backend/devops/tests/service/github/vulnerability_case/test_reports_and_alerts.py`, `backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py`, `backend/devops/tests/storage/github/vulnerability/conftest.py`, `backend/devops/tests/storage/github/vulnerability/helpers.py`, `backend/devops/tests/storage/github/vulnerability/test_failures.py`, `backend/devops/tests/storage/github/vulnerability/test_unsupported_operations.py`, `backend/devops/tests/storage/github/vulnerability/test_update.py`, `backend/devops/tests/storage/github/vulnerability_case/conftest.py`, `backend/devops/tests/storage/github/vulnerability_case/helpers.py`, `backend/devops/tests/storage/github/vulnerability_case/test_cases.py`, `backend/devops/tests/storage/github/vulnerability_case/test_failures.py`, `backend/devops/tests/storage/github/vulnerability_case/test_notices.py`, `backend/devops/tests/support/stand_in/*.py`, `backend/models/.graphify/GRAPH_REPORT.md`, `backend/models/.graphify/graph.svg`, `backend/models/README.md`, `backend/models/src/erp_models/configuration/github/vulnerability_case_config/__init__.py`, `backend/models/src/erp_models/configuration/github/vulnerability_case_config/exceptions/__init__.py`, `backend/models/src/erp_models/configuration/github/vulnerability_case_config/exceptions/vulnerability_case_config_exceptions.py`, `backend/models/src/erp_models/configuration/github/vulnerability_case_config/vulnerability_case_config.py`, `backend/models/src/erp_models/configuration/platform/devops_config/devops_config.py`, `backend/models/src/erp_models/configuration/platform/devops_config/exceptions/__init__.py`, `backend/models/src/erp_models/configuration/platform/devops_config/exceptions/devops_config_exceptions.py`, `backend/models/src/erp_models/records/github/advisory/change.py`, `backend/models/src/erp_models/records/github/advisory/enums.py`, `backend/models/src/erp_models/records/github/advisory/exceptions/__init__.py`, `backend/models/src/erp_models/records/github/advisory/exceptions/github_advisory_change_exceptions.py`, `backend/models/src/erp_models/records/github/vulnerability_case/enums.py`, `backend/models/src/erp_models/records/github/vulnerability_case/exceptions/__init__.py`, `backend/models/src/erp_models/records/github/vulnerability_case/exceptions/vulnerability_case_exceptions.py`, `backend/models/src/erp_models/records/github/vulnerability_case/exceptions/vulnerability_notice_exceptions.py`, `backend/models/src/erp_models/records/github/vulnerability_case/notice.py`, `backend/models/src/erp_models/records/github/vulnerability_case/vulnerability_case.py`, `backend/models/src/erp_models/schema/requests/github/read/enums.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/__init__.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/change.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/creation.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/__init__.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/vulnerability_case_change_exceptions.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/vulnerability_case_creation_exceptions.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/vulnerability_case_fix_exceptions.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions/vulnerability_case_query_exceptions.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/fix.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/query.py`, `backend/models/src/erp_models/schema/responses/github/vulnerability_case/__init__.py`, `backend/models/src/erp_models/schema/responses/github/vulnerability_case/exceptions/__init__.py`, `backend/models/src/erp_models/schema/responses/github/vulnerability_case/exceptions/vulnerability_case_item_exceptions.py`, `backend/models/src/erp_models/schema/responses/github/vulnerability_case/item.py`, `backend/models/tests/configuration/github/vulnerability_case_config/test_vulnerability_case_config.py`, `backend/models/tests/configuration/platform/devops_config/test_devops_config.py`, `backend/models/tests/records/github/advisory/test_change.py`, `backend/models/tests/records/github/advisory/test_enums.py`, `backend/models/tests/records/github/vulnerability_case/test_enums.py`, `backend/models/tests/records/github/vulnerability_case/test_notice.py`, `backend/models/tests/records/github/vulnerability_case/test_rules.py`, `backend/models/tests/records/github/vulnerability_case/test_vulnerability_case.py`, `backend/models/tests/schema/requests/github/read/test_enums.py`, `backend/models/tests/schema/requests/github/vulnerability_case/test_change.py`, `backend/models/tests/schema/requests/github/vulnerability_case/test_creation.py`, `backend/models/tests/schema/requests/github/vulnerability_case/test_fix.py`, `backend/models/tests/schema/requests/github/vulnerability_case/test_query.py`, `backend/models/tests/schema/responses/github/vulnerability_case/test_item.py`, `frontend/devops/.graphify/GRAPH_REPORT.md`, `frontend/devops/.graphify/graph.svg`, `frontend/devops/README.md`, `frontend/devops/e2e/fixtures/vulnerabilityCasesApi.ts`, `frontend/devops/e2e/vulnerability/vulnerability-case.e2e.ts`, `frontend/devops/e2e/vulnerability/vulnerability-cases.e2e.ts`, `frontend/devops/src/api/vulnerabilityCases/vulnerabilityCasesClient.ts`, `frontend/devops/src/api/vulnerabilityCases/vulnerabilityCasesTypes.ts`, `frontend/devops/src/components/vulnerabilityCase/VulnerabilityCaseActions.vue`, `frontend/devops/src/components/vulnerabilityCase/VulnerabilityCaseHeader.vue`, `frontend/devops/src/components/vulnerabilityCase/VulnerabilityCaseTimeline.vue`, `frontend/devops/src/components/vulnerabilityCase/VulnerabilityDeadlineRow.vue`, `frontend/devops/src/components/vulnerabilityCaseList/VulnerabilityCaseBulkBar.vue`, `frontend/devops/src/components/vulnerabilityCaseList/VulnerabilityCaseFacets.vue`, `frontend/devops/src/components/vulnerabilityCaseList/VulnerabilityCaseKpiStrip.vue`, `frontend/devops/src/components/vulnerabilityCaseList/VulnerabilityCaseListTable.vue`, `frontend/devops/src/locales/vulnerabilityCase/vulnerabilityCase.en.json`, `frontend/devops/src/locales/vulnerabilityCase/vulnerabilityCase.fr.json`, `frontend/devops/src/locales/vulnerabilityCases/vulnerabilityCases.en.json`, `frontend/devops/src/locales/vulnerabilityCases/vulnerabilityCases.fr.json`, `frontend/devops/src/router/routes.ts`, `frontend/devops/src/stores/vulnerabilityCase/vulnerabilityCase.ts`, `frontend/devops/src/stores/vulnerabilityCaseList/vulnerabilityCaseList.ts`, `frontend/devops/src/views/vulnerabilityCase/VulnerabilityCaseView.vue`, `frontend/devops/src/views/vulnerabilityCases/VulnerabilityCasesListView.vue`
- **T1.36** (open): `docs/technical/delivery/ci-cd-and-stages.md`, `docs/technical/operations/devops.md`

## 🧩 Shared files

Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the ticket must change it.

| File | Held by |
| --- | --- |
| `backend/README.md` | free |
| `backend/shared/README.md` | free |
| `docs/technical/delivery/ci-cd-and-stages.md` | T1.36 |
| `docs/technical/operations/devops.md` | T1.36 |
| `frontend/README.md` | free |
| `frontend/packages/README.md` | free |
| `infra/README.md` | free |
| `package.json` | free |
| `packs/README.md` | free |
| `pnpm-lock.yaml` | free |
| `pnpm-workspace.yaml` | free |
| `pyproject.toml` | free |
| `uv.lock` | free |

The other 33 page(s) of `docs/technical/` are free.

## 📁 Folders at or near the folder limit (AGENT.md, File shape)

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/devops/src/erp_devops/api` | 4 of 5 | T1.28 |
| `backend/devops/src/erp_devops/api/exception_handlers` | 4 of 5 | T1.28 |
| `backend/devops/src/erp_devops/service/agent` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/bases` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/platform` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/request/exceptions` | 5 of 5 | none |
| `backend/devops/tests/api` | 4 of 5 | T1.28 |
| `backend/devops/tests/api/v1/request/request` | 4 of 5 | none |
| `backend/devops/tests/api/v1/request/status` | 4 of 5 | none |
| `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case` | 5 of 5 | T1.28 |
| `backend/devops/tests/boundary` | 4 of 5 | none |
| `backend/devops/tests/conf` | 5 of 5 | none |
| `backend/devops/tests/service/agent/devops_agent/devops_agent` | 4 of 5 | none |
| `backend/devops/tests/service/bases` | 5 of 5 | none |
| `backend/devops/tests/service/copy/copy` | 4 of 5 | none |
| `backend/devops/tests/service/github/user/ticket/ticket` | 5 of 5 | none |
| `backend/devops/tests/service/github/vulnerability_case` | 5 of 5 | T1.28 |
| `backend/devops/tests/service/request/request/creation` | 5 of 5 | none |
| `backend/devops/tests/service/request/status` | 5 of 5 | none |
| `backend/devops/tests/service/request/vote` | 5 of 5 | none |
| `backend/devops/tests/service/spend/budget/budget` | 5 of 5 | none |
| `backend/devops/tests/service/spend/cost` | 5 of 5 | none |
| `backend/devops/tests/storage/agent/devops_agent/devops_agent` | 4 of 5 | none |
| `backend/devops/tests/storage/copy/copy` | 4 of 5 | none |
| `backend/devops/tests/storage/github/user/ticket/ticket` | 5 of 5 | none |
| `backend/devops/tests/storage/github/vulnerability` | 5 of 5 | T1.28 |
| `backend/devops/tests/storage/github/vulnerability_case` | 4 of 5 | T1.28 |
| `backend/devops/tests/storage/request/request` | 5 of 5 | none |
| `backend/devops/tests/storage/request/status` | 4 of 5 | none |
| `backend/devops/tests/storage/spend/budget/budget` | 5 of 5 | none |
| `backend/devops/tests/support/stand_in` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.26

Commits on `origin/develop`: `56acebb60` T1.26: Request status, notifications and votes.

- `erp_devops.api.app`: class `AppFactory`
  - `SERVICE: ClassVar[str]`
  - `TITLE: ClassVar[str]`
  - `CONFIG_PATH: ClassVar[str]`
  - `LOGGER_PATH: ClassVar[str]`
  - `ERROR_CODES_FILE: ClassVar[str]`
  - `SERVICE_ROOT: ClassVar[Path]`
  - `TAGS: ClassVar[List[Dict[str, str]]]`
  - `def __init__(self, config: DevOpsConfig, logger: Optional[Logger]=None) -> None`
  - `def build(self) -> FastAPI`
  - `@classmethod def create(cls) -> FastAPI`
- `erp_devops.api.dependencies`: functions
  - `def get_logger(request: Request) -> Logger`
  - `def get_company(request: Request) -> str`
  - `def get_health_service(request: Request) -> HealthService`
  - `def get_request_service(request: Request) -> RequestService`
  - `def get_user_ticket_service(request: Request) -> UserTicketService`
  - `def get_user_feature_service(request: Request) -> UserFeatureService`
  - `def get_devops_agent_service(request: Request) -> DevOpsAgentService`
  - `def get_audit_service(request: Request) -> AuditService`
  - `def get_budget_service(request: Request) -> BudgetService`
- `erp_devops.api.exception_handlers.run_problem`: class `RunProblemHandler(OperationProblemHandler)`
  - `FIELD_PATTERN: ClassVar[str]`
  - `FIELD_ERRORS: ClassVar[Tuple[type, ...]]`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `FIELDS: ClassVar[Dict[type, List[str]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.role_guard`: class `RoleGuard`
  - `HEADER: ClassVar[str]`
  - `MAINTAINER: ClassVar[str]`
  - `HOSTING_ENGINEER: ClassVar[str]`
  - `OWNER: ClassVar[str]`
  - `ADMINISTRATOR: ClassVar[str]`
  - `def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, request: Request) -> str`
- `erp_devops.api.v1.budget.budget`: class `BudgetsRouter(ResourceRouter)`
  - `KIND_PATTERN: ClassVar[str]`
  - `PAGE_MIN: ClassVar[int]`
  - `SIZE_MIN: ClassVar[int]`
  - `SIZE_MAX: ClassVar[int]`
  - `SIZE_DEFAULT: ClassVar[int]`
  - `BODY_KEYS: ClassVar[Tuple[str, ...]]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `SETTERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, budgets: BudgetService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def set_budget(self, request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], payload: Annotated[Dict[str, JsonValue], Body(description='The budget: its amount in euros.')]) -> Dict[str, JsonValue]`
  - `async def budget(self, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')]) -> Dict[str, JsonValue]`
  - `async def run_admission(self, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], kind: Annotated[str, Query(pattern=BudgetsRouter.KIND_PATTERN, description='The kind of work the run would do.')]) -> Dict[str, JsonValue]`
  - `async def notices(self, page: Annotated[int, Query(ge=BudgetsRouter.PAGE_MIN, description='The page, from the first.')]=1, size: Annotated[int, Query(ge=BudgetsRouter.SIZE_MIN, le=BudgetsRouter.SIZE_MAX, description='How many notices a page holds.')]=SIZE_DEFAULT) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.cost.cost`: class `CostsRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, costs: CostService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def page(self, page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description='The page, from the first.')]=1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description='How many requests a page holds.')]=50) -> Dict[str, JsonValue]`
  - `async def request_costs(self, request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description='The request number.')]) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.quality.quality`: class `QualityRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, quality: QualityService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def report(self, period_from: Annotated[datetime, Query(alias='from', description='The start of the period, included.')], period_to: Annotated[datetime, Query(alias='to', description='The end of the period, excluded.')]) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.request.status`: class `RequestStatusRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `RECORDERS: ClassVar[Tuple[str, ...]]`
  - `OFFERERS: ClassVar[Tuple[str, ...]]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, statuses: RequestStatusService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def record_event(self, payload: Annotated[Dict[str, JsonValue], Body(description='The GitHub event on a request.')]) -> List[Dict[str, JsonValue]]`
  - `async def notices(self, company: Annotated[str, Depends(get_company)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestStatusQuery.LIMIT_MIN, le=RequestStatusQuery.LIMIT_MAX, description='How many notices a page holds.')]=50) -> ListPage`
  - `async def statuses(self, company: Annotated[str, Depends(get_company)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestStatusQuery.LIMIT_MIN, le=RequestStatusQuery.LIMIT_MAX, description='How many requests a page holds.')]=50) -> ListPage`
  - `async def status(self, company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')]) -> RequestStatusItem`
  - `async def offer_factory(self, request_id: Annotated[int, Path(ge=1, description='The request number.')]) -> JSONResponse`
- `erp_devops.api.v1.request.vote`: class `RequestVoteRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `VOTERS: ClassVar[Tuple[str, ...]]`
  - `BODY_KEYS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, votes: RequestVoteService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def public(self, company: Annotated[str, Depends(get_company)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestStatusQuery.LIMIT_MIN, le=RequestStatusQuery.LIMIT_MAX, description='How many requests a page holds.')]=50) -> ListPage`
  - `async def cast(self, company: Annotated[str, Depends(get_company)], payload: Annotated[Dict[str, JsonValue], Body(description='The vote: the number of the declined request.')]) -> JSONResponse`
  - `async def withdraw(self, company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')]) -> Response`
- `erp_devops.service.agent.devops_agent`: class `DevOpsAgentService(AuditingService[DevOpsAgentRun, str, DevOpsAgentRun, NoPayload, int])`
  - `def __init__(self, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository]=None, audit_repository: Optional[AuditRepository]=None, logger: Optional[Logger]=None) -> None`
  - `async def decide_read(self, repository: str, run_customer_ref: Optional[str], target: ReadTarget, target_customer_ref: Optional[str]) -> AuditDecision`
  - `async def decide_write(self, repository: str, kind: WriteKind) -> AuditDecision`
  - `async def authorise(self, request: ReadRequest) -> AuditEntry`
  - `async def get(self, key: str) -> Optional[DevOpsAgentRun]`
  - `async def create(self, payload: DevOpsAgentRun) -> DevOpsAgentRun`
  - `async def update(self, key: str, change: NoPayload) -> DevOpsAgentRun`
  - `async def delete(self, key: str) -> None`
  - `async def list(self, query: int) -> List[DevOpsAgentRun]`
  - `async def rights(self, repository: str) -> List[DevOpsAgentRight]`
  - `async def right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]`
  - `async def change_right(self, change: RightChange) -> DevOpsAgentRight`
- `erp_devops.service.agent.quality`: class `QualityService(BaseService[QualityReport, None, NoPayload, NoPayload, NoPayload])`
  - `def __init__(self, config: QualityConfig, store: StoreConfig, devops_agent_repository: Optional[DevOpsAgentRepository]=None, logger: Optional[Logger]=None) -> None`
  - `async def report(self, period_from: datetime, period_to: datetime) -> QualityReport`
  - `async def create(self, payload: NoPayload) -> QualityReport`
  - `async def get(self, key: None) -> Optional[QualityReport]`
  - `async def update(self, key: None, change: NoPayload) -> QualityReport`
  - `async def delete(self, key: None) -> None`
  - `async def list(self, query: NoPayload) -> ListPage`
- `erp_devops.service.bases.paged`: class `PagedService(BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT])`
  - `LIMIT_MIN: ClassVar[int]`
  - `LIMIT_MAX: ClassVar[int]`
  - `CURSOR_PREFIX: ClassVar[str]`
  - `CURSOR_PATTERN: ClassVar[re.Pattern[str]]`
  - `VIEWS: ClassVar[Tuple[ReadView, ...]]`
  - `FACETS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
- `erp_devops.service.bases.user_issue`: class `UserIssueService(PagedService[ResourceT, KeyT, CreateT, ChangeT, QueryT])`
  - `user_tickets: UserTicketRepository`
  - `requests: RequestRepository`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
- `erp_devops.service.copy.copy`: class `CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload])`
  - `def __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository]=None, company_source_repository: Optional[CompanySourceRepository]=None, masker: Optional[Masker]=None, guard: Optional[HealthDataGuard]=None, logger: Optional[Logger]=None) -> None`
  - `def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory`
  - `async def get(self, run_id: str, tool: str, company_id: str, page: Optional[str]=None) -> JsonValue`
  - `async def create(self, payload: NoPayload) -> JsonValue`
  - `async def update(self, key: str, change: NoPayload) -> JsonValue`
  - `async def delete(self, key: str) -> None`
  - `async def list(self, query: NoPayload) -> ListPage`
  - `async def copy_of(self, run_id: str) -> MaskedCopy`
- `erp_devops.service.exceptions`: re-exports `SEReadError`, `SEReadInvalidCursorError`, `SEReadInvalidLimitError`, `SEReadInvalidViewError`, `SEReadNoViewError`, `SEReadNotFoundError`, `SEReadSourceNotAnsweringError`, `SEReadSourceRefusedError`
- `erp_devops.service.exceptions.read_errors`: class `SEReadError(Exception)`; class `SEReadInvalidCursorError(SEReadError)`; class `SEReadInvalidLimitError(SEReadError)`; class `SEReadInvalidViewError(SEReadError)`; class `SEReadNoViewError(SEReadError)`; class `SEReadNotFoundError(SEReadError)`; class `SEReadSourceNotAnsweringError(SEReadError)`; class `SEReadSourceRefusedError(SEReadError)`
- `erp_devops.service.github.user.feature`: class `UserFeatureService(UserIssueService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])`
  - `VIEWS: ClassVar[Tuple[ReadView, ...]]`
  - `FACETS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository]=None, requests: Optional[RequestRepository]=None, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: NoPayload) -> UserFeatureItem`
  - `async def get(self, key: int) -> Optional[UserFeatureItem]`
  - `async def update(self, key: int, change: NoPayload) -> UserFeatureItem`
  - `async def delete(self, key: int) -> None`
  - `async def list(self, query: IssueFilter) -> ListPage`
- `erp_devops.service.github.user.ticket.ticket`: class `UserTicketService(UserIssueService[UserTicketDetail, int, NoPayload, NoPayload, IssueFilter])`
  - `VIEWS: ClassVar[Tuple[ReadView, ...]]`
  - `FACETS: ClassVar[Tuple[str, ...]]`
  - `SEVERITY_PREFIX: ClassVar[str]`
  - `PRIORITY_PREFIX: ClassVar[str]`
  - `TRIAGE_PREFIX: ClassVar[str]`
  - `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, user_tickets: Optional[UserTicketRepository]=None, requests: Optional[RequestRepository]=None, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: NoPayload) -> UserTicketDetail`
  - `async def get(self, key: int) -> Optional[UserTicketDetail]`
  - `async def draft(self) -> Optional[TicketDraft]`
  - `async def update(self, key: int, change: NoPayload) -> UserTicketDetail`
  - `async def delete(self, key: int) -> None`
  - `async def list(self, query: IssueFilter) -> ListPage`
- … 249 more line(s) left out: read the files above.
