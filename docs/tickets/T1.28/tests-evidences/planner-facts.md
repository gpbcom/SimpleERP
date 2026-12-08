# 🧭 Planner facts: T1.28

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `ee2333309` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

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

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops, frontend/devops). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/devops/src/erp_devops/api` | 4 of 5 | none |
| `backend/devops/src/erp_devops/api/exception_handlers` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/agent` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/bases` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/platform` | 4 of 5 | none |
| `backend/devops/src/erp_devops/service/request/exceptions` | 5 of 5 | none |
| `backend/devops/tests/api` | 4 of 5 | none |
| `backend/devops/tests/api/v1/request/request` | 4 of 5 | none |
| `backend/devops/tests/api/v1/request/status` | 4 of 5 | none |
| `backend/devops/tests/boundary` | 4 of 5 | none |
| `backend/devops/tests/conf` | 5 of 5 | none |
| `backend/devops/tests/service/agent/devops_agent/devops_agent` | 4 of 5 | none |
| `backend/devops/tests/service/bases` | 5 of 5 | none |
| `backend/devops/tests/service/copy/copy` | 4 of 5 | none |
| `backend/devops/tests/service/github/user/ticket/ticket` | 5 of 5 | none |
| `backend/devops/tests/service/request/request/creation` | 5 of 5 | none |
| `backend/devops/tests/service/request/status` | 5 of 5 | none |
| `backend/devops/tests/service/request/vote` | 5 of 5 | none |
| `backend/devops/tests/service/spend/budget/budget` | 5 of 5 | none |
| `backend/devops/tests/service/spend/cost` | 5 of 5 | none |
| `backend/devops/tests/storage/agent/devops_agent/devops_agent` | 4 of 5 | none |
| `backend/devops/tests/storage/copy/copy` | 4 of 5 | none |
| `backend/devops/tests/storage/github/user/ticket/ticket` | 5 of 5 | none |
| `backend/devops/tests/storage/github/vulnerability` | 4 of 5 | none |
| `backend/devops/tests/storage/request/request` | 5 of 5 | none |
| `backend/devops/tests/storage/request/status` | 4 of 5 | none |
| `backend/devops/tests/storage/spend/budget/budget` | 5 of 5 | none |
| `backend/devops/tests/support/stand_in` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.40

Commits on `origin/develop`: `c9e9324ed` T1.40: DevOps services and repositories per entity.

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
- `erp_devops.service.exceptions`: re-exports `SEReadError`, `SEReadInvalidCursorError`, `SEReadInvalidLimitError`, `SEReadInvalidViewError`, `SEReadNoViewError`, `SEReadNotFoundError`, `SEReadSourceNotAnsweringError`, `SEReadSourceRefusedError`
- `erp_devops.service.exceptions.read_errors`: class `SEReadError(Exception)`; class `SEReadInvalidCursorError(SEReadError)`; class `SEReadInvalidLimitError(SEReadError)`; class `SEReadInvalidViewError(SEReadError)`; class `SEReadNoViewError(SEReadError)`; class `SEReadNotFoundError(SEReadError)`; class `SEReadSourceNotAnsweringError(SEReadError)`; class `SEReadSourceRefusedError(SEReadError)`
- `erp_devops.service.request.exceptions`: re-exports `SERequestIntakeError`, `SERequestIntakeRefusedError`, `SERequestIntakeSendFailedError`, `SERequestScreenshotError`, `SERequestScreenshotUnreadableError`, `SERequestStatusError`, `SERequestStatusFactoryOfferRefusedError`, `SERequestStatusReasonMissingError`, `SERequestStatusTransitionError`, `SERequestStatusUnknownRequestError`, `SERequestTriageError`, `SERequestTriageTransitionError`, `SERequestVoteDuplicateError`, `SERequestVoteError`, `SERequestVoteNotFoundError`, `SERequestVoteNotPublicError`
- `erp_devops.storage.exceptions`: re-exports `SEGithubError`, `SEGithubNotAnsweringError`, `SEGithubRefusedError`, `SESecretError`, `SESecretUnreadableError`
- `erp_devops.storage.exceptions.github_errors`: class `SEGithubError(Exception)`; class `SEGithubNotAnsweringError(SEGithubError)`; class `SEGithubRefusedError(SEGithubError)`
- `erp_devops.storage.exceptions.secret_errors`: class `SESecretError(Exception)`; class `SESecretUnreadableError(SESecretError)`
- `erp_devops.storage.request.exceptions`: re-exports `SERequestIntakeRecordError`, `SERequestIntakeRecordStorageError`, `SERequestIntakeRecordUnreadableError`, `SERequestIntakeRecordUnwritableError`, `SERequestNoticeRecordUnreadableError`, `SERequestStatusRecordUnreadableError`, `SERequestStatusStorageError`, `SERequestVoteRecordUnreadableError`, `SERequestVoteStorageError`, `SERequestWebhookRecordUnreadableError`

