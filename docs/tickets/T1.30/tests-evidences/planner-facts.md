# 🧭 Planner facts: T1.30

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `dc0e7f06c` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket wait for its holder: plan around them.

- **T1.32** (open): `frontend/README.md`, `frontend/devops/.graphify/GRAPH_REPORT.md`, `frontend/devops/.graphify/graph.svg`, `frontend/devops/README.md`, `frontend/devops/e2e/fixtures/work.ts`, `frontend/devops/e2e/intake/report-a-bug.e2e.ts`, `frontend/devops/e2e/work/bugs/fix-pull-request.e2e.ts`, `frontend/devops/e2e/work/bugs/product-ticket.e2e.ts`, `frontend/devops/e2e/work/bugs/reproduce.e2e.ts`, `frontend/devops/e2e/work/bugs/root-cause.e2e.ts`, `frontend/devops/e2e/work/feature-requests/spec-checks.e2e.ts`, `frontend/devops/e2e/work/feature-requests/spec-pull-request.e2e.ts`, `frontend/devops/e2e/work/feature-requests/specs-feature.e2e.ts`, `frontend/devops/e2e/work/feature-requests/study.e2e.ts`, `frontend/devops/e2e/work/lists/agent-pull-requests.e2e.ts`, `frontend/devops/e2e/work/lists/agent-tickets.e2e.ts`, `frontend/devops/e2e/work/lists/reproductions.e2e.ts`, `frontend/devops/e2e/work/lists/spec-check-reports.e2e.ts`, `frontend/devops/e2e/work/lists/specs-features.e2e.ts`, `frontend/devops/e2e/work/lists/study-notes.e2e.ts`, `frontend/devops/src/api/work/workClient.ts`, `frontend/devops/src/api/work/workTypes.ts`, `frontend/devops/src/locales/work/work.en.json`, `frontend/devops/src/locales/work/work.fr.json`, `frontend/devops/src/navigation/items.ts`, `frontend/devops/src/router/routes.ts`, `frontend/devops/src/shell/AppShell.vue`, `frontend/devops/src/views/work/bugs/FixPullRequestView.vue`, `frontend/devops/src/views/work/bugs/ProductTicketView.vue`, `frontend/devops/src/views/work/bugs/ReproduceView.vue`, `frontend/devops/src/views/work/bugs/RootCauseView.vue`, `frontend/devops/src/views/work/featureRequests/SpecChecksView.vue`, `frontend/devops/src/views/work/featureRequests/SpecPullRequestView.vue`, `frontend/devops/src/views/work/featureRequests/SpecsFeatureView.vue`, `frontend/devops/src/views/work/featureRequests/StudyView.vue`, `frontend/devops/src/views/work/lists/AgentPullRequestsListView.vue`, `frontend/devops/src/views/work/lists/AgentTicketsListView.vue`, `frontend/devops/src/views/work/lists/ReproductionsListView.vue`, `frontend/devops/src/views/work/lists/SpecCheckReportsListView.vue`, `frontend/devops/src/views/work/lists/SpecsFeaturesListView.vue`, `frontend/devops/src/views/work/lists/StudyNotesListView.vue`, `frontend/devops/src/work/MaskedText.vue`, `frontend/devops/src/components/shared/StateBadge.vue`, `frontend/devops/src/work/WorkListView.vue`, `frontend/devops/src/work/WorkScreenFrame.vue`, `frontend/devops/src/work/boardStatus.ts`, `frontend/devops/src/network/useOnline.ts`, `frontend/devops/src/work/workListTypes.ts`, `frontend/devops/tests/api/work/standInConsole.ts`, `frontend/devops/tests/api/work/workClient.test.ts`, `frontend/devops/tests/work/MaskedText.spec.ts`, `frontend/devops/tests/components/shared/StateBadge.spec.ts`, `frontend/devops/tests/work/WorkListView.spec.ts`, `frontend/devops/tests/work/WorkScreenFrame.spec.ts`, `frontend/devops/tests/work/boardStatus.spec.ts`, `frontend/devops/tests/work/useOnline.spec.ts`, `pnpm-lock.yaml`

