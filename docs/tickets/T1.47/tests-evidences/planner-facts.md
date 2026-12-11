# 🧭 Planner facts: T1.47

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `0a46005ac` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket wait for its holder: plan around them.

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

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops, backend/models, backend/platform, backend/shared, docs, frontend/devops, tests/conventions). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/devops/src/erp_devops/api` | 4 of 5 | none |
| `backend/devops/src/erp_devops/api/exception_handlers` | 4 of 5 | none |
| `backend/devops/tests/api` | 4 of 5 | none |
| `backend/devops/tests/api/v1/request` | 4 of 5 | none |
| `backend/devops/tests/boundary` | 4 of 5 | none |
| `backend/devops/tests/conf` | 5 of 5 | none |
| `backend/devops/tests/service/budget/budget` | 5 of 5 | none |
| `backend/devops/tests/service/copy/copy` | 4 of 5 | none |
| `backend/devops/tests/service/cost` | 5 of 5 | none |
| `backend/devops/tests/service/devops_agent/devops_agent` | 4 of 5 | none |
| `backend/devops/tests/service/request/request/creation` | 5 of 5 | none |
| `backend/devops/tests/service/user_ticket/user_ticket` | 5 of 5 | none |
| `backend/devops/tests/storage/budget/budget` | 5 of 5 | none |
| `backend/devops/tests/storage/copy/copy` | 4 of 5 | none |
| `backend/devops/tests/storage/devops_agent/devops_agent` | 4 of 5 | none |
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
| `backend/platform/tests/service/contract/contract` | 4 of 5 | none |
| `backend/shared/config/tests/loading/app_config_loader` | 4 of 5 | none |
| `backend/shared/country-rules/tests/service/country_rules/country_rules` | 4 of 5 | none |
| `backend/shared/lifecycle/tests/runnables` | 5 of 5 | none |
| `backend/shared/metering/tests/service/metering/metering_client` | 4 of 5 | none |
| `tests/conventions` | 5 of 5 | none |
| `tests/conventions/harness` | 5 of 5 | none |
| `tests/conventions/layouts` | 4 of 5 | none |
| `tests/conventions/loggers` | 4 of 5 | none |
| `tests/conventions/logs/endpoint_logs` | 4 of 5 | none |
| `tests/conventions/logs/raise_logs` | 4 of 5 | none |
| `tests/conventions/logs/silent_functions` | 4 of 5 | none |
| `tests/conventions/scanner` | 5 of 5 | none |
| `tests/conventions/shapes` | 4 of 5 | none |
| `tests/conventions/typing` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.46

Commits on `origin/develop`: `796aa906b` T1.46: Only the layers and `utils/` in a service package.

- `erp_devops.api.app_factory`: class `AppFactory`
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
- `erp_devops.api.app_lifespan`: class `AppLifespan`
  - `def __init__(self, mcp_server: Optional[CopyMcpServer]=None, logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, application: FastAPI) -> AsyncIterator[None]`
- `erp_devops.api.copy_mcp_server.copy_mcp_server`: class `CopyMcpServer`
  - `RUN_HEADER: ClassVar[str]`
  - `UNKNOWN_COMPANY: ClassVar[str]`
  - `def __init__(self, copy_service: CopyService, logger: Optional[Logger]=None) -> None`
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
  - `def get_devops_agent_service(request: Request) -> DevOpsAgentService`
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
- `erp_devops.api.v1.budget.budgets_router`: class `BudgetsRouter(ResourceRouter)`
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
- `erp_devops.api.v1.copy.copy_router`: class `CopiesRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `SERVER_NAME: ClassVar[str]`
  - `RUN_HEADER: ClassVar[str]`
  - `MCP_PATH: ClassVar[str]`
  - `NOT_FOUND_CAUSE: ClassVar[str]`
  - `def __init__(self, copies: CopyService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def refresh(self, payload: Annotated[Dict[str, JsonValue], Body(description='The company and run to copy.')]) -> JSONResponse`
  - `async def status(self, run_id: str) -> JSONResponse`
  - `async def mcp_config(self, run_id: str, request: Request) -> JSONResponse`
- `erp_devops.api.v1.cost.costs_router`: class `CostsRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, costs: CostService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def page(self, page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description='The page, from the first.')]=1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description='How many requests a page holds.')]=50) -> Dict[str, JsonValue]`
  - `async def request_costs(self, request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description='The request number.')]) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.devops_agent.devops_agent_router`: functions
  - `async def record_run(payload: Annotated[Dict[str, JsonValue], Body(description='The record of one agent run.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def list_runs(request: Annotated[int, Query(description='The request number.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[Dict[str, JsonValue]]`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description='The read an agent asks to make.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def get_run(run_id: str, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def change_right(body: Annotated[Dict[str, JsonValue], Body()], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> DevOpsAgentRight`
  - `async def list_rights(repository: Annotated[str, Query()], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[DevOpsAgentRight]`
