# 🧭 Planner facts: T1.28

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

### T1.40

Commits on `origin/develop`: `c9e9324ed` T1.40: DevOps services and repositories per entity.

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
- `erp_devops.api.dependencies`: functions
  - `def get_logger(request: Request) -> Logger`
  - `def get_health_service(request: Request) -> HealthService`
  - `def get_request_service(request: Request) -> RequestService`
  - `def get_user_ticket_service(request: Request) -> UserTicketService`
  - `def get_user_feature_service(request: Request) -> UserFeatureService`
  - `def get_ticket_draft_service(request: Request) -> TicketDraftService`
  - `def get_agent_run_service(request: Request) -> AgentRunService`
  - `def get_agent_rights_service(request: Request) -> AgentRightsService`
  - `def get_audit_service(request: Request) -> AuditService`
  - `def get_budget_service(request: Request) -> BudgetService`
- `erp_devops.api.exception_handlers.operation_problem_handler`: class `OperationProblemHandler(ReadProblemHandler)`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.exception_handlers.problem_handler`: class `ProblemHandler`
  - `MEDIA_TYPE: ClassVar[str]`
  - `REQUEST_CODE: ClassVar[str]`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
  - `def __init__(self, catalog_path: Path, logger: Optional[Logger]=None) -> None`
  - `def register(self, app: FastAPI) -> None`
  - `async def handle_service(self, request: Request, error: Exception) -> JSONResponse`
  - `async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse`
- `erp_devops.api.exception_handlers.read_problem_handler`: class `ReadProblemHandler(ProblemHandler)`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.v1.health`: functions
  - `async def health(service: Annotated[HealthService, Depends(get_health_service)]) -> ServiceHealth`
- `erp_devops.api.v1.requests.requests`: functions
  - `async def submit(submission: IntakeSubmission, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> IntakeReceipt`
  - `async def list_requests(request: Annotated[RequestFilter, Query()], service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_request(reference: str, service: Annotated[RequestService, Depends(get_request_service)], logger: Annotated[Logger, Depends(get_logger)]) -> RequestItem`