### T1.46

Commits on `origin/develop`: `796aa906b` T1.46: Only the layers and `utils/` in a service package.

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
  - `def get_company(request: Request) -> str`
  - `def get_health_service(request: Request) -> HealthService`
  - `def get_request_service(request: Request) -> RequestService`
  - `def get_user_ticket_service(request: Request) -> UserTicketService`
  - `def get_user_feature_service(request: Request) -> UserFeatureService`
  - `def get_devops_agent_service(request: Request) -> DevOpsAgentService`
  - `def get_audit_service(request: Request) -> AuditService`
  - `def get_budget_service(request: Request) -> BudgetService`
- `erp_devops.service.bases.auditing`: class `AuditingService(BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT])`
  - `def __init__(self, audit: AuditRepository, logger: Optional[Logger]=None) -> None`
- `erp_devops.service.bases.base`: class `BaseService(EntityOperations[ResourceT, KeyT, CreateT, ChangeT, QueryT, ListPage])`
  - `async def get(self, key: KeyT) -> Optional[ResourceT]`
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
- `erp_devops.service.jobs.copy_refresh_job`: class `CopyRefreshJob(AsyncRunnable)`
  - `UNKNOWN_COUNTRY: ClassVar[str]`
  - `def __init__(self, run_id: str, company_id: str, copies: CopyRepository, sources: CompanySourceRepository, guard: HealthDataGuard, masker: Masker, logger: Optional[Logger]=None) -> None`
  - `async def initialize(self) -> None`
  - `async def run(self) -> None`
  - `async def close(self) -> None`
