# 🧭 Planner facts: T1.46

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `a1337d1a2` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

- None: no other ticket is open or waiting to be merged.

## 🧩 Shared files

Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the ticket must change it.

| File | Held by |
| --- | --- |
| `backend/README.md` | free |
| `backend/shared/README.md` | free |
| `frontend/README.md` | free |
| `frontend/packages/README.md` | free |
| `infra/README.md` | free |
| `package.json` | free |
| `packs/README.md` | free |
| `pnpm-lock.yaml` | free |
| `pnpm-workspace.yaml` | free |
| `pyproject.toml` | free |
| `uv.lock` | free |

The other 35 page(s) of `docs/technical/` are free.

## 📁 Folders at or near the folder limit (AGENT.md, File shape)

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops, backend/models, backend/shared, docs, tests/conventions). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/devops/src/erp_devops/api` | 4 of 5 | none |
| `backend/devops/src/erp_devops/api/exception_handlers` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/audit` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/intake` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/intake/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/triage` | 4 of 5 | none |
| `backend/devops/tests/api` | 4 of 5 | none |
| `backend/devops/tests/api/v1/requests` | 4 of 5 | none |
| `backend/devops/tests/boundary` | 4 of 5 | none |
| `backend/devops/tests/conf` | 5 of 5 | none |
| `backend/devops/tests/models/audit` | 4 of 5 | none |
| `backend/devops/tests/models/intake` | 5 of 5 | none |
| `backend/devops/tests/models/triage` | 4 of 5 | none |
| `backend/devops/tests/service/cost` | 5 of 5 | none |
| `backend/devops/tests/service/request/request/creation` | 5 of 5 | none |
| `backend/devops/tests/service/triage/triage` | 4 of 5 | none |
| `backend/devops/tests/service/user_ticket/user_ticket` | 4 of 5 | none |
| `backend/devops/tests/storage/request/request` | 5 of 5 | none |
| `backend/devops/tests/storage/user_ticket/user_ticket` | 5 of 5 | none |
| `backend/devops/tests/storage/vulnerability/vulnerability` | 4 of 5 | none |
| `backend/devops/tests/support/stand_in` | 5 of 5 | none |
| `backend/models/src/erp_models/base` | 4 of 5 | none |
| `backend/models/src/erp_models/exceptions/errors` | 5 of 5 | none |
| `backend/models/src/erp_models/testing/stand_in` | 4 of 5 | none |
| `backend/models/src/erp_models/testing/stand_in/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/testing/synthetic/exceptions` | 4 of 5 | none |
| `backend/models/tests/base` | 4 of 5 | none |
| `backend/models/tests/testing/stand_in` | 4 of 5 | none |
| `backend/models/tests/testing/synthetic` | 4 of 5 | none |
| `backend/shared/config/tests/loading/app_config_loader` | 4 of 5 | none |
| `backend/shared/country-rules/tests/service/country_rules/country_rules` | 4 of 5 | none |
| `backend/shared/lifecycle/tests/runnables` | 5 of 5 | none |
| `backend/shared/metering/tests/service/metering/metering_client` | 4 of 5 | none |
| `tests/conventions` | 5 of 5 | none |
| `tests/conventions/harness` | 5 of 5 | none |
| `tests/conventions/loggers` | 4 of 5 | none |
| `tests/conventions/scanner` | 5 of 5 | none |
| `tests/conventions/shapes` | 4 of 5 | none |
| `tests/conventions/typing` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.44

Commits on `origin/develop`: `a1337d1a2` T1.44: Transition removed, done tickets' documents rewritten, endpoints, docstrings, typing, the service and repository shape, the file names and one folder per entity enforced.

- `erp_devops.api.app_factory`: class `AppFactory`
  - `SERVICE: ClassVar[str]`
  - `TITLE: ClassVar[str]`
  - `CONFIG_PATH: ClassVar[str]`
  - `LOGGER_PATH: ClassVar[str]`
  - `ERROR_CODES_FILE: ClassVar[str]`
  - `SERVICE_ROOT: ClassVar[Path]`
  - `TAGS: ClassVar[List[Dict[str, str]]]`
  - `def __init__(self, config: DevopsConfig, logger: Optional[Logger]=None) -> None`
  - `def build(self) -> FastAPI`
  - `@classmethod def create(cls) -> FastAPI`
- `erp_devops.api.app_lifespan`: class `AppLifespan`
  - `def __init__(self, mcp_server: Optional[CopyMcpServer]=None, logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, application: FastAPI) -> AsyncIterator[None]`