- `erp_devops.api.v1.health`: functions
  - `async def health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ServiceHealth`
- `erp_devops.api.v1.request.requests`: functions
  - `async def submit(submission: IntakeSubmission, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> IntakeReceipt`
  - `async def list_requests(request: Annotated[RequestFilter, Query()], service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_request(reference: str, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestItem`
- `erp_devops.api.v1.user_feature.user_features`: functions
  - `async def list_user_features(request: Annotated[IssueFilter, Query()], service: Annotated[UserFeatureService, Depends(get_user_feature_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
- `erp_devops.api.v1.user_ticket.user_tickets`: functions
  - `async def list_user_tickets(request: Annotated[IssueFilter, Query()], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_draft(service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> TicketDraft`
  - `async def get_user_ticket(issue: Annotated[int, Path(ge=1)], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> UserTicketDetail`
- `erp_devops.service.audit.audit`: class `AuditService(AuditingService[AuditEntry, str, NoPayload, NoPayload, AuditQuery])`
  - `def __init__(self, store: StoreConfig, audits: Optional[AuditRepository]=None, logger: Optional[Logger]=None) -> None`
  - `async def record(self, kind: AuditKind, decision: AuditDecision, run_id: Optional[str]=None, request: Optional[int]=None, repository: Optional[str]=None, subject: Optional[str]=None, actor: Optional[ActorRole]=None) -> AuditEntry`
  - `async def get(self, key: str) -> Optional[AuditEntry]`
  - `async def create(self, payload: NoPayload) -> AuditEntry`
  - `async def update(self, key: str, change: NoPayload) -> AuditEntry`
  - `async def delete(self, key: str) -> None`
  - `async def list(self, query: AuditQuery) -> AuditPage`
- `erp_devops.service.bases.auditing`: class `AuditingService(BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT])`
  - `def __init__(self, audit: AuditRepository, logger: Optional[Logger]=None) -> None`
- `erp_devops.service.bases.base`: class `BaseService(EntityOperations[ResourceT, KeyT, CreateT, ChangeT, QueryT, ListPage])`
  - `async def get(self, key: KeyT) -> Optional[ResourceT]`
- `erp_devops.service.budget.budget`: class `BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int])`
  - `FULL_PCT: ClassVar[int]`
  - `SHARE_PLACES: ClassVar[Decimal]`
  - `NOTICES_LIMIT: ClassVar[int]`
  - `def __init__(self, config: BudgetsConfig, store: StoreConfig, budget_repository: Optional[BudgetRepository]=None, cost_service: Optional[CostService]=None, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: RequestBudget) -> RequestBudget`
  - `async def get(self, key: int) -> Optional[RequestBudget]`
  - `async def update(self, key: int, change: NoPayload) -> RequestBudget`
  - `async def delete(self, key: int) -> None`
  - `async def list(self, query: int) -> List[RequestBudget]`
  - `async def set_budget(self, request: int, amount_eur: Decimal, actor: ActorRole) -> RequestBudget`
  - `async def notices(self, request: int) -> List[BudgetNotice]`
  - `async def status(self, request: int) -> BudgetStatus`
  - `async def evaluate(self, request: int) -> BudgetStatus`
  - `async def admit(self, request: int, kind: str) -> RunAdmission`
- `erp_devops.service.configuration.configuration`: class `ConfigurationService(BaseService[DevOpsConfig, None, NoPayload, NoPayload, NoPayload])`
  - `def __init__(self, path: Path, configurations: Optional[ConfigurationRepository]=None, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: NoPayload) -> DevOpsConfig`
  - `async def get(self, key: None) -> Optional[DevOpsConfig]`
  - `async def update(self, key: None, change: NoPayload) -> DevOpsConfig`
  - `async def delete(self, key: None) -> None`
  - `async def list(self, query: NoPayload) -> ListPage`
- `erp_devops.service.configuration.exceptions`: re-exports `SEConfigurationError`, `SEConfigurationInvalidError`
- `erp_devops.service.configuration.exceptions.configuration_errors`: class `SEConfigurationError(Exception)`; class `SEConfigurationInvalidError(SEConfigurationError)`
- `erp_devops.service.copy.copy`: class `CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload])`
  - `def __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository]=None, company_source_repository: Optional[CompanySourceRepository]=None, masker: Optional[Masker]=None, guard: Optional[HealthDataGuard]=None, logger: Optional[Logger]=None) -> None`
  - `def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory`
- … 1385 more line(s) left out: read the files above.
