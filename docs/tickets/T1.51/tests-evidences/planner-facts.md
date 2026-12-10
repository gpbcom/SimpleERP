# 🧭 Planner facts: T1.51

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `4b93c2dae` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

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

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops, backend/models, backend/platform, backend/shared, docs, tests/conventions). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/devops/src/erp_devops/api` | 4 of 5 | none |
| `backend/devops/src/erp_devops/api/exception_handlers` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/agent` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/bases` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/platform` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/request/exceptions` | 5 of 5 | none |
| `backend/devops/tests/api` | 4 of 5 | none |
| `backend/devops/tests/api/a2a_agent` | 5 of 5 | none |
| `backend/devops/tests/api/assistant_mcp_server` | 5 of 5 | none |
| `backend/devops/tests/api/tool_runner` | 5 of 5 | none |
| `backend/devops/tests/api/v1/github/vulnerability_case` | 5 of 5 | none |
| `backend/devops/tests/api/v1/request/request` | 4 of 5 | none |
| `backend/devops/tests/api/v1/request/status` | 5 of 5 | none |
| `backend/devops/tests/api/v1/request/status/customer` | 4 of 5 | none |
| `backend/devops/tests/boundary` | 4 of 5 | none |
| `backend/devops/tests/conf` | 5 of 5 | none |
| `backend/devops/tests/service/agent/devops_agent/devops_agent` | 4 of 5 | none |
| `backend/devops/tests/service/bases` | 5 of 5 | none |
| `backend/devops/tests/service/copy/copy` | 4 of 5 | none |
| `backend/devops/tests/service/github/user/ticket/ticket` | 5 of 5 | none |
| `backend/devops/tests/service/github/vulnerability_case` | 5 of 5 | none |
| `backend/devops/tests/service/request/request/creation` | 5 of 5 | none |
| `backend/devops/tests/service/request/status` | 5 of 5 | none |
| `backend/devops/tests/service/request/status/customer` | 4 of 5 | none |
| `backend/devops/tests/service/request/vote` | 5 of 5 | none |
| `backend/devops/tests/service/spend/budget/budget` | 5 of 5 | none |
| `backend/devops/tests/service/spend/cost` | 5 of 5 | none |
| `backend/devops/tests/storage/agent/devops_agent/devops_agent` | 4 of 5 | none |
| `backend/devops/tests/storage/copy/copy` | 4 of 5 | none |
| `backend/devops/tests/storage/github/user/ticket/ticket` | 5 of 5 | none |
| `backend/devops/tests/storage/github/vulnerability/case` | 4 of 5 | none |
| `backend/devops/tests/storage/github/vulnerability/vulnerability` | 5 of 5 | none |
| `backend/devops/tests/storage/request/request` | 5 of 5 | none |
| `backend/devops/tests/storage/request/status` | 5 of 5 | none |
| `backend/devops/tests/storage/request/vote` | 4 of 5 | none |
| `backend/devops/tests/storage/spend/budget/budget` | 5 of 5 | none |
| `backend/devops/tests/support/stand_in` | 5 of 5 | none |
| `backend/models/src/erp_models/base` | 4 of 5 | none |
| `backend/models/src/erp_models/context` | 5 of 5 | none |
| `backend/models/src/erp_models/context/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/exceptions/errors` | 5 of 5 | none |
| `backend/models/src/erp_models/records/agent/devops_agent/run` | 4 of 5 | none |
| `backend/models/src/erp_models/records/github/advisory` | 4 of 5 | none |
| `backend/models/src/erp_models/records/github/issue` | 4 of 5 | none |
| `backend/models/src/erp_models/records/request` | 5 of 5 | none |
| `backend/models/src/erp_models/records/request/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/schema/metering` | 4 of 5 | none |
| `backend/models/src/erp_models/schema/metering/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/schema/requests/github/vulnerability_case` | 4 of 5 | none |
| `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/schema/requests/request/request` | 5 of 5 | none |
| `backend/models/src/erp_models/schema/requests/request/request/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/schema/responses/agent/quality` | 5 of 5 | none |
| `backend/models/src/erp_models/schema/responses/agent/quality/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/schema/responses/request/request` | 5 of 5 | none |
| `backend/models/src/erp_models/schema/responses/request/request/exceptions` | 5 of 5 | none |
| `backend/models/src/erp_models/schema/responses/spend/budget` | 5 of 5 | none |
| `backend/models/src/erp_models/schema/responses/spend/budget/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/testing/stand_in` | 4 of 5 | none |
| `backend/models/src/erp_models/testing/stand_in/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/testing/synthetic/exceptions` | 4 of 5 | none |
| `backend/models/tests/base` | 4 of 5 | none |
| `backend/models/tests/context` | 5 of 5 | none |
| `backend/models/tests/records/agent/devops_agent/run` | 4 of 5 | none |
| `backend/models/tests/records/github/advisory` | 4 of 5 | none |
| `backend/models/tests/records/github/issue` | 4 of 5 | none |
| `backend/models/tests/records/github/vulnerability_case` | 4 of 5 | none |
| `backend/models/tests/records/request` | 5 of 5 | none |
| `backend/models/tests/schema/metering` | 4 of 5 | none |
| `backend/models/tests/schema/requests/github/vulnerability_case` | 4 of 5 | none |
| `backend/models/tests/schema/requests/request/request` | 5 of 5 | none |
| `backend/models/tests/schema/responses/agent/quality` | 5 of 5 | none |
| `backend/models/tests/schema/responses/request/request` | 5 of 5 | none |
| `backend/models/tests/schema/responses/spend/budget` | 5 of 5 | none |
| `backend/models/tests/testing/stand_in` | 4 of 5 | none |
| `backend/models/tests/testing/synthetic` | 4 of 5 | none |
| `backend/platform/tests/service/contract/contract` | 4 of 5 | none |
| `backend/shared/config/tests/loading/app_config_loader` | 4 of 5 | none |
| `backend/shared/country-rules/tests/service/country_rules/country_rules` | 4 of 5 | none |
| `backend/shared/lifecycle/tests/runnables` | 4 of 5 | none |
| `backend/shared/metering/tests/service/metering/metering_client` | 4 of 5 | none |
| `tests/conventions` | 5 of 5 | none |
| `tests/conventions/harness` | 5 of 5 | none |
| `tests/conventions/layouts` | 5 of 5 | none |
| `tests/conventions/loggers` | 4 of 5 | none |
| `tests/conventions/logs/endpoint_logs` | 4 of 5 | none |
| `tests/conventions/logs/raise_logs` | 4 of 5 | none |
| `tests/conventions/logs/silent_functions` | 4 of 5 | none |
| `tests/conventions/scanner` | 5 of 5 | none |
| `tests/conventions/shapes` | 4 of 5 | none |
| `tests/conventions/typing` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.49

Commits on `origin/develop`: `4b93c2dae` T1.49: Endpoints return Pydantic models.

- `erp_devops.api.a2a_agent.a2a_agent`: class `A2aAgent(MountedApp)`
  - `PROTOCOL_VERSION: ClassVar[str]`
  - `CARD_PATH: ClassVar[str]`
  - `NAME: ClassVar[str]`
  - `VERSION: ClassVar[str]`
  - `SEND_METHOD: ClassVar[str]`
  - `PARSE_ERROR: ClassVar[int]`
  - `INVALID_REQUEST: ClassVar[int]`
  - `METHOD_NOT_FOUND: ClassVar[int]`
  - `INVALID_PARAMS: ClassVar[int]`
  - `STATES: ClassVar[Dict[ToolOutcomeStatus, str]]`
  - `def __init__(self, runner: ToolRunner, logger: Optional[Logger]=None) -> None`
  - `def card(self, url: str) -> Dict[str, JsonValue]`
  - `def asgi_app(self) -> ASGIApp`
  - `async def serve_card(self, request: Request) -> JSONResponse`
  - `async def serve_rpc(self, request: Request) -> JSONResponse`
- `erp_devops.api.app`: class `AppFactory`
  - `SERVICE: ClassVar[str]`
  - `TITLE: ClassVar[str]`
  - `CONFIG_PATH: ClassVar[str]`
  - `LOGGER_PATH: ClassVar[str]`
  - `ERROR_CODES_FILE: ClassVar[str]`
  - `ASSISTANT_TOOLS_FILE: ClassVar[str]`
  - `ASSISTANT_MCP_PATH: ClassVar[str]`
  - `A2A_PATH: ClassVar[str]`
  - `SERVICE_ROOT: ClassVar[Path]`
  - `TAGS: ClassVar[List[Dict[str, str]]]`
  - `def __init__(self, config: DevOpsConfig, logger: Optional[Logger]=None) -> None`
  - `def build(self) -> FastAPI`
  - `@classmethod def create(cls) -> FastAPI`
- `erp_devops.api.assistant_mcp_server.assistant_mcp_server`: class `AssistantMcpServer(McpServer)`
  - `NAME: ClassVar[str]`
  - `LIST_METHOD: ClassVar[str]`
  - `CALL_METHOD: ClassVar[str]`
  - `HEADERS: ClassVar[ContextVar[Optional[Mapping[str, str]]]]`
  - `def __init__(self, runner: ToolRunner, logger: Optional[Logger]=None) -> None`
  - `def asgi_app(self) -> ASGIApp`
  - `def lifespan(self) -> AbstractAsyncContextManager[None]`
  - `async def list_tools(self) -> List[Tool]`
  - `async def call_tool(self, name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]`
  - `async def serve(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult`
- `erp_devops.api.copy_mcp_server.copy_mcp_server`: class `CopyMcpServer(McpServer)`
  - `CALL_METHOD: ClassVar[str]`
  - `RUN_HEADER: ClassVar[str]`
  - `UNKNOWN_COMPANY: ClassVar[str]`
  - `def __init__(self, copy_service: CopyService, logger: Optional[Logger]=None) -> None`
  - `def asgi_app(self) -> ASGIApp`
  - `def lifespan(self) -> AbstractAsyncContextManager[None]`
  - `async def call_tool(self, name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]`
  - `async def copy_status(self, company_id: str, context: Context) -> str`
  - `async def copy_logs(self, company_id: str, context: Context) -> str`
  - `async def copy_events(self, company_id: str, context: Context) -> str`
  - `async def copy_metrics(self, company_id: str, context: Context) -> str`
  - `async def copy_browse(self, company_id: str, context: Context, page: Optional[str]=None) -> str`
  - `async def refuse_unknown_tool(self, ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult`
- `erp_devops.api.exception_handlers.operation_problem`: class `OperationProblemHandler(ReadProblemHandler)`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.exception_handlers.problem`: class `ProblemHandler`
  - `MEDIA_TYPE: ClassVar[str]`
  - `REQUEST_CODE: ClassVar[str]`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `FIELDS: ClassVar[Dict[type, List[str]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
  - `def __init__(self, catalog_path: Path, logger: Optional[Logger]=None) -> None`
  - `def register(self, app: FastAPI) -> None`
  - `async def handle_service(self, request: Request, error: Exception) -> JSONResponse`
  - `async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse`
- `erp_devops.api.exception_handlers.read_problem`: class `ReadProblemHandler(ProblemHandler)`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.exception_handlers.run_problem`: class `RunProblemHandler(OperationProblemHandler)`
  - `FIELD_PATTERN: ClassVar[str]`
  - `FIELD_ERRORS: ClassVar[Tuple[type, ...]]`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `FIELDS: ClassVar[Dict[type, List[str]]]`
  - `UNNAMED_BODIES: ClassVar[Tuple[str, ...]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.tool_runner.tool_runner`: class `ToolRunner`
  - `ROLE_HEADER: ClassVar[str]`
  - `COMPANY_HEADER: ClassVar[str]`
  - `BASE_URL: ClassVar[str]`
  - `BODY_ARGUMENT: ClassVar[str]`
  - `CONFIRMED_ARGUMENT: ClassVar[str]`
  - `REFUSED_STATUSES: ClassVar[Tuple[int, ...]]`
  - `INVALID_STATUSES: ClassVar[Tuple[int, ...]]`
  - `REF_PREFIX: ClassVar[str]`
  - `DEFS_PREFIX: ClassVar[str]`
  - `def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger]=None) -> None`
  - `def description(self, tool: AssistantTool) -> str`
  - `def input_schema(self, tool: AssistantTool) -> Dict[str, JsonValue]`
  - `async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome`
- `erp_devops.api.v1.agent.devops_agent`: functions
  - `async def record_run(payload: Annotated[Dict[str, JsonValue], Body(description='The record of one agent run.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> DevOpsAgentRun`
  - `async def list_runs(request: Annotated[int, Query(description='The request number.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[DevOpsAgentRun]`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description='The read an agent asks to make.')], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`
  - `async def get_run(run_id: str, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> DevOpsAgentRun`
  - `async def change_right(body: Annotated[Dict[str, JsonValue], Body()], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> DevOpsAgentRight`
  - `async def list_rights(repository: Annotated[str, Query()], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[DevOpsAgentRight]`
- `erp_devops.api.v1.agent.quality`: functions
  - `async def report(period_from: Annotated[datetime, Query(alias='from', description='The start of the period, included.')], period_to: Annotated[datetime, Query(alias='to', description='The end of the period, excluded.')], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> QualitySummary`
- `erp_devops.api.v1.copy.copy`: functions
  - `async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description='The company and run to copy.')], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> CopySummary`
  - `async def status(run_id: str, copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> CopySummary`
  - `async def mcp_config(run_id: str, request: Request, copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> McpConfig`
- `erp_devops.api.v1.github.user.feature`: functions
  - `async def list_user_features(request: Annotated[IssueFilter, Query()], service: Annotated[UserFeatureService, Depends(get_user_feature_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
- `erp_devops.api.v1.github.user.ticket.ticket`: functions
  - `async def list_user_tickets(request: Annotated[IssueFilter, Query()], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_draft(service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> TicketDraft`
  - `async def get_user_ticket(issue: Annotated[int, Path(ge=1)], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> UserTicketDetail`
- `erp_devops.api.v1.github.vulnerability_case`: functions
  - `async def create_case(request: Request, payload: Annotated[Dict[str, JsonValue], Body(description='The case to report.')], service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> VulnerabilityCaseItem`
  - `async def list_cases(service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)], view: Optional[str]=None, state: Optional[str]=None, severity: Optional[str]=None, exploited: Optional[str]=None, advisory: Optional[str]=None, cursor: Optional[str]=None, limit: int=50) -> ListPage`
  - `async def case(advisory: str, service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> VulnerabilityCaseItem`
  - `async def history(advisory: str, service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[VulnerabilityCase]`
  - `async def change(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description='The severity and the exploitation.')], service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> VulnerabilityCaseItem`
  - `async def confirm(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description='The severity and the exploitation.')], service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> VulnerabilityCaseItem`
  - `async def close(request: Request, advisory: str, service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> VulnerabilityCaseItem`
  - `async def send_report(request: Request, advisory: str, deadline: str, service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> VulnerabilityCaseItem`
  - `async def record_fix(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description='The release, its time and the failing test.')], service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> VulnerabilityCaseItem`
  - `async def disclose(request: Request, advisory: str, service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> VulnerabilityCaseItem`
- `erp_devops.api.v1.platform.audit`: functions
  - `async def list_audit(service: Annotated[AuditService, Depends(get_audit_service)], logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str]=None, request: Optional[int]=None, run_id: Optional[str]=None, since: Optional[str]=None, until: Optional[str]=None, offset: int=0, limit: int=50) -> AuditPage`
- `erp_devops.api.v1.platform.health`: functions
  - `async def health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus`
- `erp_devops.api.v1.request.request`: functions
  - `async def submit(submission: IntakeSubmission, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> IntakeReceipt`
  - `async def list_requests(request: Annotated[RequestFilter, Query()], service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_request(reference: str, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestItem`
- `erp_devops.api.v1.request.status`: functions
  - `async def record_event(payload: Annotated[Dict[str, JsonValue], Body(description='The GitHub event on a request.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[RequestStatus]`
  - `async def notices(company: Annotated[str, Depends(get_company)], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestStatusQuery.LIMIT_MIN, le=RequestStatusQuery.LIMIT_MAX, description='How many notices a page holds.')]=50) -> ListPage`
  - `async def statuses(company: Annotated[str, Depends(get_company)], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestStatusQuery.LIMIT_MIN, le=RequestStatusQuery.LIMIT_MAX, description='How many requests a page holds.')]=50, view: Annotated[Optional[str], Query(description='The saved view of the list.')]=None, state: Annotated[Optional[str], Query(description='The state to keep.')]=None, status_filter: Annotated[Optional[str], Query(alias='status', description='The status to keep.')]=None) -> ListPage`
  - `async def get_status(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestStatusItem`
  - `async def offer_factory(request_id: Annotated[int, Path(ge=1, description='The request number.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[RequestNotice]`
  - `async def factory_offer(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> FactoryOffer`
  - `async def choose_factory_offer(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], payload: Annotated[Dict[str, JsonValue], Body(description='The choice: accepted or declined.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> FactoryOffer`
  - `async def list_comments(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[RequestComment]`
  - `async def add_comment(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], payload: Annotated[Dict[str, JsonValue], Body(description='The comment: its text.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestComment`
  - `async def rate(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], payload: Annotated[Dict[str, JsonValue], Body(description='The rating, from 1 to 5.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestRating`
- `erp_devops.api.v1.request.vote`: functions
  - `async def company_votes(company: Annotated[str, Depends(get_company)], votes: Annotated[RequestVoteService, Depends(get_request_vote_service)], logger: Annotated[Logger, Depends(get_logger)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestVoteQuery.LIMIT_MIN, le=RequestVoteQuery.LIMIT_MAX, description='How many lines a page holds.')]=50, view: Annotated[Optional[str], Query(description='The saved view: all, open-counted or recently-changed.')]=None, state: Annotated[Optional[str], Query(description='The vote state to keep.')]=None, request: Annotated[Optional[str], Query(description='The request number to keep.')]=None, voter: Annotated[Optional[str], Query(alias='company', description='The voting company to keep.')]=None) -> RequestVotePage`
  - `async def public(company: Annotated[str, Depends(get_company)], votes: Annotated[RequestVoteService, Depends(get_request_vote_service)], logger: Annotated[Logger, Depends(get_logger)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestStatusQuery.LIMIT_MIN, le=RequestStatusQuery.LIMIT_MAX, description='How many requests a page holds.')]=50) -> ListPage`
  - `async def cast(company: Annotated[str, Depends(get_company)], payload: Annotated[Dict[str, JsonValue], Body(description='The vote: the number of the declined request.')], votes: Annotated[RequestVoteService, Depends(get_request_vote_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestVoteReceipt`
  - `async def withdraw(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], votes: Annotated[RequestVoteService, Depends(get_request_vote_service)], logger: Annotated[Logger, Depends(get_logger)]) -> None`
- `erp_devops.api.v1.spend.budget`: functions
  - `async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], payload: Annotated[Dict[str, JsonValue], Body(description='The budget: its amount in euros.')], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> BudgetVersion`
  - `async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> BudgetStatus`
  - `async def run_admission(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], kind: Annotated[str, Query(pattern='^[A-Za-z0-9][A-Za-z0-9._-]*$', description='The kind of work the run would do.')], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RunAdmission`
- … 1594 more line(s) left out: read the files above.