- `erp_devops.api.v1.user_features.user_features`: functions
  - `async def list_user_features(request: Annotated[IssueFilter, Query()], service: Annotated[UserFeatureService, Depends(get_user_feature_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
- `erp_devops.api.v1.user_tickets.user_tickets`: functions
  - `async def list_user_tickets(request: Annotated[IssueFilter, Query()], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> ListPage`
  - `async def get_draft(service: Annotated[TicketDraftService, Depends(get_ticket_draft_service)], logger: Annotated[Logger, Depends(get_logger)]) -> TicketDraft`
  - `async def get_user_ticket(issue: Annotated[int, Path(ge=1)], service: Annotated[UserTicketService, Depends(get_user_ticket_service)], logger: Annotated[Logger, Depends(get_logger)]) -> UserTicketDetail`
- `erp_devops.entities.repositories.base`: class `BaseRepository(EntityOperations[RecordT, KeyT, CreateT, ChangeT, QueryT, List[RecordT]])`
  - `async def read(self, key: KeyT) -> Optional[RecordT]`
- `erp_devops.entities.services.base`: class `BaseService(EntityOperations[ResourceT, KeyT, CreateT, ChangeT, QueryT, ListPage])`
  - `async def get(self, key: KeyT) -> Optional[ResourceT]`
- `erp_devops.entities.entity_operations`: class `EntityOperations(ABC)`
  - `logger: Logger`
  - `async def create(self, payload: CreateT) -> ResultT`
  - `async def update(self, key: KeyT, change: ChangeT) -> ResultT`
  - `async def delete(self, key: KeyT) -> None`
  - `async def list(self, query: QueryT) -> PageT`
- `erp_devops.models.no_payloads.no_payload`: class `NoPayload(BaseModel)`
- `erp_devops.models.exceptions`: re-exports `SEOperationError`, `SEOperationNotSupportedError`
- `erp_devops.models.operations.exceptions.operation_errors`: class `SEOperationError(Exception)`; class `SEOperationNotSupportedError(SEOperationError)`
- `erp_devops.models.github.exceptions`: re-exports `SEGithubInstallationTokenInvalidExpiresAt`, `SEGithubInstallationTokenInvalidToken`, `SEGithubIssueQueryInvalidLabel`, `SEGithubSubIssueLinkInvalidSubIssueId`, `SEInvalidGithubInstallationTokenException`, `SEInvalidGithubIssueQueryException`, `SEInvalidGithubSubIssueLinkException`, `SEInvalidUserFeatureException`, `SEInvalidUserTicketException`, `SEUserFeatureInvalidIssue`, `SEUserFeatureInvalidLabel`, `SEUserFeatureInvalidTicket`, `SEUserTicketInvalidComponentLabel`, `SEUserTicketInvalidIssue`, `SEUserTicketInvalidReporters`
- `erp_devops.models.github.exceptions.github_issue_query_exceptions`: class `SEInvalidGithubIssueQueryException(Exception)`; class `SEGithubIssueQueryInvalidLabel(SEInvalidGithubIssueQueryException)`
- `erp_devops.models.github.exceptions.github_sub_issue_link_exceptions`: class `SEInvalidGithubSubIssueLinkException(Exception)`; class `SEGithubSubIssueLinkInvalidSubIssueId(SEInvalidGithubSubIssueLinkException)`
- `erp_devops.models.github.issues.exceptions`: re-exports `SEGithubIssueDraftInvalidBody`, `SEGithubIssueDraftInvalidLabels`, `SEGithubIssueDraftInvalidTitle`, `SEInvalidGithubIssueDraftException`
- `erp_devops.models.github.issues.github_issue_query`: class `GithubIssueQuery(BaseModel)`
  - `label: str`
- `erp_devops.models.github.issues.github_sub_issue_link`: class `GithubSubIssueLink(BaseModel)`
  - `SUB_ISSUE_ID_MIN: ClassVar[int]`
  - `sub_issue_id: int`
- `erp_devops.models.intake.exceptions`: re-exports `SEIntakeReceiptInvalidReference`, `SEIntakeReceiptInvalidStatus`, `SEIntakeRecordInvalidAdvisoryId`, `SEIntakeRecordInvalidFeatureNumber`, `SEIntakeRecordInvalidFiled`, `SEIntakeRecordInvalidRoute`, `SEIntakeRecordInvalidSubIssueLinked`, `SEIntakeRecordInvalidTicketId`, `SEIntakeRecordInvalidTicketNumber`, `SEIntakeRecordQueryInvalidRecentlyChangedFirst`, `SEIntakeSubmissionInvalidCompanySectors`, `SEIntakeSubmissionInvalidExamples`, `SEIntakeSubmissionInvalidSecurity`, `SEIntakeSubmissionInvalidSubmissionId`, `SEInvalidIntakeReceiptException`, `SEInvalidIntakeRecordException`, `SEInvalidIntakeRecordQueryException`, `SEInvalidIntakeSubmissionException`
- `erp_devops.models.intake.exceptions.intake_record_query_exceptions`: class `SEInvalidIntakeRecordQueryException(Exception)`; class `SEIntakeRecordQueryInvalidRecentlyChangedFirst(SEInvalidIntakeRecordQueryException)`
- `erp_devops.models.intake.intake_record_query`: class `IntakeRecordQuery(BaseModel)`
  - `recently_changed_first: bool`
- `erp_devops.models.reads.exceptions`: re-exports `SEInvalidIssueFilterException`, `SEInvalidListPageException`, `SEInvalidPageFilterException`, `SEInvalidReadIssueException`, `SEInvalidRequestFilterException`, `SEInvalidRequestItemException`, `SEInvalidTicketDraftException`, `SEInvalidTriageSummaryException`, `SEInvalidUserFeatureItemException`, `SEInvalidUserTicketDetailException`, `SEInvalidUserTicketItemException`, `SEIssueFilterInvalidState`, `SEListPageInvalidFacets`, `SEListPageInvalidItems`, `SEListPageInvalidNextCursor`, `SEListPageInvalidTotal`, `SEPageFilterInvalidCursor`, `SEPageFilterInvalidLimit`, `SEPageFilterInvalidView`, `SEReadIssueInvalidHtmlUrl`, `SEReadIssueInvalidId`, `SEReadIssueInvalidLabels`, `SEReadIssueInvalidNumber`, `SEReadIssueInvalidUpdatedAt`, `SERequestFilterInvalidCompany`, `SERequestFilterInvalidKind`, `SERequestFilterInvalidState`, `SERequestItemInvalidCaseState`, `SERequestItemInvalidCompany`, `SERequestItemInvalidExamples`, `SERequestItemInvalidIssue`, `SERequestItemInvalidKind`, `SERequestItemInvalidPrivate`, `SERequestItemInvalidReference`, `SERequestItemInvalidReporter`, `SERequestItemInvalidState`, `SERequestItemInvalidStatus`, `SERequestItemInvalidText`, `SERequestItemPrivateWithDetails`, `SETicketDraftInvalidComponentLabel`, `SETicketDraftInvalidLabels`, `SETicketDraftInvalidReference`, `SETicketDraftInvalidReporter`, `SETriageSummaryInvalidPriority`, `SETriageSummaryInvalidSeverity`, `SETriageSummaryInvalidState`, `SEUserFeatureItemInvalidIssue`, `SEUserFeatureItemInvalidLabel`, `SEUserFeatureItemInvalidState`, `SEUserFeatureItemInvalidTicket`, `SEUserTicketDetailFeatureMismatch`, `SEUserTicketDetailInvalidComponentLabel`, `SEUserTicketDetailInvalidFeature`, `SEUserTicketDetailInvalidIssue`, `SEUserTicketDetailInvalidReporters`, `SEUserTicketDetailInvalidState`, `SEUserTicketDetailInvalidTriage`, `SEUserTicketItemInvalidComponentLabel`, `SEUserTicketItemInvalidIssue`, `SEUserTicketItemInvalidReporters`, `SEUserTicketItemInvalidState`
- `erp_devops.models.reads.exceptions.read_issue_exceptions`: class `SEInvalidReadIssueException(Exception)`; class `SEReadIssueInvalidHtmlUrl(SEInvalidReadIssueException)`; class `SEReadIssueInvalidId(SEInvalidReadIssueException)`; class `SEReadIssueInvalidLabels(SEInvalidReadIssueException)`; class `SEReadIssueInvalidNumber(SEInvalidReadIssueException)`; class `SEReadIssueInvalidUpdatedAt(SEInvalidReadIssueException)`
- `erp_devops.models.reads.read_issue`: class `ReadIssue(BaseModel)`
  - `NUMBER_MIN: ClassVar[int]`
  - `ID_MIN: ClassVar[int]`
  - `id: int`
  - `number: int`
  - `labels: List[str]`
  - `updated_at: str`
  - `html_url: str`
- `erp_devops.models.triage.exceptions`: re-exports `SEInvalidTriageCreationException`, `SEInvalidTriageException`, `SEInvalidTriageTimeLeftException`, `SETriageAcknowledgeAfterResolve`, `SETriageAmbiguousResolution`, `SETriageCreationInvalidPriority`, `SETriageCreationInvalidSeverity`, `SETriageCreationInvalidTicket`, `SETriageInvalidAcknowledgeBy`, `SETriageInvalidPriority`, `SETriageInvalidResolveAtNextRelease`, `SETriageInvalidResolveBy`, `SETriageInvalidSeverity`, `SETriageInvalidStage`, `SETriageInvalidState`, `SETriageInvalidTarget`, `SETriageInvalidTicket`, `SETriageInvalidTimeLeft`, `SETriageTimeLeftInvalidAcknowledgeLeftS`, `SETriageTimeLeftInvalidResolveLeftS`
- `erp_devops.models.triage.exceptions.triage_creation_exceptions`: class `SEInvalidTriageCreationException(Exception)`; class `SETriageCreationInvalidPriority(SEInvalidTriageCreationException)`; class `SETriageCreationInvalidSeverity(SEInvalidTriageCreationException)`; class `SETriageCreationInvalidTicket(SEInvalidTriageCreationException)`
- `erp_devops.models.triage.exceptions.triage_exceptions`: class `SEInvalidTriageException(Exception)`; class `SETriageAcknowledgeAfterResolve(SEInvalidTriageException)`; class `SETriageAmbiguousResolution(SEInvalidTriageException)`; class `SETriageInvalidAcknowledgeBy(SEInvalidTriageException)`; class `SETriageInvalidPriority(SEInvalidTriageException)`; class `SETriageInvalidResolveAtNextRelease(SEInvalidTriageException)`; class `SETriageInvalidResolveBy(SEInvalidTriageException)`; class `SETriageInvalidSeverity(SEInvalidTriageException)`; class `SETriageInvalidStage(SEInvalidTriageException)`; class `SETriageInvalidState(SEInvalidTriageException)`; class `SETriageInvalidTicket(SEInvalidTriageException)`; class `SETriageInvalidTarget(SEInvalidTriageException)`; class `SETriageInvalidTimeLeft(SEInvalidTriageException)`
- `erp_devops.models.triage.triage`: class `Triage(BaseModel)`
  - `TICKET_MIN: ClassVar[int]`
  - `PRIORITY_MIN: ClassVar[int]`
  - `ticket: int`
  - `severity: Severity`
  - `priority: int`
  - `acknowledge_by: Optional[datetime]`
  - `resolve_by: Optional[datetime]`
  - `resolve_at_next_release: bool`
  - `stage: TriageStage`
  - `state: TriageState`
  - `target: Optional[TriageTarget]`
  - `time_left: TriageTimeLeft`
  - `@classmethod def aware_date(cls, value: JsonValue) -> Optional[datetime]`
- `erp_devops.models.triage.triage_creation`: class `TriageCreation(BaseModel)`
  - `TICKET_MIN: ClassVar[int]`
  - `PRIORITY_MIN: ClassVar[int]`
  - `ticket: int`
  - `severity: Severity`
  - `priority: int`
- `erp_devops.service.configuration.configuration`: class `ConfigurationService(BaseService[DevopsConfig, None, NoPayload, NoPayload, NoPayload])`
  - `def __init__(self, path: Path, repository: Optional[ConfigurationRepository]=None, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: NoPayload) -> DevopsConfig`
  - `async def get(self, key: None) -> Optional[DevopsConfig]`
  - `async def update(self, key: None, change: NoPayload) -> DevopsConfig`
  - `async def delete(self, key: None) -> None`
  - `async def list(self, query: NoPayload) -> ListPage`
- `erp_devops.service.configuration.exceptions`: re-exports `SEDevopsConfigError`, `SEDevopsConfigInvalidError`
- `erp_devops.service.devops_config.exceptions.devops_config_errors`: class `SEDevopsConfigError(Exception)`; class `SEDevopsConfigInvalidError(SEDevopsConfigError)`
- `erp_devops.service.exceptions`: re-exports `SEReadError`, `SEReadInvalidCursorError`, `SEReadInvalidLimitError`, `SEReadInvalidViewError`, `SEReadNotFoundError`, `SEReadSourceNotAnsweringError`, `SEReadSourceRefusedError`
- `erp_devops.service.read.exceptions.read_errors`: class `SEReadError(Exception)`; class `SEReadInvalidCursorError(SEReadError)`; class `SEReadInvalidLimitError(SEReadError)`; class `SEReadInvalidViewError(SEReadError)`; class `SEReadNotFoundError(SEReadError)`; class `SEReadSourceNotAnsweringError(SEReadError)`; class `SEReadSourceRefusedError(SEReadError)`
- `erp_devops.service.health.health`: class `HealthService(BaseService[ServiceHealth, None, NoPayload, NoPayload, NoPayload])`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: NoPayload) -> ServiceHealth`
  - `async def get(self, key: None) -> Optional[ServiceHealth]`
  - `async def update(self, key: None, change: NoPayload) -> ServiceHealth`
  - `async def delete(self, key: None) -> None`
  - `async def list(self, query: NoPayload) -> ListPage`
- `erp_devops.service.log.exceptions`: re-exports `SELoggingConfigInvalidError`, `SELoggingError`
- `erp_devops.service.log.exceptions.logging_errors`: class `SELoggingError(Exception)`; class `SELoggingConfigInvalidError(SELoggingError)`
- `erp_devops.service.log.log`: class `LogService(BaseService[Dict[str, JsonValue], None, NoPayload, NoPayload, NoPayload])`
  - `def __init__(self, path: Path, logger: Optional[Logger]=None) -> None`
  - `def configure(self) -> None`
  - `async def create(self, payload: NoPayload) -> Dict[str, JsonValue]`
  - `async def get(self, key: None) -> Optional[Dict[str, JsonValue]]`
  - `async def update(self, key: None, change: NoPayload) -> Dict[str, JsonValue]`
  - `async def delete(self, key: None) -> None`
  - `async def list(self, query: NoPayload) -> ListPage`
- `erp_devops.service.request.exceptions`: re-exports `SEIntakeError`, `SEIntakeRefusedError`, `SEIntakeSendFailedError`, `SEScreenshotError`, `SEScreenshotUnreadableError`
- `erp_devops.service.intake.exceptions.intake_errors`: class `SEIntakeError(Exception)`; class `SEIntakeRefusedError(SEIntakeError)`; class `SEIntakeSendFailedError(SEIntakeError)`
- `erp_devops.service.screenshot.exceptions.screenshot_errors`: class `SEScreenshotError(Exception)`; class `SEScreenshotUnreadableError(SEScreenshotError)`
- `erp_devops.service.request.request`: class `RequestService(BaseService[RequestItem, str, IntakeSubmission, NoPayload, RequestFilter])`
  - `VIEWS: ClassVar[Tuple[ReadView, ...]]`
  - `FACETS: ClassVar[Tuple[str, ...]]`
  - `REFERENCE_PATTERN: ClassVar[re.Pattern[str]]`
  - `RETRIES: ClassVar[int]`
  - `TITLE_LENGTH_MAX: ClassVar[int]`
  - `SENTENCE_END: ClassVar[Pattern[str]]`
  - `WHITESPACE: ClassVar[Pattern[str]]`
  - `FILL: ClassVar[Tuple[int, int, int]]`
  - `LIMIT_MIN: ClassVar[int]`
  - `LIMIT_MAX: ClassVar[int]`
- … 99 more line(s) left out: read the files above.