- `erp_devops.api.copy_mcp_servers.copy_mcp_server`: class `CopyMcpServer`
  - `RUN_HEADER: ClassVar[str]`
  - `UNKNOWN_COMPANY: ClassVar[str]`
  - `def __init__(self, read_service: CopyReadService, logger: Optional[Logger]=None) -> None`
  - `def asgi_app(self) -> ASGIApp`
  - `def lifespan(self) -> AbstractAsyncContextManager[None]`
  - `async def copy_status(self, company_id: str) -> str`
  - `async def copy_logs(self, company_id: str) -> str`
  - `async def copy_events(self, company_id: str) -> str`
  - `async def copy_metrics(self, company_id: str) -> str`
  - `async def copy_browse(self, company_id: str, page: Optional[str]=None) -> str`
  - `async def call_tool(self, name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]`
- `erp_devops.api.dependencies`: functions
  - `def get_logger(request: Request) -> Logger`
  - `def get_health_service(request: Request) -> HealthService`
  - `def get_request_service(request: Request) -> RequestService`
  - `def get_user_ticket_service(request: Request) -> UserTicketService`
  - `def get_user_feature_service(request: Request) -> UserFeatureService`
  - `def get_ticket_draft_service(request: Request) -> TicketDraftService`
  - `def get_agent_run_service(request: Request) -> DevopsAgentRunService`
  - `def get_agent_rights_service(request: Request) -> DevopsAgentRightsService`
  - `def get_audit_service(request: Request) -> AuditService`
  - `def get_budget_service(request: Request) -> BudgetService`