- `erp_devops.service.request.exceptions`: re-exports `SERequestIntakeError`, `SERequestIntakeRefusedError`, `SERequestIntakeSendFailedError`, `SERequestScreenshotError`, `SERequestScreenshotUnreadableError`, `SERequestStatusError`, `SERequestStatusFactoryOfferRefusedError`, `SERequestStatusReasonMissingError`, `SERequestStatusTransitionError`, `SERequestStatusUnknownRequestError`, `SERequestTriageError`, `SERequestTriageTransitionError`, `SERequestVoteDuplicateError`, `SERequestVoteError`, `SERequestVoteNotFoundError`, `SERequestVoteNotPublicError`
- `erp_devops.service.request.exceptions.request_intake_errors`: class `SERequestIntakeError(Exception)`; class `SERequestIntakeRefusedError(SERequestIntakeError)`; class `SERequestIntakeSendFailedError(SERequestIntakeError)`
- `erp_devops.service.request.exceptions.request_screenshot_errors`: class `SERequestScreenshotError(Exception)`; class `SERequestScreenshotUnreadableError(SERequestScreenshotError)`
- `erp_devops.service.request.exceptions.request_triage_errors`: class `SERequestTriageError(Exception)`; class `SERequestTriageTransitionError(SERequestTriageError)`
- `erp_devops.service.request.request`: class `RequestService(PagedService[RequestItem, str, IntakeSubmission, NoPayload, RequestFilter])`
  - `VIEWS: ClassVar[Tuple[ReadView, ...]]`
  - `FACETS: ClassVar[Tuple[str, ...]]`
  - `REFERENCE_PATTERN: ClassVar[re.Pattern[str]]`
  - `RETRIES: ClassVar[int]`
  - `TITLE_LENGTH_MAX: ClassVar[int]`
  - `SENTENCE_END: ClassVar[Pattern[str]]`
  - `WHITESPACE: ClassVar[Pattern[str]]`
  - `FILL: ClassVar[Tuple[int, int, int]]`
  - `def __init__(self, intake: IntakeConfig, github: GithubAppConfig, targets: TriageTargetsConfig, requests: Optional[RequestRepository]=None, user_tickets: Optional[UserTicketRepository]=None, vulnerabilities: Optional[VulnerabilityRepository]=None, clock: Optional[Callable[[], datetime]]=None, logger: Optional[Logger]=None) -> None`
  - `def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]`
  - `def check(self, triage: Triage) -> Triage`
  - `def flag_late(self, triages: List[Triage]) -> List[Triage]`
  - `def acknowledge(self, triage: Triage) -> Triage`
  - `def resolve(self, triage: Triage) -> Triage`
  - `async def create(self, payload: IntakeSubmission) -> RequestItem`
  - `async def create_triage(self, payload: TriageCreation) -> Triage`
  - `async def get(self, key: str) -> Optional[RequestItem]`
  - `async def update(self, key: str, change: NoPayload) -> RequestItem`
  - `async def delete(self, key: str) -> None`
  - `async def list(self, query: RequestFilter) -> ListPage`
- `erp_devops.service.runnables.async_runnable`: class `AsyncRunnable(BaseRunnable, ABC)`
  - `async def initialize(self) -> None`
  - `async def run(self) -> None`
  - `async def close(self) -> None`
  - `async def execute(self) -> None`
- `erp_devops.service.runnables.base_runnable`: class `BaseRunnable`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
- `erp_devops.service.runnables.runnable`: class `Runnable(BaseRunnable, ABC)`
  - `def initialize(self) -> None`
  - `def run(self) -> None`
  - `def close(self) -> None`
  - `def execute(self) -> None`
- `erp_devops.storage.bases.base`: class `BaseRepository(EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]])`
  - `async def read(self, key: KeyT) -> Optional[RecordT]`
- `erp_devops.storage.copy.copy`: class `CopyRepository(BaseRepository[MaskedCopy, str, MaskedCopy, NoPayload, NoPayload])`
  - `def __init__(self, copies_dir: Path, audit_path: Path, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: MaskedCopy) -> MaskedCopy`
  - `async def read(self, key: str) -> Optional[MaskedCopy]`
  - `async def update(self, key: str, change: NoPayload) -> MaskedCopy`
  - `async def delete(self, key: str) -> None`
  - `async def list(self, query: NoPayload) -> List[MaskedCopy]`
  - `async def create_copy_read(self, payload: CopyRead) -> CopyRead`
  - `async def read_copy_read(self, key: str) -> Optional[CopyRead]`
  - `async def list_copy_reads(self, query: Optional[str]) -> List[CopyRead]`
