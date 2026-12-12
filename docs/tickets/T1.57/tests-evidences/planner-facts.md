# 🧭 Planner facts: T1.57

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `ecdb03e2b` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket wait for its holder: plan around them.

- **T1.53** (committed on feature/tickets, not merged): `AGENT.md`, `backend/devops/.graphify/**`, `backend/devops/Dockerfile`, `backend/devops/README.md`, `backend/devops/conf/app.yaml`, `backend/devops/src/erp_devops/api/app.py`, `backend/devops/src/erp_devops/api/dependencies.py`, `backend/devops/src/erp_devops/api/exception_handlers/**`, `backend/devops/src/erp_devops/api/lifespan.py`, `backend/devops/src/erp_devops/api/v1/**`, `backend/devops/src/erp_devops/service/agent/devops_agent.py`, `backend/devops/src/erp_devops/service/agent/evaluation_set_builder.py`, `backend/devops/src/erp_devops/service/agent/kpi_calculator.py`, `backend/devops/src/erp_devops/service/agent/quality.py`, `backend/devops/src/erp_devops/service/bases/auditing.py`, `backend/devops/src/erp_devops/service/bases/user_issue.py`, `backend/devops/src/erp_devops/service/copy/copy.py`, `backend/devops/src/erp_devops/service/factories/copy_refresh_job.py`, `backend/devops/src/erp_devops/service/factories/database_job.py`, `backend/devops/src/erp_devops/service/github/user/feature.py`, `backend/devops/src/erp_devops/service/github/user/ticket/ticket.py`, `backend/devops/src/erp_devops/service/github/vulnerability_case.py`, `backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py`, `backend/devops/src/erp_devops/service/jobs/database_job.py`, `backend/devops/src/erp_devops/service/jobs/vulnerability_deadline_alert_job.py`, `backend/devops/src/erp_devops/service/platform/audit.py`, `backend/devops/src/erp_devops/service/request/request.py`, `backend/devops/src/erp_devops/service/request/status.py`, `backend/devops/src/erp_devops/service/request/vote.py`, `backend/devops/src/erp_devops/service/spend/budget.py`, `backend/devops/src/erp_devops/service/spend/cost.py`, `backend/devops/src/erp_devops/storage/agent/devops_agent.py`, `backend/devops/src/erp_devops/storage/bases/database.py`, `backend/devops/src/erp_devops/storage/bases/exceptions/**`, `backend/devops/src/erp_devops/storage/bases/json_lines.py`, `backend/devops/src/erp_devops/storage/bases/sql.py`, `backend/devops/src/erp_devops/storage/copy/company_source.py`, `backend/devops/src/erp_devops/storage/copy/copy.py`, `backend/devops/src/erp_devops/storage/github/exceptions/**`, `backend/devops/src/erp_devops/storage/github/vulnerability/case.py`, `backend/devops/src/erp_devops/storage/migrations/**`, `backend/devops/src/erp_devops/storage/platform/audit.py`, `backend/devops/src/erp_devops/storage/platform/configuration.py`, `backend/devops/src/erp_devops/storage/request/exceptions/**`, `backend/devops/src/erp_devops/storage/request/request.py`, `backend/devops/src/erp_devops/storage/request/status.py`, `backend/devops/src/erp_devops/storage/request/vote.py`, `backend/devops/src/erp_devops/storage/spend/budget.py`, `backend/devops/src/erp_devops/storage/tables/__init__.py`, `backend/devops/src/erp_devops/storage/tables/agent/**`, `backend/devops/src/erp_devops/storage/tables/base.py`, `backend/devops/src/erp_devops/storage/tables/copy/**`, `backend/devops/src/erp_devops/storage/tables/github/**`, `backend/devops/src/erp_devops/storage/tables/platform/**`, `backend/devops/src/erp_devops/storage/tables/request/**`, `backend/devops/src/erp_devops/storage/tables/spend/**`, `backend/devops/tests/api/**`, `backend/devops/tests/api/v1/record_filer.py`, `backend/devops/tests/conf/**`, `backend/devops/tests/conftest.py`, `backend/devops/tests/image/test_dockerfile.py`, `backend/devops/tests/performance/**`, `backend/devops/tests/performance/data_filler.py`, `backend/devops/tests/service/agent/devops_agent/**`, `backend/devops/tests/service/agent/evaluation_set_builder/**`, `backend/devops/tests/service/agent/kpi_calculator/**`, `backend/devops/tests/service/agent/quality/**`, `backend/devops/tests/service/bases/test_auditing.py`, `backend/devops/tests/service/copy/**`, `backend/devops/tests/service/factories/test_copy_refresh_job.py`, `backend/devops/tests/service/factories/test_database_job.py`, `backend/devops/tests/service/factories/test_vulnerability_deadline_alert_job.py`, `backend/devops/tests/service/github/user/**`, `backend/devops/tests/service/github/vulnerability_case/**`, `backend/devops/tests/service/jobs/test_copy_refresh_job.py`, `backend/devops/tests/service/jobs/test_database_job.py`, `backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py`, `backend/devops/tests/service/platform/audit/**`, `backend/devops/tests/service/platform/configuration/**`, `backend/devops/tests/service/request/request/**`, `backend/devops/tests/service/request/status/**`, `backend/devops/tests/service/request/vote/**`, `backend/devops/tests/service/spend/**`, `backend/devops/tests/storage/agent/**`, `backend/devops/tests/storage/bases/**`, `backend/devops/tests/storage/copy/**`, `backend/devops/tests/storage/github/vulnerability/case/**`, `backend/devops/tests/storage/migrations/**`, `backend/devops/tests/storage/platform/audit/**`, `backend/devops/tests/storage/platform/configuration/**`, `backend/devops/tests/storage/request/request/**`, `backend/devops/tests/storage/request/status/**`, `backend/devops/tests/storage/request/vote/**`, `backend/devops/tests/storage/spend/**`, `backend/devops/tests/support/audit/**`, `backend/devops/tests/support/json_lines/**`, `backend/devops/tests/support/postgres/**`, `backend/devops/tests/support/postgres/ticket_filer.py`, `backend/models/.graphify/**`, `backend/models/README.md`, `backend/models/src/erp_models/base/**`, `backend/models/src/erp_models/configuration/**`, `backend/models/src/erp_models/ids/**`, `backend/models/src/erp_models/paging/exceptions/**`, `backend/models/src/erp_models/paging/listing_counts.py`, `backend/models/src/erp_models/paging/listing_query.py`, `backend/models/src/erp_models/records/**`, `backend/models/src/erp_models/records/agent/evaluation_case.py`, `backend/models/src/erp_models/records/agent/exceptions/**`, `backend/models/src/erp_models/records/agent/quality_totals.py`, `backend/models/src/erp_models/records/request/intake/exceptions/**`, `backend/models/src/erp_models/records/request/intake/filing.py`, `backend/models/src/erp_models/records/request/intake/query.py`, `backend/models/src/erp_models/records/request/vote/exceptions/**`, `backend/models/src/erp_models/records/request/vote/tally.py`, `backend/models/src/erp_models/schema/requests/**`, `backend/models/tests/base/**`, `backend/models/tests/configuration/copy/test_copies.py`, `backend/models/tests/configuration/github/test_vulnerability_case.py`, `backend/models/tests/configuration/platform/**`, `backend/models/tests/configuration/request/test_intake.py`, `backend/models/tests/configuration/request/test_status.py`, `backend/models/tests/ids/test_company_id.py`, `backend/models/tests/layout/test_stored_text.py`, `backend/models/tests/paging/test_listing_counts.py`, `backend/models/tests/paging/test_listing_query.py`, `backend/models/tests/records/agent/test_evaluation_case.py`, `backend/models/tests/records/agent/test_quality_totals.py`, `backend/models/tests/records/request/intake/test_filing.py`, `backend/models/tests/records/request/intake/test_query.py`, `backend/models/tests/records/request/vote/test_tally.py`, `backend/models/tests/schema/requests/copy/test_refresh.py`, `docs/technical/architecture/conventions.md`, `docs/technical/architecture/service-and-repository-layers.md`, `docs/technical/data/storage.md`, `infra/compose/.graphify/**`, `infra/compose/README.md`, `infra/compose/compose.yaml`, `infra/helm/.graphify/**`, `infra/helm/README.md`, `infra/helm/charts/devops/templates/database-statefulset.yaml`, `infra/helm/charts/devops/templates/deployment.yaml`, `infra/helm/charts/devops/values.yaml`, `pyproject.toml`, `tests/conventions/convention_scanner.py`, `tests/conventions/data_model/data_model_scanner.py`, `tests/conventions/data_model/database_table.py`, `tests/conventions/endpoint_repositories/endpoint_repository_scanner.py`, `tests/conventions/endpoint_repositories/test_endpoint_repositories.py`, `tests/conventions/endpoint_repositories/test_endpoint_repository_scanner.py`, `tests/conventions/file_stores/file_store_scanner.py`, `tests/conventions/file_stores/test_file_store_scanner.py`, `tests/conventions/file_stores/test_file_stores.py`, `tests/conventions/helpers.py`, `tests/conventions/logs/silent_functions/silent_function_scanner.py`, `tests/conventions/migration_files/test_migration_files.py`, `tests/conventions/sql_database/conftest.py`, `tests/conventions/sql_database/convention_database.py`, `tests/conventions/sql_database/sql_database_scanner.py`, `tests/conventions/sql_database/test_sql_database_scanner.py`, `tests/conventions/sql_database/test_sql_databases.py`, `tests/conventions/sql_queries/sql_query_scanner.py`, `tests/conventions/sql_queries/test_sql_queries.py`, `tests/conventions/sql_queries/test_sql_query_scanner.py`, `tests/conventions/sql_tables/service_tables.py`, `tests/conventions/sql_tables/sql_table_scanner.py`, `tests/conventions/sql_tables/test_sql_table_scanner.py`, `tests/conventions/sql_tables/test_sql_tables.py`, `tests/infra/compose/devops/**`, `tests/infra/helm/devops/**`, `uv.lock`

