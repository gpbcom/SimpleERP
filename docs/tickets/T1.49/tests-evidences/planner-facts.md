# 🧭 Planner facts: T1.49

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `c41368f11` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket wait for its holder: plan around them.

- **T1.36** (open): `docs/technical/delivery/ci-cd-and-stages.md`, `docs/technical/operations/devops.md`
- **T1.48** (committed on feature/tickets, not merged): `AGENT.md`, `backend/devops/.graphify/GRAPH_REPORT.md`, `backend/devops/.graphify/graph.svg`, `backend/devops/README.md`, `backend/devops/src/erp_devops/api/app.py`, `backend/devops/src/erp_devops/api/dependencies.py`, `backend/devops/src/erp_devops/api/v1/agent/__init__.py`, `backend/devops/src/erp_devops/api/v1/agent/devops_agent.py`, `backend/devops/src/erp_devops/api/v1/agent/quality.py`, `backend/devops/src/erp_devops/api/v1/audit/__init__.py`, `backend/devops/src/erp_devops/api/v1/audit/audit.py`, `backend/devops/src/erp_devops/api/v1/budget/__init__.py`, `backend/devops/src/erp_devops/api/v1/budget/budget.py`, `backend/devops/src/erp_devops/api/v1/copy/copy.py`, `backend/devops/src/erp_devops/api/v1/cost/__init__.py`, `backend/devops/src/erp_devops/api/v1/cost/cost.py`, `backend/devops/src/erp_devops/api/v1/devops_agent/__init__.py`, `backend/devops/src/erp_devops/api/v1/devops_agent/devops_agent.py`, `backend/devops/src/erp_devops/api/v1/github/__init__.py`, `backend/devops/src/erp_devops/api/v1/github/user/__init__.py`, `backend/devops/src/erp_devops/api/v1/github/user/feature.py`, `backend/devops/src/erp_devops/api/v1/github/user/ticket/__init__.py`, `backend/devops/src/erp_devops/api/v1/github/user/ticket/ticket.py`, `backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py`, `backend/devops/src/erp_devops/api/v1/health/__init__.py`, `backend/devops/src/erp_devops/api/v1/health/health.py`, `backend/devops/src/erp_devops/api/v1/platform/__init__.py`, `backend/devops/src/erp_devops/api/v1/platform/audit.py`, `backend/devops/src/erp_devops/api/v1/platform/health.py`, `backend/devops/src/erp_devops/api/v1/quality/__init__.py`, `backend/devops/src/erp_devops/api/v1/quality/quality.py`, `backend/devops/src/erp_devops/api/v1/request/request.py`, `backend/devops/src/erp_devops/api/v1/request/status.py`, `backend/devops/src/erp_devops/api/v1/request/vote.py`, `backend/devops/src/erp_devops/api/v1/resource.py`, `backend/devops/src/erp_devops/api/v1/spend/__init__.py`, `backend/devops/src/erp_devops/api/v1/spend/budget.py`, `backend/devops/src/erp_devops/api/v1/spend/cost.py`, `backend/devops/src/erp_devops/api/v1/user_feature/__init__.py`, `backend/devops/src/erp_devops/api/v1/user_feature/user_feature.py`, `backend/devops/src/erp_devops/api/v1/user_ticket/__init__.py`, `backend/devops/src/erp_devops/api/v1/user_ticket/user_ticket.py`, `backend/devops/src/erp_devops/api/v1/vulnerability_case/__init__.py`, `backend/devops/src/erp_devops/api/v1/vulnerability_case/vulnerability_case.py`, `backend/devops/src/erp_devops/service/copy/copy.py`, `backend/devops/src/erp_devops/service/factories/copy_refresh_job.py`, `backend/devops/src/erp_devops/service/health_data_guard/__init__.py`, `backend/devops/src/erp_devops/service/health_data_guard/utils/__init__.py`, `backend/devops/src/erp_devops/service/health_data_guard/utils/guard.py`, `backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py`, `backend/devops/src/erp_devops/service/platform/utils/__init__.py`, `backend/devops/src/erp_devops/service/platform/utils/guard.py`, `backend/devops/tests/api/openapi-before.json`, `backend/devops/tests/api/test_app.py`, `backend/devops/tests/api/test_dependencies.py`, `backend/devops/tests/api/test_lifespan_run.py`, `backend/devops/tests/api/v1/agent/devops_agent/conftest.py`, `backend/devops/tests/api/v1/agent/devops_agent/helpers.py`, `backend/devops/tests/api/v1/agent/devops_agent/test_rights.py`, `backend/devops/tests/api/v1/agent/devops_agent/test_run.py`, `backend/devops/tests/api/v1/agent/quality/conftest.py`, `backend/devops/tests/api/v1/agent/quality/test_quality.py`, `backend/devops/tests/api/v1/audit/conftest.py`, `backend/devops/tests/api/v1/audit/test_audit.py`, `backend/devops/tests/api/v1/budget/conftest.py`, `backend/devops/tests/api/v1/budget/test_budget.py`, `backend/devops/tests/api/v1/budget/test_budgets_run_admission.py`, `backend/devops/tests/api/v1/budget/test_notices.py`, `backend/devops/tests/api/v1/copy/conftest.py`, `backend/devops/tests/api/v1/copy/test_copy.py`, `backend/devops/tests/api/v1/copy/test_wiring.py`, `backend/devops/tests/api/v1/cost/conftest.py`, `backend/devops/tests/api/v1/cost/helpers.py`, `backend/devops/tests/api/v1/cost/test_cost.py`, `backend/devops/tests/api/v1/devops_agent/devops_agent/conftest.py`, `backend/devops/tests/api/v1/devops_agent/devops_agent/test_rights.py`, `backend/devops/tests/api/v1/devops_agent/devops_agent/test_run.py`, `backend/devops/tests/api/v1/devops_agent/helpers.py`, `backend/devops/tests/api/v1/github/user/test_feature.py`, `backend/devops/tests/api/v1/github/user/ticket/ticket/test_lists.py`, `backend/devops/tests/api/v1/github/user/ticket/ticket/test_reads.py`, `backend/devops/tests/api/v1/github/vulnerability_case/conftest.py`, `backend/devops/tests/api/v1/github/vulnerability_case/helpers.py`, `backend/devops/tests/api/v1/github/vulnerability_case/test_actions.py`, `backend/devops/tests/api/v1/github/vulnerability_case/test_create.py`, `backend/devops/tests/api/v1/github/vulnerability_case/test_reads.py`, `backend/devops/tests/api/v1/github/vulnerability_case/test_rights.py`, `backend/devops/tests/api/v1/health/test_health.py`, `backend/devops/tests/api/v1/platform/audit/conftest.py`, `backend/devops/tests/api/v1/platform/audit/test_audit.py`, `backend/devops/tests/api/v1/platform/test_health.py`, `backend/devops/tests/api/v1/quality/conftest.py`, `backend/devops/tests/api/v1/quality/test_quality.py`, `backend/devops/tests/api/v1/spend/budget/conftest.py`, `backend/devops/tests/api/v1/spend/budget/test_budget.py`, `backend/devops/tests/api/v1/spend/budget/test_notices.py`, `backend/devops/tests/api/v1/spend/budget/test_run_admission.py`, `backend/devops/tests/api/v1/spend/cost/conftest.py`, `backend/devops/tests/api/v1/spend/cost/helpers.py`, `backend/devops/tests/api/v1/spend/cost/test_cost.py`, `backend/devops/tests/api/v1/user_feature/test_user_features.py`, `backend/devops/tests/api/v1/user_ticket/test_user_tickets_lists.py`, `backend/devops/tests/api/v1/user_ticket/test_user_tickets_reads.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/conftest.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/helpers.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_actions.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_create.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_reads.py`, `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/test_rights.py`, `backend/devops/tests/conftest.py`, `backend/devops/tests/service/copy/copy/test_reads.py`, `backend/devops/tests/service/factories/test_copy_refresh_job.py`, `backend/devops/tests/service/health_data_guard/utils/test_guard.py`, `backend/devops/tests/service/jobs/test_copy_refresh_job.py`, `backend/devops/tests/service/platform/utils/test_guard.py`, `backend/platform/.graphify/GRAPH_REPORT.md`, `backend/platform/.graphify/graph.svg`, `backend/platform/README.md`, `backend/platform/openapi.json`, `backend/platform/src/erp_platform/api/app.py`, `backend/platform/src/erp_platform/api/v1/health/health.py`, `backend/platform/tests/api/test_app.py`, `backend/platform/tests/api/v1/health/test_health.py`, `bruno/platform/collection.bru`, `bruno/platform/requests/health/get_health_v1_health_get.bru`, `docs/technical/architecture/conventions.md`, `docs/technical/architecture/repository-layout.md`, `docs/technical/architecture/service-and-repository-layers.md`, `tests/conventions/api_mirror/api_mirror_scanner.py`, `tests/conventions/api_mirror/test_api_mirror.py`, `tests/conventions/api_mirror/test_api_mirror_scanner.py`, `tests/conventions/file_names/layer_name_scanner.py`, `tests/conventions/file_names/test_layer_name_scanner.py`, `tests/conventions/helpers.py`, `tests/conventions/layouts/test_domain_layout.py`, `tests/conventions/routers/router_class_scanner.py`, `tests/conventions/routers/test_router_class_scanner.py`, `tests/conventions/routers/test_router_classes.py`, `tests/conventions/tags/tag_scanner.py`, `tests/conventions/tags/test_tag_scanner.py`, `tests/conventions/tags/test_tags.py`