- `erp_devops.api.exception_handlers.operation_problem_handler`: class `OperationProblemHandler(ReadProblemHandler)`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.exception_handlers.problem_handler`: class `ProblemHandler`
  - `MEDIA_TYPE: ClassVar[str]`
  - `REQUEST_CODE: ClassVar[str]`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `FIELDS: ClassVar[Dict[type, List[str]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
  - `def __init__(self, catalog_path: Path, logger: Optional[Logger]=None) -> None`
  - `def register(self, app: FastAPI) -> None`
  - `async def handle_service(self, request: Request, error: Exception) -> JSONResponse`
  - `async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse`
- `erp_devops.api.exception_handlers.read_problem_handler`: class `ReadProblemHandler(ProblemHandler)`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.exception_handlers.run_problem_handler`: class `RunProblemHandler(OperationProblemHandler)`
  - `FIELD_PATTERN: ClassVar[str]`
  - `FIELD_ERRORS: ClassVar[Tuple[type, ...]]`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `FIELDS: ClassVar[Dict[type, List[str]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.v1.audit.audit_router`: functions
  - `async def list_audit(service: Annotated[AuditService, Depends(get_audit_service)], logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str]=None, request: Optional[int]=None, run_id: Optional[str]=None, since: Optional[str]=None, until: Optional[str]=None, offset: int=0, limit: int=50) -> AuditPage`
- `erp_devops.api.v1.budgets.budgets_router`: class `BudgetsRouter(ResourceRouter)`
  - `KIND_PATTERN: ClassVar[str]`
  - `PAGE_MIN: ClassVar[int]`
  - `SIZE_MIN: ClassVar[int]`
  - `SIZE_MAX: ClassVar[int]`
  - `SIZE_DEFAULT: ClassVar[int]`
  - `BODY_KEYS: ClassVar[Tuple[str, ...]]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `SETTERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, budgets: BudgetService, admission: RunAdmissionService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def set_budget(self, request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], payload: Annotated[Dict[str, JsonValue], Body(description='The budget: its amount in euros.')]) -> Dict[str, JsonValue]`
  - `async def budget(self, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')]) -> Dict[str, JsonValue]`
  - `async def run_admission(self, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], kind: Annotated[str, Query(pattern=BudgetsRouter.KIND_PATTERN, description='The kind of work the run would do.')]) -> Dict[str, JsonValue]`
  - `async def notices(self, page: Annotated[int, Query(ge=BudgetsRouter.PAGE_MIN, description='The page, from the first.')]=1, size: Annotated[int, Query(ge=BudgetsRouter.SIZE_MIN, le=BudgetsRouter.SIZE_MAX, description='How many notices a page holds.')]=SIZE_DEFAULT) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.copies.copy_router`: class `CopiesRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `SERVER_NAME: ClassVar[str]`
  - `RUN_HEADER: ClassVar[str]`
  - `MCP_PATH: ClassVar[str]`
  - `NOT_FOUND_CAUSE: ClassVar[str]`
  - `def __init__(self, services: CopyServices, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def refresh(self, payload: Annotated[Dict[str, JsonValue], Body(description='The company and run to copy.')]) -> JSONResponse`
  - `async def status(self, run_id: str) -> JSONResponse`
  - `async def mcp_config(self, run_id: str, request: Request) -> JSONResponse`
- `erp_devops.api.v1.costs.costs_router`: class `CostsRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, costs: CostService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def page(self, page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description='The page, from the first.')]=1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description='How many requests a page holds.')]=50) -> Dict[str, JsonValue]`
  - `async def request_costs(self, request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description='The request number.')]) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.devops_agent_rights.devops_agent_rights_router`: functions
  - `async def change_right(body: Annotated[Dict[str, JsonValue], Body()], service: Annotated[DevopsAgentRightsService, Depends(get_agent_rights_service)], logger: Annotated[Logger, Depends(get_logger)]) -> DevopsAgentRight`
  - `async def list_rights(repository: Annotated[str, Query()], service: Annotated[DevopsAgentRightsService, Depends(get_agent_rights_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[DevopsAgentRight]`
- `erp_devops.api.v1.devops_agent_runs.devops_agent_run_router`: functions
  - `async def record_run(payload: Annotated[Dict[str, JsonValue], Body(description='The record of one agent run.')], service: Annotated[DevopsAgentRunService, Depends(get_agent_run_service)], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def list_runs(request: Annotated[int, Query(description='The request number.')], service: Annotated[DevopsAgentRunService, Depends(get_agent_run_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[Dict[str, JsonValue]]`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description='The read an agent asks to make.')], service: Annotated[DevopsAgentRunService, Depends(get_agent_run_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def get_run(run_id: str, service: Annotated[DevopsAgentRunService, Depends(get_agent_run_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
- `erp_devops.api.v1.health`: functions
  - `async def health(service: Annotated[HealthService, Depends(get_health_service)]) -> ServiceHealth`
- `erp_devops.api.v1.quality.quality_router`: class `QualityRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, quality: QualityService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def report(self, period_from: Annotated[datetime, Query(alias='from', description='The start of the period, included.')], period_to: Annotated[datetime, Query(alias='to', description='The end of the period, excluded.')]) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.requests.requests`: functions
  - `async def submit(submission: IntakeSubmission, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> IntakeReceipt`
  - `async def list_requests(request: Annotated[RequestFilter, Query()], service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_request(reference: str, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestItem`
- `erp_devops.api.v1.resource_router`: class `ResourceRouter(ABC)`
  - `@property def router(self) -> APIRouter`
- `erp_devops.api.v1.user_features.user_features`: functions
  - `async def list_user_features(request: Annotated[IssueFilter, Query()], service: Annotated[UserFeatureService, Depends(get_user_feature_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
- `erp_devops.api.v1.user_tickets.user_tickets`: functions
  - `async def list_user_tickets(request: Annotated[IssueFilter, Query()], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_draft(service: Annotated[TicketDraftService, Depends(get_ticket_draft_service)], logger: Annotated[Logger, Depends(get_logger)]) -> TicketDraft`
  - `async def get_user_ticket(issue: Annotated[int, Path(ge=1)], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> UserTicketDetail`
- `erp_devops.entities.entity_operations`: class `EntityOperations(ABC)`
  - `logger: Logger`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: CreateT) -> ResultT`
  - `async def update(self, key: KeyT, change: ChangeT) -> ResultT`
  - `async def delete(self, key: KeyT) -> None`
  - `async def list(self, query: QueryT) -> PageT`
- `erp_devops.entities.repositories.base`: class `BaseRepository(EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]])`
  - `async def read(self, key: KeyT) -> Optional[RecordT]`
- `erp_devops.entities.services.auditing`: class `AuditingService(BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT])`
  - `def __init__(self, audit: AuditRepository, logger: Optional[Logger]=None) -> None`
- `erp_devops.entities.services.base`: class `BaseService(EntityOperations[ResourceT, KeyT, CreateT, ChangeT, QueryT, ListPage])`
  - `async def get(self, key: KeyT) -> Optional[ResourceT]`
- `erp_devops.lifecycle.runnables.async_runnable`: class `AsyncRunnable(BaseRunnable, ABC)`
  - `async def initialize(self) -> None`
  - `async def run(self) -> None`
  - `async def close(self) -> None`
  - `async def execute(self) -> None`
- `erp_devops.lifecycle.runnables.base_runnable`: class `BaseRunnable`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
- `erp_devops.lifecycle.runnables.runnable`: class `Runnable(BaseRunnable, ABC)`
  - `def initialize(self) -> None`
  - `def run(self) -> None`
  - `def close(self) -> None`
  - `def execute(self) -> None`
- `erp_devops.models.budgets.budget_notice`: class `BudgetNotice(BaseModel)`
  - `REQUEST_MIN: ClassVar[int]`
  - `THRESHOLD_PCT_MIN: ClassVar[int]`
- … 1524 more line(s) left out: read the files above.