## 🧩 Shared files

Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the ticket must change it.

| File | Held by |
| --- | --- |
| `AGENT.md` | T1.53 |
| `backend/README.md` | free |
| `backend/shared/README.md` | free |
| `docs/technical/architecture/conventions.md` | T1.53 |
| `docs/technical/architecture/service-and-repository-layers.md` | T1.53 |
| `docs/technical/data/storage.md` | T1.53 |
| `frontend/README.md` | free |
| `frontend/packages/README.md` | free |
| `infra/README.md` | free |
| `package.json` | free |
| `packs/README.md` | free |
| `pnpm-lock.yaml` | free |
| `pnpm-workspace.yaml` | free |
| `pyproject.toml` | T1.53 |
| `uv.lock` | T1.53 |

The other 33 page(s) of `docs/technical/` are free.

## 📁 Folders at or near the folder limit (AGENT.md, File shape)

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops, backend/models, backend/shared/common-storage-lib, backend/shared/metering, backend/shared/outbox, docs, infra/compose, infra/helm, tests/conventions). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/devops/src/erp_devops/api` | 4 of 5 | none |
| `backend/devops/src/erp_devops/api/exception_handlers` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/bases` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/factories` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/platform` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/request/exceptions` | 5 of 5 | none |
| `backend/devops/src/erp_devops/storage/tables/agent/run` | 4 of 5 | none |
| `backend/devops/src/erp_devops/storage/tables/copy/masked` | 5 of 5 | none |
| `backend/devops/tests/api` | 4 of 5 | none |
| `backend/devops/tests/api/a2a_agent` | 5 of 5 | none |
| `backend/devops/tests/api/assistant_mcp_server` | 5 of 5 | none |
| `backend/devops/tests/api/request_context` | 4 of 5 | none |
| `backend/devops/tests/api/tool_runner` | 5 of 5 | none |
| `backend/devops/tests/api/v1/agent/devops_agent` | 4 of 5 | none |
| `backend/devops/tests/api/v1/github/vulnerability_case` | 5 of 5 | none |
| `backend/devops/tests/api/v1/request/request` | 5 of 5 | none |
| `backend/devops/tests/api/v1/request/status` | 5 of 5 | none |
| `backend/devops/tests/api/v1/request/status/customer` | 4 of 5 | none |
| `backend/devops/tests/api/v1/request/vote` | 4 of 5 | none |
| `backend/devops/tests/api/v1/spend/budget` | 4 of 5 | none |
| `backend/devops/tests/boundary` | 4 of 5 | none |
| `backend/devops/tests/conf` | 5 of 5 | none |
| `backend/devops/tests/performance` | 5 of 5 | none |
| `backend/devops/tests/service/agent/devops_agent/devops_agent` | 5 of 5 | none |
| `backend/devops/tests/service/bases` | 5 of 5 | none |
| `backend/devops/tests/service/copy/copy` | 4 of 5 | none |
| `backend/devops/tests/service/github/user/ticket/ticket` | 5 of 5 | none |
| `backend/devops/tests/service/github/vulnerability_case` | 5 of 5 | none |
| `backend/devops/tests/service/jobs` | 4 of 5 | none |
| `backend/devops/tests/service/request/request` | 4 of 5 | none |
| `backend/devops/tests/service/request/request/creation` | 5 of 5 | none |
| `backend/devops/tests/service/request/status` | 5 of 5 | none |
| `backend/devops/tests/service/request/status/customer` | 4 of 5 | none |
| `backend/devops/tests/service/request/vote` | 5 of 5 | none |
| `backend/devops/tests/service/spend/budget/budget` | 5 of 5 | none |
| `backend/devops/tests/service/spend/cost` | 5 of 5 | none |
| `backend/devops/tests/storage/agent/devops_agent/devops_agent` | 5 of 5 | none |
| `backend/devops/tests/storage/bases/database` | 4 of 5 | none |
| `backend/devops/tests/storage/copy/company_source` | 4 of 5 | none |
| `backend/devops/tests/storage/copy/copy` | 5 of 5 | none |
| `backend/devops/tests/storage/github/user/ticket/ticket` | 5 of 5 | none |
| `backend/devops/tests/storage/github/vulnerability/case` | 5 of 5 | none |
| `backend/devops/tests/storage/github/vulnerability/vulnerability` | 5 of 5 | none |
| `backend/devops/tests/storage/platform/audit` | 5 of 5 | none |
| `backend/devops/tests/storage/request/request` | 5 of 5 | none |
| `backend/devops/tests/storage/request/status` | 5 of 5 | none |
| `backend/devops/tests/storage/request/vote` | 4 of 5 | none |
| `backend/devops/tests/storage/spend/budget/budget` | 5 of 5 | none |
| `backend/devops/tests/support/postgres` | 4 of 5 | none |
| `backend/devops/tests/support/stand_in` | 5 of 5 | none |
| `backend/models/src/erp_models/base` | 5 of 5 | none |
| `backend/models/src/erp_models/configuration` | 4 of 5 | none |
| `backend/models/src/erp_models/configuration/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/configuration/platform` | 4 of 5 | none |
| `backend/models/src/erp_models/configuration/platform/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/context` | 5 of 5 | none |
| `backend/models/src/erp_models/context/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/exceptions/errors` | 5 of 5 | none |
| `backend/models/src/erp_models/ids` | 4 of 5 | none |
| `backend/models/src/erp_models/ids/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/outputs/contract` | 4 of 5 | none |
| `backend/models/src/erp_models/paging` | 5 of 5 | none |
| `backend/models/src/erp_models/paging/exceptions` | 5 of 5 | none |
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
| `backend/models/tests/base` | 5 of 5 | none |
| `backend/models/tests/context` | 5 of 5 | none |
| `backend/models/tests/ids` | 4 of 5 | none |
| `backend/models/tests/outputs/contract` | 4 of 5 | none |
| `backend/models/tests/paging` | 5 of 5 | none |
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
| `backend/shared/metering/tests/service/metering/metering_client` | 4 of 5 | none |
| `backend/shared/outbox/tests/service/outbox_relay` | 5 of 5 | none |
| `backend/shared/outbox/tests/storage/postgres/postgres_outbox` | 5 of 5 | none |
| `tests/conventions` | 5 of 5 | none |
| `tests/conventions/data_model` | 5 of 5 | none |
| `tests/conventions/harness` | 5 of 5 | none |
| `tests/conventions/layouts` | 5 of 5 | none |
| `tests/conventions/loggers` | 4 of 5 | none |
| `tests/conventions/logs/case_logs` | 4 of 5 | none |
| `tests/conventions/logs/endpoint_logs` | 4 of 5 | none |
| `tests/conventions/logs/entry_logs` | 4 of 5 | none |
| `tests/conventions/logs/logger_files` | 4 of 5 | none |
| `tests/conventions/logs/raise_logs` | 4 of 5 | none |
| `tests/conventions/logs/silent_functions` | 4 of 5 | none |
| `tests/conventions/scanner` | 5 of 5 | none |
| `tests/conventions/shapes` | 4 of 5 | none |
| `tests/conventions/sql_database` | 4 of 5 | none |
| `tests/conventions/sql_tables` | 4 of 5 | none |
| `tests/conventions/typing` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.53

Commits on `feature/tickets`: `ecdb03e2b` T1.53: The DevOps service's data in PostgreSQL.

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
  - `def refuse_nul_text(request: Request) -> None`
  - `def get_company(request: Request) -> CompanyId`
  - `def get_run_id(run_id: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId`
  - `def get_reference(reference: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId`
  - `def get_voter(logger: Annotated[Logger, Depends(get_logger)], voter: Annotated[Optional[str], Query(alias='company', description='The voting company to keep.')]=None) -> Optional[CompanyId]`
  - `def get_audit_query(logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str]=None, request: Optional[int]=None, run_id: Optional[str]=None, since: Optional[str]=None, until: Optional[str]=None, offset: int=0, limit: int=50) -> AuditQuery`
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
- `erp_devops.api.lifespan`: class `AppLifespan`
  - `def __init__(self, mcp_server: Optional[MountedApp]=None, jobs: Optional[List[AsyncRunnable]]=None, mounted: Optional[List[MountedApp]]=None, logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, application: FastAPI) -> AsyncIterator[None]`
- `erp_devops.api.request_context.request_context`: class `RequestContextMiddleware`
  - `REQUEST_HEADER: ClassVar[str]`
  - `COMPANY_HEADER: ClassVar[str]`
  - `STATE_KEY: ClassVar[str]`
  - `ACCEPTED_PATTERN: ClassVar[str]`
  - `def __init__(self, app: ASGIApp, logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None`
- `erp_devops.api.request_context.request_context_error`: class `RequestContextErrorHandler`
  - `DEFAULT_BODY: ClassVar[str]`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, request: Request, error: Exception) -> Response`
- `erp_devops.api.tool_runner.tool_runner`: class `ToolRunner`
  - `ROLE_HEADER: ClassVar[str]`
  - `COMPANY_HEADER: ClassVar[str]`
  - `REQUEST_HEADER: ClassVar[str]`
  - `BASE_URL: ClassVar[str]`
  - `BODY_ARGUMENT: ClassVar[str]`
  - `CONFIRMED_ARGUMENT: ClassVar[str]`
  - `REFUSED_STATUSES: ClassVar[Tuple[int, ...]]`
  - `INVALID_STATUSES: ClassVar[Tuple[int, ...]]`
  - `REF_PREFIX: ClassVar[str]`
  - `DEFS_PREFIX: ClassVar[str]`
  - `def __init__(self, application: FastAPI, catalog: AssistantToolCatalog, logger: Optional[Logger]=None) -> None`
  - `def description(self, tool: AssistantTool) -> str`
  - `def input_schema(self, tool: AssistantTool) -> ToolInputSchema`
  - `async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome`
- `erp_devops.api.v1.agent.devops_agent`: functions
  - `async def record_run(payload: Annotated[DevOpsAgentRun, Body(description='The record of one agent run.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> DevOpsAgentRun`
  - `async def list_runs(request: Annotated[int, Query(description='The request number.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[DevOpsAgentRun]`
  - `async def authorise_read(payload: Annotated[ReadRequest, Body(description='The read an agent asks to make.')], response: Response, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> AuditEntry`
  - `async def get_run(run_id: Annotated[RecordId, Depends(get_run_id)], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> DevOpsAgentRun`
  - `async def change_right(body: Annotated[RightChange, Body()], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> DevOpsAgentRight`
  - `async def list_rights(repository: Annotated[str, Query()], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[DevOpsAgentRight]`
- `erp_devops.api.v1.spend.budget`: functions
  - `async def set_budget(request: Request, request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], payload: Annotated[BudgetSetting, Body(description='The budget: its amount in euros.')], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> BudgetVersion`
  - `async def budget(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> BudgetStatus`
  - `async def run_admission(request_id: Annotated[int, Path(ge=RequestBudget.REQUEST_MIN, description='The request number.')], kind: Annotated[str, Query(pattern='^[A-Za-z0-9][A-Za-z0-9._-]*$', description='The kind of work the run would do.')], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RunAdmission`
  - `async def notices(budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)], page: Annotated[int, Query(ge=1, description='The page, from the first.')]=1, size: Annotated[int, Query(ge=1, le=200, description='How many notices a page holds.')]=50) -> BudgetNoticePage`
- `erp_devops.service.agent.devops_agent`: class `DevOpsAgentService(AuditingService[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int])`
  - `def __init__(self, database: Database, devops_agent_repository: Optional[DevOpsAgentRepository]=None, audit_repository: Optional[AuditRepository]=None, logger: Optional[Logger]=None) -> None`
  - `async def decide_read(self, repository: str, run_customer_ref: Optional[RecordId], target: ReadTarget, target_customer_ref: Optional[RecordId]) -> AuditDecision`
  - `async def decide_write(self, repository: str, kind: WriteKind) -> AuditDecision`
  - `async def authorise(self, request: ReadRequest) -> AuditEntry`
  - `async def get(self, key: RecordId) -> Optional[DevOpsAgentRun]`
  - `async def create(self, payload: DevOpsAgentRun) -> DevOpsAgentRun`
  - `async def update(self, key: RecordId, change: NoPayload) -> DevOpsAgentRun`
  - `async def delete(self, key: RecordId) -> None`
  - `async def list(self, query: int) -> List[DevOpsAgentRun]`
  - `async def rights(self, repository: str) -> List[DevOpsAgentRight]`
  - `async def right(self, key: Tuple[str, AgentPermission]) -> Optional[DevOpsAgentRight]`
  - `async def change_right(self, change: RightChange) -> DevOpsAgentRight`
- `erp_devops.service.agent.kpi_calculator`: class `KpiCalculator`
  - `SECONDS_PER_HOUR: ClassVar[float]`
  - `PERCENT: ClassVar[float]`
  - `def __init__(self, config: QualityConfig, logger: Optional[Logger]=None) -> None`
  - `def figures(self, totals: QualityTotals) -> List[KpiFigure]`
- `erp_devops.service.agent.quality`: class `QualityService(BaseService[QualityReport, None, NoPayload, NoPayload, NoPayload])`
  - `def __init__(self, config: QualityConfig, database: Database, devops_agent_repository: Optional[DevOpsAgentRepository]=None, logger: Optional[Logger]=None) -> None`
  - `async def report(self, period_from: datetime, period_to: datetime) -> QualityReport`
  - `async def create(self, payload: NoPayload) -> QualityReport`
  - `async def get(self, key: None) -> Optional[QualityReport]`
  - `async def update(self, key: None, change: NoPayload) -> QualityReport`
  - `async def delete(self, key: None) -> None`
  - `async def list(self, query: NoPayload) -> ListPage`
- `erp_devops.service.bases.auditing`: class `AuditingService(BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT])`
  - `MILLISECONDS_BITS: ClassVar[int]`
  - `def __init__(self, audit: AuditRepository, logger: Optional[Logger]=None) -> None`
- `erp_devops.service.bases.base`: class `BaseService(EntityOperations[ResourceT, KeyT, CreateT, ChangeT, QueryT, ListPage])`
  - `async def get(self, key: KeyT) -> Optional[ResourceT]`
- `erp_devops.service.bases.user_issue`: class `UserIssueService(PagedService[ResourceT, KeyT, CreateT, ChangeT, QueryT])`
  - `user_tickets: UserTicketRepository`
  - `requests: RequestRepository`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
- `erp_devops.service.copy.copy`: class `CopyService(BaseService[JsonValue, RecordId, NoPayload, NoPayload, NoPayload])`
  - `def __init__(self, config: CopiesConfig, database: Database, copy_repository: Optional[CopyRepository]=None, company_source_repository: Optional[CompanySourceRepository]=None, masker: Optional[Masker]=None, guard: Optional[HealthDataGuard]=None, logger: Optional[Logger]=None) -> None`
  - `def refresh_factory(self, run_id: RecordId, company_id: CompanyId) -> CopyRefreshJobFactory`
  - `async def get(self, run_id: RecordId, tool: str, company_id: CompanyId, page: Optional[str]=None) -> JsonValue`
  - `async def create(self, payload: NoPayload) -> JsonValue`
  - `async def update(self, key: RecordId, change: NoPayload) -> JsonValue`
  - `async def delete(self, key: RecordId) -> None`
  - `async def list(self, query: NoPayload) -> ListPage`
  - `async def copy_of(self, run_id: RecordId) -> MaskedCopy`
- `erp_devops.service.factories.database_job`: class `DatabaseJobFactory(RunnableFactory[DatabaseJob])`
  - `def __init__(self, config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger]=None) -> None`
  - `def create(self) -> DatabaseJob`
- `erp_devops.service.github.user.feature`: class `UserFeatureService(UserIssueService[UserFeatureItem, int, NoPayload, NoPayload, IssueFilter])`
  - `VIEWS: ClassVar[Tuple[ReadView, ...]]`
  - `FACETS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, database: Database, user_tickets: Optional[UserTicketRepository]=None, requests: Optional[RequestRepository]=None, logger: Optional[Logger]=None) -> None`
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
  - `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, database: Database, user_tickets: Optional[UserTicketRepository]=None, requests: Optional[RequestRepository]=None, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: NoPayload) -> UserTicketDetail`
- … 1200 more line(s) left out: read the files above.

### T1.54

Commits on `origin/develop`: `cb1369400` T1.54: The event outbox and the metering in PostgreSQL.

- `erp_models.testing.postgres.exceptions`: re-exports `SEInvalidPostgresConnectionException`, `SEInvalidPostgresServerConfigException`, `SEPostgresConnectionInvalidDatabase`, `SEPostgresConnectionInvalidHost`, `SEPostgresConnectionInvalidPort`, `SEPostgresConnectionInvalidUser`, `SEPostgresServerConfigInvalidDatabase`, `SEPostgresServerConfigInvalidStartTimeoutS`, `SEPostgresServerConfigInvalidUser`, `SEPostgresTestServerError`, `SEPostgresTestServerNotStartedError`, `SEPostgresTestServerStartFailedError`
- `erp_models.testing.postgres.exceptions.postgres_server_config_exceptions`: class `SEInvalidPostgresServerConfigException(Exception)`; class `SEPostgresServerConfigInvalidDatabase(SEInvalidPostgresServerConfigException)`; class `SEPostgresServerConfigInvalidStartTimeoutS(SEInvalidPostgresServerConfigException)`; class `SEPostgresServerConfigInvalidUser(SEInvalidPostgresServerConfigException)`
- `erp_models.testing.postgres.exceptions.postgres_test_server_errors`: class `SEPostgresTestServerError(Exception)`; class `SEPostgresTestServerNotStartedError(SEPostgresTestServerError)`; class `SEPostgresTestServerStartFailedError(SEPostgresTestServerError)`
- `erp_models.testing.postgres.server_config`: class `PostgresServerConfig(BaseModel)`
  - `START_TIMEOUT_S_MIN: ClassVar[float]`
  - `START_TIMEOUT_S_MAX: ClassVar[float]`
  - `database: str`
  - `user: str`
  - `start_timeout_s: float`
- `erp_metering.storage.usage_event.usage_event_writer`: class `UsageEventWriter`
  - `def __init__(self, outbox: OutboxStore[Connection], logger: Optional[Logger]=None) -> None`
  - `async def write(self, event: UsageEvent) -> None`
- `erp_outbox.service.factories.postgres.postgres_relay`: class `PostgresRelayFactory(RelayFactory)`
  - `def __init__(self, database_url: str, schema: str, publisher: Publisher, batch_size: int=OutboxRelay.BATCH_SIZE, retention_days: int=OutboxRelay.RETENTION_DAYS, logger: Optional[Logger]=None) -> None`
  - `def create(self) -> OutboxRelay`
- `erp_outbox.service.outbox_relay.outbox_relay`: class `OutboxRelay(Runnable)`
  - `BATCH_SIZE: ClassVar[int]`
  - `RETENTION_DAYS: ClassVar[int]`
  - `def __init__(self, store: OutboxStore[ConnectionT], publisher: Publisher, batch_size: int=BATCH_SIZE, retention_days: int=RETENTION_DAYS, logger: Optional[Logger]=None) -> None`
  - `def initialize(self) -> None`
  - `def run(self) -> None`
  - `def close(self) -> None`
- `erp_outbox.storage.outbox`: class `OutboxStore(ABC)`
  - `def connect(self) -> ConnectionT`
  - `def disconnect(self, connection: ConnectionT) -> None`
  - `def create_table(self, connection: ConnectionT) -> None`
  - `def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None`
  - `def lock(self, connection: ConnectionT) -> bool`
  - `def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]`
  - `def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None`
  - `def delete_published(self, connection: ConnectionT, retention_days: int) -> int`
  - `def commit(self, connection: ConnectionT) -> None`
  - `def close(self) -> None`
- `erp_outbox.storage.outbox_event.outbox_event`: class `OutboxEvent(NamedTuple)`
  - `sequence: int`
  - `envelope: EventEnvelope`
- `erp_outbox.storage.outbox_event.outbox_event_table`: class `OutboxEventTable`
  - `NAME: ClassVar[str]`
  - `def __init__(self, schema: str) -> None`
- `erp_outbox.storage.postgres.postgres_outbox`: class `PostgresOutboxStore(OutboxStore[sqlalchemy.Connection])`
  - `DRIVER: ClassVar[str]`
  - `ISOLATION_LEVEL: ClassVar[str]`
  - `def __init__(self, database_url: str, schema: str, logger: Optional[Logger]=None) -> None`
  - `def connect(self) -> sqlalchemy.Connection`
  - `def disconnect(self, connection: sqlalchemy.Connection) -> None`
  - `def close(self) -> None`
  - `def create_table(self, connection: sqlalchemy.Connection) -> None`
  - `def add(self, connection: sqlalchemy.Connection, envelope: EventEnvelope) -> None`
  - `def lock(self, connection: sqlalchemy.Connection) -> bool`
  - `def pending(self, connection: sqlalchemy.Connection, limit: int) -> List[OutboxEvent]`
  - `def mark_published(self, connection: sqlalchemy.Connection, sequences: List[int]) -> None`
  - `def delete_published(self, connection: sqlalchemy.Connection, retention_days: int) -> int`
  - `def commit(self, connection: sqlalchemy.Connection) -> None`
- `erp_testing.factories.postgres.postgres_container`: class `PostgresContainerFactory(HelperFactory[PostgresContainer])`
  - `COMPOSE_PATH: ClassVar[Path]`
  - `def __init__(self, config: PostgresServerConfig, logger: Optional[Logger]=None) -> None`
  - `def create(self) -> PostgresContainer`
- `erp_testing.plugin.testing_plugin`: class `TestingPlugin`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `def stand_in_server(self) -> Iterator[StandInServer]`
  - `def postgres_server(self) -> Iterator[PostgresContainer]`
  - `def synthetic_catalog(self) -> SyntheticCatalog`
  - `def company_builder(self, synthetic_catalog: SyntheticCatalog) -> CompanyBuilder`
  - `def user_builder(self, synthetic_catalog: SyntheticCatalog, company_builder: CompanyBuilder) -> UserBuilder`
  - `def company_context(self, user_builder: UserBuilder) -> Iterator[SyntheticCompanyContext]`
  - `def log_capture(self) -> Iterator[LogCapture]`
- `erp_testing.postgres.postgres_container`: class `PostgresContainer(Runnable)`
  - `HOST: ClassVar[str]`
  - `CONTAINER_PORT: ClassVar[int]`
  - `MEMORY: ClassVar[str]`
  - `COMMAND_TIMEOUT_S: ClassVar[float]`
  - `POLL_INTERVAL_S: ClassVar[float]`
  - `def __init__(self, config: PostgresServerConfig, image: str, initdb_args: str='', logger: Optional[Logger]=None) -> None`
  - `@property def connection(self) -> PostgresConnection`
  - `def initialize(self) -> None`
  - `def run(self) -> None`
  - `def close(self) -> None`