## 🧩 Shared files

Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the ticket must change it.

| File | Held by |
| --- | --- |
| `AGENT.md` | T1.48 |
| `backend/README.md` | free |
| `backend/shared/README.md` | free |
| `bruno/platform/collection.bru` | T1.48 |
| `bruno/platform/requests/health/get_health_v1_health_get.bru` | T1.48 |
| `docs/technical/architecture/conventions.md` | T1.48 |
| `docs/technical/architecture/repository-layout.md` | T1.48 |
| `docs/technical/architecture/service-and-repository-layers.md` | T1.48 |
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

The other 30 page(s) of `docs/technical/` are free.

## 📁 Folders at or near the folder limit (AGENT.md, File shape)

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops, backend/models, docs, tests/conventions). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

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
| `backend/models/src/erp_models/exceptions/errors` | 5 of 5 | none |
| `backend/models/src/erp_models/records/github/advisory` | 4 of 5 | none |
| `backend/models/src/erp_models/schema/requests/github/vulnerability_case` | 4 of 5 | none |
| `backend/models/src/erp_models/schema/requests/github/vulnerability_case/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/testing/stand_in` | 4 of 5 | none |
| `backend/models/src/erp_models/testing/stand_in/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/testing/synthetic/exceptions` | 4 of 5 | none |
| `backend/models/tests/base` | 4 of 5 | none |
| `backend/models/tests/records/github/advisory` | 4 of 5 | none |
| `backend/models/tests/records/github/vulnerability_case` | 4 of 5 | none |
| `backend/models/tests/schema/requests/github/vulnerability_case` | 4 of 5 | none |
| `backend/models/tests/testing/stand_in` | 4 of 5 | none |
| `backend/models/tests/testing/synthetic` | 4 of 5 | none |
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