- `erp_devops.storage.copy.exceptions`: re-exports `SECompanySourceNotFoundError`, `SECompanySourceStorageError`, `SECompanySourceUnreadableError`, `SECopyReadStorageError`, `SECopyReadUnreadableError`, `SECopyStorageError`, `SECopyStorageUnreadableError`
- `erp_devops.storage.copy.exceptions.copy_read_storage_errors`: class `SECopyReadStorageError(Exception)`; class `SECopyReadUnreadableError(SECopyReadStorageError)`
- `erp_devops.storage.exceptions`: re-exports `SEGithubError`, `SEGithubNotAnsweringError`, `SEGithubRefusedError`, `SESecretError`, `SESecretUnreadableError`
- `erp_devops.storage.exceptions.github_errors`: class `SEGithubError(Exception)`; class `SEGithubNotAnsweringError(SEGithubError)`; class `SEGithubRefusedError(SEGithubError)`
- `erp_devops.storage.exceptions.secret_errors`: class `SESecretError(Exception)`; class `SESecretUnreadableError(SESecretError)`
- `erp_devops.storage.request.exceptions`: re-exports `SERequestIntakeRecordError`, `SERequestIntakeRecordStorageError`, `SERequestIntakeRecordUnreadableError`, `SERequestIntakeRecordUnwritableError`, `SERequestNoticeRecordUnreadableError`, `SERequestStatusRecordUnreadableError`, `SERequestStatusStorageError`, `SERequestVoteRecordUnreadableError`, `SERequestVoteStorageError`, `SERequestWebhookRecordUnreadableError`
- `erp_devops.storage.request.exceptions.request_intake_record_errors`: class `SERequestIntakeRecordError(Exception)`; class `SERequestIntakeRecordStorageError(SERequestIntakeRecordError)`; class `SERequestIntakeRecordUnreadableError(SERequestIntakeRecordStorageError)`; class `SERequestIntakeRecordUnwritableError(SERequestIntakeRecordStorageError)`
- `erp_devops.storage.request.request`: class `RequestRepository(BaseRepository[IntakeRecord, str, IntakeRecord, IntakeRecord, IntakeRecordQuery])`
  - `def __init__(self, records_dir: Path, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: IntakeRecord) -> IntakeRecord`
  - `async def read(self, key: str) -> Optional[IntakeRecord]`
  - `async def update(self, key: str, change: IntakeRecord) -> IntakeRecord`
  - `async def delete(self, key: str) -> None`
  - `async def list(self, query: IntakeRecordQuery) -> List[IntakeRecord]`