## 🧩 Shared files

Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the ticket must change it.

| File | Held by |
| --- | --- |
| `backend/README.md` | free |
| `backend/shared/README.md` | free |
| `frontend/README.md` | T1.32 |
| `frontend/packages/README.md` | free |
| `infra/README.md` | free |
| `package.json` | free |
| `packs/README.md` | free |
| `pnpm-lock.yaml` | T1.32 |
| `pnpm-workspace.yaml` | free |
| `pyproject.toml` | free |
| `uv.lock` | free |

The other 34 page(s) of `docs/technical/` are free.

## 📁 Folders at or near the folder limit (AGENT.md, File shape)

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops, frontend/devops). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/devops/src/erp_devops/api` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/audit` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/budgets` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/budgets/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/copies` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/copies/api` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/copies/api/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/costs` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/costs/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/github` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/github/exceptions` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/intake` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/intake/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/quality` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/quality/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/runs` | 5 of 5 | none |
| `backend/devops/src/erp_devops/models/runs/exceptions` | 4 of 5 | none |
| `backend/devops/src/erp_devops/models/triage` | 4 of 5 | none |
| `backend/devops/tests/api` | 4 of 5 | none |
| `backend/devops/tests/api/v1/intake/requests` | 4 of 5 | none |
| `backend/devops/tests/boundary` | 4 of 5 | none |
| `backend/devops/tests/conf` | 5 of 5 | none |
| `backend/devops/tests/entities` | 5 of 5 | none |
| `backend/devops/tests/models/audit` | 4 of 5 | none |
| `backend/devops/tests/models/budgets` | 5 of 5 | none |
| `backend/devops/tests/models/copies` | 5 of 5 | none |
| `backend/devops/tests/models/copies/api` | 4 of 5 | none |
| `backend/devops/tests/models/costs` | 4 of 5 | none |
| `backend/devops/tests/models/github` | 4 of 5 | none |
| `backend/devops/tests/models/intake` | 5 of 5 | none |
| `backend/devops/tests/models/quality` | 5 of 5 | none |
| `backend/devops/tests/models/runs` | 5 of 5 | none |
| `backend/devops/tests/models/triage` | 4 of 5 | none |
| `backend/devops/tests/service/audit` | 4 of 5 | none |
| `backend/devops/tests/service/costs` | 4 of 5 | none |
| `backend/devops/tests/service/quality` | 5 of 5 | none |
| `backend/devops/tests/service/request/request_service/creation` | 5 of 5 | none |
| `backend/devops/tests/service/triage/triage_service` | 5 of 5 | none |
| `backend/devops/tests/service/user_ticket/user_ticket_service` | 4 of 5 | none |
| `backend/devops/tests/storage/copy/copy_repository` | 5 of 5 | none |
| `backend/devops/tests/storage/request/request_repository` | 5 of 5 | none |
| `backend/devops/tests/storage/user_ticket/user_ticket_repository` | 5 of 5 | none |
| `backend/devops/tests/support/stand_in` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.20

Commits on `origin/develop`: `2d949225f` T1.20: Masked copy and its MCP server.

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
  - `def __init__(self, logger: Optional[Logger]=None, mcp_server: Optional[CopyMcpServer]=None) -> None`
  - `async def __call__(self, application: FastAPI) -> AsyncIterator[None]`
- `erp_devops.api.copy_mcp_servers.copy_mcp_server`: class `CopyMcpServer`
  - `RUN_HEADER: ClassVar[str]`
  - `UNKNOWN_COMPANY: ClassVar[str]`
  - `def __init__(self, read_service: CopyReadService, logger: Optional[Logger]=None) -> None`
  - `def run_of_request(self) -> str`
  - `def serve(self, tool: CopyTool, company_id: str, page: Optional[str]=None) -> str`
  - `def copy_status(self, company_id: str) -> str`
  - `def copy_logs(self, company_id: str) -> str`
  - `def copy_events(self, company_id: str) -> str`
  - `def copy_metrics(self, company_id: str) -> str`
  - `def copy_browse(self, company_id: str, page: Optional[str]=None) -> str`
  - `def asgi_app(self) -> ASGIApp`
  - `def lifespan(self) -> AbstractAsyncContextManager[None]`
  - `async def call_tool(self, name: str, arguments: Dict[str, JsonValue]) -> Sequence[ContentBlock]`
- `erp_devops.api.v1.copies.copy_router`: class `CopiesRouter`
  - `PREFIX: ClassVar[str]`
  - `SERVER_NAME: ClassVar[str]`
  - `RUN_HEADER: ClassVar[str]`
  - `MCP_PATH: ClassVar[str]`
  - `NOT_FOUND_CAUSE: ClassVar[str]`
  - `def __init__(self, services: CopyServices, logger: Optional[Logger]=None) -> None`
  - `def summary_of(self, copy: MaskedCopy) -> JSONResponse`
  - `@property def router(self) -> APIRouter`
  - `async def refresh(self, payload: Annotated[Dict[str, JsonValue], Body(description='The company and run to copy.')]) -> JSONResponse`
  - `async def status(self, run_id: str) -> JSONResponse`
  - `async def mcp_config(self, run_id: str, request: Request) -> JSONResponse`
- `erp_devops.lifecycle.factories.runnable_factory`: class `RunnableFactory(ABC)`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `def create(self) -> RunnableT`
- `erp_devops.lifecycle.runnables.async_runnable`: class `AsyncRunnable(ABC)`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `async def initialize(self) -> None`
  - `async def run(self) -> None`
  - `async def close(self) -> None`
  - `async def execute(self) -> None`
- `erp_devops.lifecycle.runnables.runnable`: class `Runnable(ABC)`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `def initialize(self) -> None`
  - `def run(self) -> None`
  - `def close(self) -> None`
  - `def execute(self) -> None`
- `erp_devops.models.copies_configs.copies_config`: class `CopiesConfig(BaseModel)`
  - `SECTOR_PATTERN: ClassVar[str]`
  - `source_dir: Path`
  - `copies_dir: Path`
  - `audit_path: Path`
  - `masking_catalog_path: Path`
  - `health_data_sectors: List[str]`
  - `hds_certified_path: bool`
- `erp_devops.models.config.copies.exceptions`: re-exports `SECopiesConfigInvalidAuditPath`, `SECopiesConfigInvalidCopiesDir`, `SECopiesConfigInvalidHdsCertifiedPath`, `SECopiesConfigInvalidHealthDataSectors`, `SECopiesConfigInvalidMaskingCatalogPath`, `SECopiesConfigInvalidSourceDir`, `SEInvalidCopiesConfigException`
- `erp_devops.models.copies_configs.exceptions.copies_config_exceptions`: class `SEInvalidCopiesConfigException(Exception)`; class `SECopiesConfigInvalidAuditPath(SEInvalidCopiesConfigException)`; class `SECopiesConfigInvalidCopiesDir(SEInvalidCopiesConfigException)`; class `SECopiesConfigInvalidHdsCertifiedPath(SEInvalidCopiesConfigException)`; class `SECopiesConfigInvalidHealthDataSectors(SEInvalidCopiesConfigException)`; class `SECopiesConfigInvalidMaskingCatalogPath(SEInvalidCopiesConfigException)`; class `SECopiesConfigInvalidSourceDir(SEInvalidCopiesConfigException)`
- `erp_devops.models.devops_configs.devops_config`: class `DevopsConfig(BaseModel)`
  - `intake: IntakeConfig`
  - `github: GithubAppConfig`
  - `triage_targets: TriageTargetsConfig`
  - `store: StoreConfig`
  - `copies: CopiesConfig`
  - `budgets: BudgetsConfig`
  - `quality: QualityConfig`
- `erp_devops.models.copies.api.copy_summary`: class `CopySummary(BaseModel)`
  - `run_id: str`
  - `company_id: str`
  - `state: CopyState`
  - `refreshed_at: datetime`
- `erp_devops.models.copies.api.exceptions`: re-exports `SECopySummaryInvalidCompanyId`, `SECopySummaryInvalidRefreshedAt`, `SECopySummaryInvalidRunId`, `SECopySummaryInvalidState`, `SEInvalidCopySummaryException`, `SEInvalidMcpConfigException`, `SEInvalidMcpServerEntryException`, `SEInvalidRefreshRequestException`, `SEMcpConfigInvalidMcpServers`, `SEMcpServerEntryInvalidHeaders`, `SEMcpServerEntryInvalidType`, `SEMcpServerEntryInvalidUrl`, `SERefreshRequestInvalidCompanyId`, `SERefreshRequestInvalidRunId`
- `erp_devops.models.copies.api.exceptions.copy_summary_exceptions`: class `SEInvalidCopySummaryException(Exception)`; class `SECopySummaryInvalidCompanyId(SEInvalidCopySummaryException)`; class `SECopySummaryInvalidRefreshedAt(SEInvalidCopySummaryException)`; class `SECopySummaryInvalidRunId(SEInvalidCopySummaryException)`; class `SECopySummaryInvalidState(SEInvalidCopySummaryException)`
- `erp_devops.models.mcp_configs.exceptions.mcp_config_exceptions`: class `SEInvalidMcpConfigException(Exception)`; class `SEMcpConfigInvalidMcpServers(SEInvalidMcpConfigException)`
- `erp_devops.models.mcp_server_entries.exceptions.mcp_server_entry_exceptions`: class `SEInvalidMcpServerEntryException(Exception)`; class `SEMcpServerEntryInvalidHeaders(SEInvalidMcpServerEntryException)`; class `SEMcpServerEntryInvalidType(SEInvalidMcpServerEntryException)`; class `SEMcpServerEntryInvalidUrl(SEInvalidMcpServerEntryException)`
- `erp_devops.models.refresh.exceptions.refresh_request_exceptions`: class `SEInvalidRefreshRequestException(Exception)`; class `SERefreshRequestInvalidCompanyId(SEInvalidRefreshRequestException)`; class `SERefreshRequestInvalidRunId(SEInvalidRefreshRequestException)`
- `erp_devops.models.mcp_configs.mcp_config`: class `McpConfig(BaseModel)`
  - `mcp_servers: Dict[str, McpServerEntry]`
- `erp_devops.models.mcp_server_entries.mcp_server_entry`: class `McpServerEntry(BaseModel)`
  - `TYPE_HTTP: ClassVar[str]`
  - `URL_SCHEMES: ClassVar[Tuple[str, ...]]`
  - `type: str`
  - `url: str`
  - `headers: Dict[str, str]`
- `erp_devops.models.refresh.refresh`: class `RefreshRequest(BaseModel)`
  - `run_id: str`
  - `company_id: str`
- `erp_devops.models.company_profiles.company_profile`: class `CompanyProfile(BaseModel)`
  - `COUNTRY_PATTERN: ClassVar[str]`
  - `SECTOR_PATTERN: ClassVar[str]`
  - `company_id: str`
  - `country: str`
  - `sectors: Optional[List[str]]`
- `erp_devops.models.company_snapshots.company_snapshot`: class `CompanySnapshot(BaseModel)`
  - `COUNTRY_PATTERN: ClassVar[str]`
  - `SECTOR_PATTERN: ClassVar[str]`
  - `company_id: str`
  - `country: str`
  - `sectors: Optional[List[str]]`
  - `records: Dict[str, List[Dict[str, JsonValue]]]`
  - `logs: List[str]`
  - `events: List[Dict[str, JsonValue]]`
  - `metrics: Dict[str, float]`
- `erp_devops.models.copies.copy_read`: class `CopyRead(BaseModel)`
  - `run_id: str`
  - `company_id: str`
  - `tool: str`
  - `outcome: ReadOutcome`
  - `read_at: datetime`
  - `reason: Optional[str]`
- `erp_devops.models.copies.enums`: class `CopyState(StrEnum)`; class `CopyTool(StrEnum)`; class `ReadOutcome(StrEnum)`
- `erp_devops.models.copies.exceptions`: re-exports `SECompanyProfileInvalidCompanyId`, `SECompanyProfileInvalidCountry`, `SECompanyProfileInvalidSectors`, `SECompanySnapshotInvalidCompanyId`, `SECompanySnapshotInvalidCountry`, `SECompanySnapshotInvalidEvents`, `SECompanySnapshotInvalidLogs`, `SECompanySnapshotInvalidMetrics`, `SECompanySnapshotInvalidRecords`, `SECompanySnapshotInvalidSectors`, `SECopyReadInvalidCompanyId`, `SECopyReadInvalidOutcome`, `SECopyReadInvalidReadAt`, `SECopyReadInvalidReason`, `SECopyReadInvalidRunId`, `SECopyReadInvalidTool`, `SECopyReadRefusalWithoutReason`, `SEInvalidCompanyProfileException`, `SEInvalidCompanySnapshotException`, `SEInvalidCopyReadException`, `SEInvalidMaskedCopyException`, `SEMaskedCopyContentNotReady`, `SEMaskedCopyInvalidCompanyId`, `SEMaskedCopyInvalidCountry`, `SEMaskedCopyInvalidEvents`, `SEMaskedCopyInvalidLogs`, `SEMaskedCopyInvalidMetrics`, `SEMaskedCopyInvalidRecords`, `SEMaskedCopyInvalidRefreshedAt`, `SEMaskedCopyInvalidRunId`, `SEMaskedCopyInvalidState`
- `erp_devops.models.company_profiles.exceptions.company_profile_exceptions`: class `SEInvalidCompanyProfileException(Exception)`; class `SECompanyProfileInvalidCompanyId(SEInvalidCompanyProfileException)`; class `SECompanyProfileInvalidCountry(SEInvalidCompanyProfileException)`; class `SECompanyProfileInvalidSectors(SEInvalidCompanyProfileException)`
- `erp_devops.models.company_snapshots.exceptions.company_snapshot_exceptions`: class `SEInvalidCompanySnapshotException(Exception)`; class `SECompanySnapshotInvalidCompanyId(SEInvalidCompanySnapshotException)`; class `SECompanySnapshotInvalidCountry(SEInvalidCompanySnapshotException)`; class `SECompanySnapshotInvalidEvents(SEInvalidCompanySnapshotException)`; class `SECompanySnapshotInvalidLogs(SEInvalidCompanySnapshotException)`; class `SECompanySnapshotInvalidMetrics(SEInvalidCompanySnapshotException)`; class `SECompanySnapshotInvalidRecords(SEInvalidCompanySnapshotException)`; class `SECompanySnapshotInvalidSectors(SEInvalidCompanySnapshotException)`
- `erp_devops.models.copies.exceptions.copy_read.copy_read_exceptions`: class `SEInvalidCopyReadException(Exception)`; class `SECopyReadInvalidCompanyId(SEInvalidCopyReadException)`; class `SECopyReadInvalidOutcome(SEInvalidCopyReadException)`; class `SECopyReadInvalidReadAt(SEInvalidCopyReadException)`; class `SECopyReadInvalidReason(SEInvalidCopyReadException)`; class `SECopyReadInvalidRunId(SEInvalidCopyReadException)`; class `SECopyReadInvalidTool(SEInvalidCopyReadException)`; class `SECopyReadRefusalWithoutReason(SEInvalidCopyReadException)`
- `erp_devops.models.masked_copies.exceptions.masked_copy_exceptions`: class `SEInvalidMaskedCopyException(Exception)`; class `SEMaskedCopyContentNotReady(SEInvalidMaskedCopyException)`; class `SEMaskedCopyInvalidCompanyId(SEInvalidMaskedCopyException)`; class `SEMaskedCopyInvalidCountry(SEInvalidMaskedCopyException)`; class `SEMaskedCopyInvalidEvents(SEInvalidMaskedCopyException)`; class `SEMaskedCopyInvalidLogs(SEInvalidMaskedCopyException)`; class `SEMaskedCopyInvalidMetrics(SEInvalidMaskedCopyException)`; class `SEMaskedCopyInvalidRecords(SEInvalidMaskedCopyException)`; class `SEMaskedCopyInvalidRefreshedAt(SEInvalidMaskedCopyException)`; class `SEMaskedCopyInvalidRunId(SEInvalidMaskedCopyException)`; class `SEMaskedCopyInvalidState(SEInvalidMaskedCopyException)`
- `erp_devops.models.masked_copies.masked_copy`: class `MaskedCopy(BaseModel)`
  - `COUNTRY_PATTERN: ClassVar[str]`
  - `run_id: str`
  - `company_id: str`
  - `country: str`
  - `state: CopyState`
  - `refreshed_at: datetime`
  - `records: Dict[str, List[Dict[str, JsonValue]]]`
  - `logs: List[str]`
  - `events: List[Dict[str, JsonValue]]`
  - `metrics: Dict[str, float]`
- `erp_devops.models.masking.exceptions`: re-exports `SEInvalidMaskingCatalogException`, `SEInvalidMaskingRulesException`, `SEMaskingCatalogInvalidCountries`, `SEMaskingCatalogInvalidMask`, `SEMaskingCatalogUnreadable`, `SEMaskingRulesInvalidPersonalDataFields`, `SEMaskingRulesInvalidSecretFields`, `SEMaskingRulesInvalidTextPatterns`
- `erp_devops.models.masking.exceptions.masking_catalog_exceptions`: class `SEInvalidMaskingCatalogException(Exception)`; class `SEMaskingCatalogInvalidCountries(SEInvalidMaskingCatalogException)`; class `SEMaskingCatalogInvalidMask(SEInvalidMaskingCatalogException)`; class `SEMaskingCatalogUnreadable(SEInvalidMaskingCatalogException)`
- `erp_devops.models.masking.exceptions.masking_rules_exceptions`: class `SEInvalidMaskingRulesException(Exception)`; class `SEMaskingRulesInvalidPersonalDataFields(SEInvalidMaskingRulesException)`; class `SEMaskingRulesInvalidSecretFields(SEInvalidMaskingRulesException)`; class `SEMaskingRulesInvalidTextPatterns(SEInvalidMaskingRulesException)`
- `erp_devops.models.masking.masking_catalog`: class `MaskingCatalog(YamlCatalog)`
  - `UNREADABLE: ClassVar[Type[Exception]]`
  - `COUNTRY_PATTERN: ClassVar[str]`
  - `mask: str`
  - `default: MaskingRules`
  - `countries: Dict[str, MaskingRules]`
  - `def rules_for(self, country: str) -> MaskingRules`
- `erp_devops.models.masking.masking_rules`: class `MaskingRules(BaseModel)`
  - `personal_data_fields: List[str]`
  - `secret_fields: List[str]`
  - `text_patterns: List[str]`
- `erp_devops.service.copy_read.copy_read`: class `CopyReadService`
  - `def __init__(self, copies: CopyRepository, masker: Masker, logger: Optional[Logger]=None) -> None`
- … 48 more line(s) left out: read the files above.