### T1.48

Commits on `feature/tickets`: `c41368f11` T1.48: Endpoints in the FastAPI standard.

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
  - `def get_request_status_service(request: Request) -> RequestStatusService`
  - `def get_request_vote_service(request: Request) -> RequestVoteService`
  - `def get_copy_service(request: Request) -> CopyService`
  - `def get_cost_service(request: Request) -> CostService`
  - `def get_quality_service(request: Request) -> QualityService`
  - `def get_vulnerability_case_service(request: Request) -> VulnerabilityCaseService`
- `erp_devops.api.v1.agent.devops_agent`: functions
  - `async def record_run(payload: Annotated[Dict[str, JsonValue], Body(description='The record of one agent run.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def list_runs(request: Annotated[int, Query(description='The request number.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[Dict[str, JsonValue]]`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description='The read an agent asks to make.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def get_run(run_id: str, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def change_right(body: Annotated[Dict[str, JsonValue], Body()], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> DevOpsAgentRight`
  - `async def list_rights(repository: Annotated[str, Query()], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[DevOpsAgentRight]`
- `erp_devops.api.v1.agent.quality`: functions
  - `async def report(period_from: Annotated[datetime, Query(alias='from', description='The start of the period, included.')], period_to: Annotated[datetime, Query(alias='to', description='The end of the period, excluded.')], quality: Annotated[QualityService, Depends(get_quality_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.copy.copy`: functions
  - `async def refresh(payload: Annotated[Dict[str, JsonValue], Body(description='The company and run to copy.')], copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def status(run_id: str, copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def mcp_config(run_id: str, request: Request, copies: Annotated[CopyService, Depends(get_copy_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
- `erp_devops.api.v1.github.user.feature`: functions
  - `async def list_user_features(request: Annotated[IssueFilter, Query()], service: Annotated[UserFeatureService, Depends(get_user_feature_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
- `erp_devops.api.v1.github.user.ticket.ticket`: functions
  - `async def list_user_tickets(request: Annotated[IssueFilter, Query()], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_draft(service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> TicketDraft`
  - `async def get_user_ticket(issue: Annotated[int, Path(ge=1)], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> UserTicketDetail`
- `erp_devops.api.v1.github.vulnerability_case`: functions
  - `async def create_case(request: Request, payload: Annotated[Dict[str, JsonValue], Body(description='The case to report.')], service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
  - `async def list_cases(service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)], view: Optional[str]=None, state: Optional[str]=None, severity: Optional[str]=None, exploited: Optional[str]=None, advisory: Optional[str]=None, cursor: Optional[str]=None, limit: int=50) -> Dict[str, JsonValue]`
  - `async def case(advisory: str, service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
  - `async def history(advisory: str, service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[Dict[str, JsonValue]]`
  - `async def change(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description='The severity and the exploitation.')], service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
  - `async def confirm(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description='The severity and the exploitation.')], service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
  - `async def close(request: Request, advisory: str, service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
  - `async def send_report(request: Request, advisory: str, deadline: str, service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
  - `async def record_fix(request: Request, advisory: str, payload: Annotated[Dict[str, JsonValue], Body(description='The release, its time and the failing test.')], service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
  - `async def disclose(request: Request, advisory: str, service: Annotated[VulnerabilityCaseService, Depends(get_vulnerability_case_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.platform.audit`: functions
  - `async def list_audit(service: Annotated[AuditService, Depends(get_audit_service)], logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str]=None, request: Optional[int]=None, run_id: Optional[str]=None, since: Optional[str]=None, until: Optional[str]=None, offset: int=0, limit: int=50) -> AuditPage`
- `erp_devops.api.v1.platform.health`: functions
  - `async def health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ServiceHealth`
- `erp_devops.api.v1.request.request`: functions
  - `async def submit(submission: IntakeSubmission, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> IntakeReceipt`
  - `async def list_requests(request: Annotated[RequestFilter, Query()], service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_request(reference: str, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestItem`
- `erp_devops.api.v1.request.status`: functions
  - `async def record_event(payload: Annotated[Dict[str, JsonValue], Body(description='The GitHub event on a request.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[Dict[str, JsonValue]]`
  - `async def notices(company: Annotated[str, Depends(get_company)], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestStatusQuery.LIMIT_MIN, le=RequestStatusQuery.LIMIT_MAX, description='How many notices a page holds.')]=50) -> ListPage`
  - `async def statuses(company: Annotated[str, Depends(get_company)], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestStatusQuery.LIMIT_MIN, le=RequestStatusQuery.LIMIT_MAX, description='How many requests a page holds.')]=50, view: Annotated[Optional[str], Query(description='The saved view of the list.')]=None, state: Annotated[Optional[str], Query(description='The state to keep.')]=None, status_filter: Annotated[Optional[str], Query(alias='status', description='The status to keep.')]=None) -> ListPage`
  - `async def get_status(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestStatusItem`
  - `async def offer_factory(request_id: Annotated[int, Path(ge=1, description='The request number.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def factory_offer(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> FactoryOffer`
  - `async def choose_factory_offer(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], payload: Annotated[Dict[str, JsonValue], Body(description='The choice: accepted or declined.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> FactoryOffer`
  - `async def list_comments(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[RequestComment]`
  - `async def add_comment(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], payload: Annotated[Dict[str, JsonValue], Body(description='The comment: its text.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestComment`
  - `async def rate(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], payload: Annotated[Dict[str, JsonValue], Body(description='The rating, from 1 to 5.')], service: Annotated[RequestStatusService, Depends(get_request_status_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestRating`
- `erp_devops.api.v1.request.vote`: functions
  - `async def company_votes(company: Annotated[str, Depends(get_company)], votes: Annotated[RequestVoteService, Depends(get_request_vote_service)], logger: Annotated[Logger, Depends(get_logger)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestVoteQuery.LIMIT_MIN, le=RequestVoteQuery.LIMIT_MAX, description='How many lines a page holds.')]=50, view: Annotated[Optional[str], Query(description='The saved view: all, open-counted or recently-changed.')]=None, state: Annotated[Optional[str], Query(description='The vote state to keep.')]=None, request: Annotated[Optional[str], Query(description='The request number to keep.')]=None, voter: Annotated[Optional[str], Query(alias='company', description='The voting company to keep.')]=None) -> RequestVotePage`
  - `async def public(company: Annotated[str, Depends(get_company)], votes: Annotated[RequestVoteService, Depends(get_request_vote_service)], logger: Annotated[Logger, Depends(get_logger)], cursor: Annotated[Optional[str], Query(description='The cursor of the next page.')]=None, limit: Annotated[int, Query(ge=RequestStatusQuery.LIMIT_MIN, le=RequestStatusQuery.LIMIT_MAX, description='How many requests a page holds.')]=50) -> ListPage`
  - `async def cast(company: Annotated[str, Depends(get_company)], payload: Annotated[Dict[str, JsonValue], Body(description='The vote: the number of the declined request.')], votes: Annotated[RequestVoteService, Depends(get_request_vote_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def withdraw(company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1, description='The request number.')], votes: Annotated[RequestVoteService, Depends(get_request_vote_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Response`
- `erp_devops.api.v1.spend.budget`: functions
  - `async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], payload: Annotated[Dict[str, JsonValue], Body(description='The budget: its amount in euros.')], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
  - `async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
  - `async def run_admission(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], kind: Annotated[str, Query(pattern='^[A-Za-z0-9][A-Za-z0-9._-]*$', description='The kind of work the run would do.')], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
  - `async def notices(budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=1, description='The page, from the first.')]=1, size: Annotated[int, Query(ge=1, le=200, description='How many notices a page holds.')]=50) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.spend.cost`: functions
  - `async def page(costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description='The page, from the first.')]=1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description='How many requests a page holds.')]=50) -> Dict[str, JsonValue]`
  - `async def request_costs(request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description='The request number.')], costs: Annotated[CostService, Depends(get_cost_service)], logger: Annotated[Logger, Depends(get_logger)]) -> Dict[str, JsonValue]`
- `erp_devops.service.copy.copy`: class `CopyService(BaseService[JsonValue, str, NoPayload, NoPayload, NoPayload])`
  - `def __init__(self, config: CopiesConfig, copy_repository: Optional[CopyRepository]=None, company_source_repository: Optional[CompanySourceRepository]=None, masker: Optional[Masker]=None, guard: Optional[HealthDataGuard]=None, logger: Optional[Logger]=None) -> None`
  - `def refresh_factory(self, run_id: str, company_id: str) -> CopyRefreshJobFactory`
  - `async def get(self, run_id: str, tool: str, company_id: str, page: Optional[str]=None) -> JsonValue`
  - `async def create(self, payload: NoPayload) -> JsonValue`
  - `async def update(self, key: str, change: NoPayload) -> JsonValue`
  - `async def delete(self, key: str) -> None`
  - `async def list(self, query: NoPayload) -> ListPage`
  - `async def copy_of(self, run_id: str) -> MaskedCopy`
- `erp_devops.service.factories.copy_refresh_job`: class `CopyRefreshJobFactory(RunnableFactory[CopyRefreshJob])`
  - `def __init__(self, run_id: str, company_id: str, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker, logger: Optional[Logger]=None) -> None`
  - `def create(self) -> CopyRefreshJob`
- `erp_devops.service.jobs.copy_refresh_job`: class `CopyRefreshJob(AsyncRunnable)`
  - `UNKNOWN_COUNTRY: ClassVar[str]`
  - `def __init__(self, run_id: str, company_id: str, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker, logger: Optional[Logger]=None) -> None`
  - `async def initialize(self) -> None`
  - `async def run(self) -> None`
  - `async def close(self) -> None`
- `erp_devops.service.platform.utils.guard`: class `HealthDataGuard`
  - `def __init__(self, health_sectors: List[str], hds_certified_path: bool, logger: Optional[Logger]=None) -> None`
  - `def allows(self, profile: CompanyProfile) -> bool`
- `erp_platform.api.app`: class `AppFactory`
  - `SERVICE: ClassVar[str]`
  - `CONFIG_PATH: ClassVar[str]`
  - `LOGGER_PATH: ClassVar[str]`
  - `ENV_PREFIX: ClassVar[str]`
  - `REFUSAL_CODES_FILE: ClassVar[str]`
  - `TAGS: ClassVar[List[Dict[str, str]]]`
  - `def __init__(self, config: PlatformConfig, logger: Optional[Logger]=None) -> None`
  - `def build(self) -> FastAPI`
  - `@classmethod def create(cls) -> FastAPI`
- `erp_platform.api.v1.health.health`: functions
  - `async def get_health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> HealthStatus`