- `erp_devops.utils.entities.entity_operations`: class `EntityOperations(ABC)`
  - `logger: Logger`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: CreateT) -> ResultT`
  - `async def update(self, key: KeyT, change: ChangeT) -> ResultT`
  - `async def delete(self, key: KeyT) -> None`
  - `async def list(self, query: QueryT) -> PageT`
- `erp_models.catalogs.country.exceptions`: re-exports `SECountryPackInvalidCountry`, `SECountryPackInvalidRules`, `SECountryPackInvalidVersion`, `SECountryPackUnreadable`, `SECountryRuleInvalidRule`, `SECountryRuleInvalidVersions`, `SECountryRuleOverlappingVersions`, `SEInvalidCountryPackException`, `SEInvalidCountryRuleException`
- `erp_models.catalogs.country.exceptions.country_pack_exceptions`: class `SEInvalidCountryPackException(SEInvalidModelException)`; class `SECountryPackInvalidCountry(SEInvalidCountryPackException)`; class `SECountryPackInvalidRules(SEInvalidCountryPackException)`; class `SECountryPackInvalidVersion(SEInvalidCountryPackException)`; class `SECountryPackUnreadable(SEInvalidCountryPackException, SEYamlCatalogUnreadable)`
- `erp_models.catalogs.country.exceptions.country_rule_exceptions`: class `SEInvalidCountryRuleException(SEInvalidModelException)`; class `SECountryRuleInvalidRule(SEInvalidCountryRuleException)`; class `SECountryRuleInvalidVersions(SEInvalidCountryRuleException)`; class `SECountryRuleOverlappingVersions(SEInvalidCountryRuleException)`
- `erp_models.catalogs.refusal.exceptions`: re-exports `SEInvalidRefusalCatalogException`, `SEInvalidRefusalCodeException`, `SERefusalCatalogInvalidEntries`, `SERefusalCatalogUnreadable`, `SERefusalCodeInvalidActionKey`, `SERefusalCodeInvalidCode`, `SERefusalCodeInvalidReason`, `SERefusalCodeInvalidReference`, `SERefusalCodeInvalidStatus`, `SERefusalCodeInvalidTitleKey`, `SERefusalCodeInvalidWhyKey`
- `erp_models.catalogs.refusal.exceptions.refusal_catalog_exceptions`: class `SEInvalidRefusalCatalogException(SEInvalidModelException)`; class `SERefusalCatalogInvalidEntries(SEInvalidRefusalCatalogException)`; class `SERefusalCatalogUnreadable(SEInvalidRefusalCatalogException)`
- `erp_models.catalogs.refusal.exceptions.refusal_code_exceptions`: class `SEInvalidRefusalCodeException(SEInvalidModelException)`; class `SERefusalCodeInvalidActionKey(SEInvalidRefusalCodeException)`; class `SERefusalCodeInvalidCode(SEInvalidRefusalCodeException)`; class `SERefusalCodeInvalidReason(SEInvalidRefusalCodeException)`; class `SERefusalCodeInvalidReference(SEInvalidRefusalCodeException)`; class `SERefusalCodeInvalidStatus(SEInvalidRefusalCodeException)`; class `SERefusalCodeInvalidTitleKey(SEInvalidRefusalCodeException)`; class `SERefusalCodeInvalidWhyKey(SEInvalidRefusalCodeException)`
- `erp_models.catalogs.rule_version.exceptions`: re-exports `SEInvalidRuleVersionException`, `SERuleVersionEndsBeforeStart`, `SERuleVersionInvalidValidFrom`, `SERuleVersionInvalidValidTo`, `SERuleVersionInvalidValue`
- `erp_models.catalogs.rule_version.exceptions.rule_version_exceptions`: class `SEInvalidRuleVersionException(SEInvalidModelException)`; class `SERuleVersionEndsBeforeStart(SEInvalidRuleVersionException)`; class `SERuleVersionInvalidValidFrom(SEInvalidRuleVersionException)`; class `SERuleVersionInvalidValidTo(SEInvalidRuleVersionException)`; class `SERuleVersionInvalidValue(SEInvalidRuleVersionException)`
- `erp_models.catalogs.rule_version.rule_version`: class `RuleVersion(FrozenErpModel)`
  - `valid_from: datetime.date`
  - `valid_to: Optional[datetime.date]`
  - `value: Union[Money, Decimal]`
- `erp_models.catalogs.yaml_catalog.exceptions`: re-exports `SEInvalidYamlCatalogException`, `SEYamlCatalogUnreadable`
- `erp_models.catalogs.yaml_catalog.exceptions.yaml_catalog_exceptions`: class `SEInvalidYamlCatalogException(Exception)`; class `SEYamlCatalogUnreadable(SEInvalidYamlCatalogException)`
- `erp_models.catalogs.yaml_catalog.yaml_catalog`: class `YamlCatalog(FrozenErpModel)`
  - `UNREADABLE: ClassVar[Type[Exception]]`
  - `@classmethod def load(cls, path: Path) -> Self`
- `erp_models.configuration.config_section.config_section`: class `ConfigSection(BaseModel)`
  - `KEY_SUFFIX: ClassVar[str]`
  - `KEY_PATTERN: ClassVar[str]`
  - `KEY_LENGTH_MAX: ClassVar[int]`
- `erp_models.configuration.config_section.exceptions`: re-exports `SEConfigSectionInvalidKey`, `SEInvalidConfigSectionException`
- `erp_models.configuration.config_section.exceptions.config_section_exceptions`: class `SEInvalidConfigSectionException(Exception)`; class `SEConfigSectionInvalidKey(SEInvalidConfigSectionException)`
- `erp_models.configuration.context_config.context_config`: class `ContextConfig(ErpModel)`
  - `company_header: str`
  - `user_header: str`
  - `request_header: str`
  - `public_paths: List[str]`
- `erp_models.configuration.context_config.exceptions`: re-exports `SEContextConfigInvalidCompanyHeader`, `SEContextConfigInvalidPublicPaths`, `SEContextConfigInvalidRequestHeader`, `SEContextConfigInvalidUserHeader`, `SEInvalidContextConfigException`
- `erp_models.configuration.context_config.exceptions.context_config_exceptions`: class `SEInvalidContextConfigException(SEInvalidModelException)`; class `SEContextConfigInvalidCompanyHeader(SEInvalidContextConfigException)`; class `SEContextConfigInvalidPublicPaths(SEInvalidContextConfigException)`; class `SEContextConfigInvalidRequestHeader(SEInvalidContextConfigException)`; class `SEContextConfigInvalidUserHeader(SEInvalidContextConfigException)`
- `erp_models.configuration.country_rules_config.country_rules_config`: class `CountryRulesConfig(FrozenErpModel)`
  - `packs_dir: Path`
- `erp_models.configuration.country_rules_config.exceptions`: re-exports `SECountryRulesConfigInvalidPacksDir`, `SEInvalidCountryRulesConfigException`
- `erp_models.configuration.country_rules_config.exceptions.country_rules_config_exceptions`: class `SEInvalidCountryRulesConfigException(SEInvalidModelException)`; class `SECountryRulesConfigInvalidPacksDir(SEInvalidCountryRulesConfigException)`
- `erp_models.configuration.platform_config.exceptions`: re-exports `SEInvalidPlatformConfigException`, `SEPlatformConfigInvalidErrorCodesPath`, `SEPlatformConfigInvalidPublicPaths`
- `erp_models.configuration.platform_config.exceptions.platform_config_exceptions`: class `SEInvalidPlatformConfigException(SEInvalidModelException)`; class `SEPlatformConfigInvalidErrorCodesPath(SEInvalidPlatformConfigException)`; class `SEPlatformConfigInvalidPublicPaths(SEInvalidPlatformConfigException)`
- `erp_models.configuration.platform_config.platform_config`: class `PlatformConfig(ConfigSection)`
- … 319 more line(s) left out: read the files above.

### T1.47

Commits on `origin/develop`: `451728d99` T1.47: Folders grouped by domain in the service, storage and models layers.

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
  - `def get_company(request: Request) -> str`
  - `def get_health_service(request: Request) -> HealthService`
  - `def get_request_service(request: Request) -> RequestService`
  - `def get_user_ticket_service(request: Request) -> UserTicketService`
  - `def get_user_feature_service(request: Request) -> UserFeatureService`
  - `def get_devops_agent_service(request: Request) -> DevOpsAgentService`
  - `def get_audit_service(request: Request) -> AuditService`
  - `def get_budget_service(request: Request) -> BudgetService`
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
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.lifespan`: class `AppLifespan`
  - `def __init__(self, mcp_server: Optional[CopyMcpServer]=None, logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, application: FastAPI) -> AsyncIterator[None]`
- `erp_devops.api.role_guard`: class `RoleGuard`
  - `HEADER: ClassVar[str]`
  - `MAINTAINER: ClassVar[str]`
  - `HOSTING_ENGINEER: ClassVar[str]`
  - `OWNER: ClassVar[str]`
  - `ADMINISTRATOR: ClassVar[str]`
  - `def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, request: Request) -> str`
- `erp_devops.api.v1.audit.audit`: functions
  - `async def list_audit(service: Annotated[AuditService, Depends(get_audit_service)], logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str]=None, request: Optional[int]=None, run_id: Optional[str]=None, since: Optional[str]=None, until: Optional[str]=None, offset: int=0, limit: int=50) -> AuditPage`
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
- `erp_devops.api.v1.copy.copy`: class `CopiesRouter(ResourceRouter)`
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
- `erp_devops.api.v1.cost.cost`: class `CostsRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, costs: CostService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def page(self, page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description='The page, from the first.')]=1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description='How many requests a page holds.')]=50) -> Dict[str, JsonValue]`
  - `async def request_costs(self, request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description='The request number.')]) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.devops_agent.devops_agent`: functions
  - `async def record_run(payload: Annotated[Dict[str, JsonValue], Body(description='The record of one agent run.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], budgets: Annotated[BudgetService, Depends(get_budget_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def list_runs(request: Annotated[int, Query(description='The request number.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[Dict[str, JsonValue]]`
  - `async def authorise_read(payload: Annotated[Dict[str, JsonValue], Body(description='The read an agent asks to make.')], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def get_run(run_id: str, service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> JSONResponse`
  - `async def change_right(body: Annotated[Dict[str, JsonValue], Body()], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> DevOpsAgentRight`
  - `async def list_rights(repository: Annotated[str, Query()], service: Annotated[DevOpsAgentService, Depends(get_devops_agent_service)], logger: Annotated[Logger, Depends(get_logger)]) -> List[DevOpsAgentRight]`
- `erp_devops.api.v1.health.health`: functions
  - `async def health(service: Annotated[HealthService, Depends(get_health_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ServiceHealth`
- `erp_devops.api.v1.quality.quality`: class `QualityRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, quality: QualityService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def report(self, period_from: Annotated[datetime, Query(alias='from', description='The start of the period, included.')], period_to: Annotated[datetime, Query(alias='to', description='The end of the period, excluded.')]) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.request.request`: functions
  - `async def submit(submission: IntakeSubmission, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> IntakeReceipt`
  - `async def list_requests(request: Annotated[RequestFilter, Query()], service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_request(reference: str, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestItem`
- `erp_devops.api.v1.resource`: class `ResourceRouter(ABC)`
  - `@property def router(self) -> APIRouter`
- `erp_devops.api.v1.user_feature.user_feature`: functions
  - `async def list_user_features(request: Annotated[IssueFilter, Query()], service: Annotated[UserFeatureService, Depends(get_user_feature_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
- `erp_devops.api.v1.user_ticket.user_ticket`: functions
  - `async def list_user_tickets(request: Annotated[IssueFilter, Query()], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_draft(service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> TicketDraft`
  - `async def get_user_ticket(issue: Annotated[int, Path(ge=1)], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> UserTicketDetail`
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
- `erp_devops.service.agent.evaluation_set_builder`: class `EvaluationSetBuilder`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `def build(self, runs: List[DevOpsAgentRun]) -> List[EvaluationCase]`
- `erp_devops.service.agent.exceptions`: re-exports `SEDevOpsAgentRightForbiddenError`, `SEDevOpsAgentRightsError`, `SEDevOpsAgentRunDuplicateError`, `SEDevOpsAgentRunError`, `SEQualityError`, `SEQualityInvalidPeriodError`
- `erp_devops.service.agent.exceptions.devops_agent_rights_errors`: class `SEDevOpsAgentRightsError(Exception)`; class `SEDevOpsAgentRightForbiddenError(SEDevOpsAgentRightsError)`
- `erp_devops.service.agent.exceptions.devops_agent_run_errors`: class `SEDevOpsAgentRunError(Exception)`; class `SEDevOpsAgentRunDuplicateError(SEDevOpsAgentRunError)`
- `erp_devops.service.agent.exceptions.quality_errors`: class `SEQualityError(Exception)`; class `SEQualityInvalidPeriodError(SEQualityError)`
- `erp_devops.service.agent.kpi_calculator`: class `KpiCalculator`
  - `SECONDS_PER_HOUR: ClassVar[float]`
- … 1210 more line(s) left out: read the files above.
