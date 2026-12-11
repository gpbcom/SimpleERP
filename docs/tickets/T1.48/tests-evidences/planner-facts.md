# 🧭 Planner facts: T1.48

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `a436504b5` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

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

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/devops, backend/platform, docs, tests/conventions). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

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
| `backend/devops/tests/api/v1/request/request` | 4 of 5 | none |
| `backend/devops/tests/api/v1/request/status` | 5 of 5 | none |
| `backend/devops/tests/api/v1/request/status/customer` | 4 of 5 | none |
| `backend/devops/tests/api/v1/vulnerability_case/vulnerability_case` | 5 of 5 | none |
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
| `backend/platform/tests/service/contract/contract` | 4 of 5 | none |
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

### T1.35

Commits on `origin/develop`: `a436504b5` T1.35: Customer request screens.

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
- `erp_devops.api.exception_handlers.run_problem`: class `RunProblemHandler(OperationProblemHandler)`
  - `FIELD_PATTERN: ClassVar[str]`
  - `FIELD_ERRORS: ClassVar[Tuple[type, ...]]`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `FIELDS: ClassVar[Dict[type, List[str]]]`
  - `UNNAMED_BODIES: ClassVar[Tuple[str, ...]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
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
- `erp_devops.service.request.exceptions`: re-exports `SERequestIntakeError`, `SERequestIntakeRefusedError`, `SERequestIntakeSendFailedError`, `SERequestScreenshotError`, `SERequestScreenshotUnreadableError`, `SERequestStatusError`, `SERequestStatusFactoryOfferRefusedError`, `SERequestStatusNotShippedError`, `SERequestStatusOfferChoiceMadeError`, `SERequestStatusReasonMissingError`, `SERequestStatusTransitionError`, `SERequestStatusUnknownRequestError`, `SERequestTriageError`, `SERequestTriageTransitionError`, `SERequestVoteDuplicateError`, `SERequestVoteError`, `SERequestVoteNotFoundError`, `SERequestVoteNotPublicError`
- `erp_devops.service.request.exceptions.request_status_errors`: class `SERequestStatusError(Exception)`; class `SERequestStatusFactoryOfferRefusedError(SERequestStatusError)`; class `SERequestStatusNotShippedError(SERequestStatusError)`; class `SERequestStatusOfferChoiceMadeError(SERequestStatusError)`; class `SERequestStatusReasonMissingError(SERequestStatusError)`; class `SERequestStatusTransitionError(SERequestStatusError)`; class `SERequestStatusUnknownRequestError(SERequestStatusError)`
- `erp_devops.service.request.status`: class `RequestStatusService(PagedService[RequestStatus, int, RequestStatus, NoPayload, RequestStatusQuery])`
  - `TRANSITIONS: ClassVar[Dict[RequestState, Tuple[RequestState, ...]]]`
  - `CHANNELS: ClassVar[Tuple[NoticeChannel, ...]]`
  - `VIEWS: ClassVar[Tuple[ReadView, ...]]`
  - `FACETS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, statuses: Optional[RequestStatusRepository]=None, votes: Optional[RequestVoteRepository]=None, requests: Optional[RequestRepository]=None, catalog: Optional[RequestNoticeCatalog]=None, clock: Optional[Callable[[], datetime]]=None, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: RequestStatus) -> RequestStatus`
  - `async def record(self, event: GithubRequestEvent) -> List[RequestStatus]`
  - `async def offer_factory(self, request: int) -> List[RequestNotice]`
  - `async def study_again(self, request: int) -> RequestStatus`
  - `async def get(self, key: int) -> Optional[RequestStatus]`
  - `async def get_own(self, company: str, request: int) -> RequestStatusItem`
  - `async def list(self, query: RequestStatusQuery) -> ListPage`
  - `async def list_notices(self, query: RequestStatusQuery) -> ListPage`
  - `async def list_declined(self) -> List[RequestStatus]`
  - `async def list_comments(self, company: str, request: int) -> List[RequestComment]`
  - `async def add_comment(self, company: str, request: int, posting: CommentPosting) -> RequestComment`
  - `async def rate(self, company: str, request: int, giving: RatingGiving) -> RequestRating`
  - `async def get_factory_offer(self, company: str, request: int) -> FactoryOffer`
  - `async def choose_factory_offer(self, company: str, request: int, choosing: OfferChoosing) -> FactoryOffer`
  - `async def update(self, key: int, change: NoPayload) -> RequestStatus`
  - `async def delete(self, key: int) -> None`
- `erp_devops.service.request.vote`: class `RequestVoteService(PagedService[RequestVote, Tuple[int, str], VoteCasting, NoPayload, RequestStatusQuery])`
  - `VIEWS: ClassVar[Tuple[ReadView, ...]]`
  - `FACETS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, votes: Optional[RequestVoteRepository]=None, statuses: Optional[RequestStatusService]=None, clock: Optional[Callable[[], datetime]]=None, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: VoteCasting) -> RequestVote`
  - `async def get(self, key: Tuple[int, str]) -> Optional[RequestVote]`
  - `async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote`
  - `async def delete(self, key: Tuple[int, str]) -> None`
  - `async def list(self, query: RequestStatusQuery) -> ListPage`
  - `async def list_company(self, query: RequestVoteQuery) -> RequestVotePage`
- `erp_devops.storage.request.exceptions`: re-exports `SERequestCommentRecordUnreadableError`, `SERequestIntakeRecordError`, `SERequestIntakeRecordStorageError`, `SERequestIntakeRecordUnreadableError`, `SERequestIntakeRecordUnwritableError`, `SERequestNoticeRecordUnreadableError`, `SERequestOfferChoiceRecordUnreadableError`, `SERequestRatingRecordUnreadableError`, `SERequestStatusRecordUnreadableError`, `SERequestStatusStorageError`, `SERequestVoteRecordUnreadableError`, `SERequestVoteStorageError`, `SERequestWebhookRecordUnreadableError`
- `erp_devops.storage.request.exceptions.request_status_storage_errors`: class `SERequestStatusStorageError(Exception)`; class `SERequestNoticeRecordUnreadableError(SERequestStatusStorageError)`; class `SERequestStatusRecordUnreadableError(SERequestStatusStorageError)`; class `SERequestWebhookRecordUnreadableError(SERequestStatusStorageError)`; class `SERequestCommentRecordUnreadableError(SERequestStatusStorageError)`; class `SERequestOfferChoiceRecordUnreadableError(SERequestStatusStorageError)`; class `SERequestRatingRecordUnreadableError(SERequestStatusStorageError)`
- `erp_devops.storage.request.status`: class `RequestStatusRepository(JsonLinesRepository[RequestStatus, int, RequestStatus, NoPayload, int], BaseRepository[RequestStatus, int, RequestStatus, NoPayload, int])`
  - `COMMENTS_FILE: ClassVar[str]`
  - `RATINGS_FILE: ClassVar[str]`
  - `OFFER_CHOICES_FILE: ClassVar[str]`
  - `def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, comments_path: Optional[Path]=None, ratings_path: Optional[Path]=None, offer_choices_path: Optional[Path]=None, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: RequestStatus) -> RequestStatus`
  - `async def read(self, key: int) -> Optional[RequestStatus]`
  - `async def update(self, key: int, change: NoPayload) -> RequestStatus`
  - `async def delete(self, key: int) -> None`
  - `async def list(self, query: int) -> List[RequestStatus]`
  - `async def list_latest(self) -> List[RequestStatus]`
  - `async def create_notice(self, payload: RequestNotice) -> RequestNotice`
  - `async def list_notices(self, company: str, channel: NoticeChannel) -> List[RequestNotice]`
  - `async def create_webhook(self, payload: RequestWebhook) -> RequestWebhook`
  - `async def list_webhooks(self, request: int) -> List[RequestWebhook]`
  - `async def create_comment(self, payload: RequestComment) -> RequestComment`
  - `async def list_comments(self, request: int, company: str) -> List[RequestComment]`
  - `async def create_rating(self, payload: RequestRating) -> RequestRating`
  - `async def read_rating(self, request: int, company: str) -> Optional[RequestRating]`
  - `async def create_offer_choice(self, payload: RequestOfferChoice) -> RequestOfferChoice`
  - `async def read_offer_choice(self, request: int, company: str) -> Optional[RequestOfferChoice]`
- `erp_devops.storage.request.vote`: class `RequestVoteRepository(JsonLinesRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int], BaseRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int])`
  - `def __init__(self, votes_path: Path, logger: Optional[Logger]=None) -> None`
  - `async def create(self, payload: RequestVote) -> RequestVote`
  - `async def read(self, key: Tuple[int, str]) -> Optional[RequestVote]`
  - `async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote`
  - `async def delete(self, key: Tuple[int, str]) -> None`
  - `async def list(self, query: int) -> List[RequestVote]`
  - `async def list_lines(self, company: str) -> List[RequestVote]`
- `erp_models.configuration.request.status_config.exceptions`: re-exports `SEInvalidRequestStatusConfigException`, `SERequestStatusConfigInvalidCommentsPath`, `SERequestStatusConfigInvalidNoticeCatalogPath`, `SERequestStatusConfigInvalidNoticesPath`, `SERequestStatusConfigInvalidOfferChoicesPath`, `SERequestStatusConfigInvalidRatingsPath`, `SERequestStatusConfigInvalidStatusesPath`, `SERequestStatusConfigInvalidStudiedLabel`, `SERequestStatusConfigInvalidVoteThreshold`, `SERequestStatusConfigInvalidVotesPath`, `SERequestStatusConfigInvalidWebhooksPath`
- `erp_models.configuration.request.status_config.exceptions.request_status_config_exceptions`: class `SEInvalidRequestStatusConfigException(Exception)`; class `SERequestStatusConfigInvalidNoticeCatalogPath(SEInvalidRequestStatusConfigException)`; class `SERequestStatusConfigInvalidNoticesPath(SEInvalidRequestStatusConfigException)`; class `SERequestStatusConfigInvalidStatusesPath(SEInvalidRequestStatusConfigException)`; class `SERequestStatusConfigInvalidStudiedLabel(SEInvalidRequestStatusConfigException)`; class `SERequestStatusConfigInvalidVoteThreshold(SEInvalidRequestStatusConfigException)`; class `SERequestStatusConfigInvalidVotesPath(SEInvalidRequestStatusConfigException)`; class `SERequestStatusConfigInvalidWebhooksPath(SEInvalidRequestStatusConfigException)`; class `SERequestStatusConfigInvalidCommentsPath(SEInvalidRequestStatusConfigException)`; class `SERequestStatusConfigInvalidOfferChoicesPath(SEInvalidRequestStatusConfigException)`; class `SERequestStatusConfigInvalidRatingsPath(SEInvalidRequestStatusConfigException)`
- `erp_models.configuration.request.status_config.status_config`: class `RequestStatusConfig(BaseModel)`
  - `VOTE_THRESHOLD_MIN: ClassVar[int]`
  - `SUFFIX: ClassVar[str]`
  - `CATALOG_SUFFIX: ClassVar[str]`
  - `vote_threshold: int`
  - `studied_label: str`
  - `statuses_path: str`
  - `notices_path: str`
  - `webhooks_path: str`
  - `votes_path: str`
  - `comments_path: str`
  - `ratings_path: str`
  - `offer_choices_path: str`
  - `notice_catalog_path: str`
- `erp_models.records.request.comment.comment`: class `RequestComment(BaseModel)`
  - `REQUEST_MIN: ClassVar[int]`
  - `TEXT_MAX: ClassVar[int]`
  - `request: int`
  - `company: str`
  - `text: str`
  - `created_at: datetime`
- `erp_models.records.request.comment.exceptions`: re-exports `SEInvalidRequestCommentException`, `SERequestCommentInvalidCompany`, `SERequestCommentInvalidCreatedAt`, `SERequestCommentInvalidRequest`, `SERequestCommentInvalidText`
- `erp_models.records.request.comment.exceptions.request_comment_exceptions`: class `SEInvalidRequestCommentException(Exception)`; class `SERequestCommentInvalidCompany(SEInvalidRequestCommentException)`; class `SERequestCommentInvalidCreatedAt(SEInvalidRequestCommentException)`; class `SERequestCommentInvalidRequest(SEInvalidRequestCommentException)`; class `SERequestCommentInvalidText(SEInvalidRequestCommentException)`
- `erp_models.records.request.offer_choice.enums`: class `OfferChoice(StrEnum)`
- `erp_models.records.request.offer_choice.exceptions`: re-exports `SEInvalidRequestOfferChoiceException`, `SERequestOfferChoiceInvalidChoice`, `SERequestOfferChoiceInvalidChosenAt`, `SERequestOfferChoiceInvalidCompany`, `SERequestOfferChoiceInvalidRequest`
- `erp_models.records.request.offer_choice.exceptions.request_offer_choice_exceptions`: class `SEInvalidRequestOfferChoiceException(Exception)`; class `SERequestOfferChoiceInvalidChoice(SEInvalidRequestOfferChoiceException)`; class `SERequestOfferChoiceInvalidChosenAt(SEInvalidRequestOfferChoiceException)`; class `SERequestOfferChoiceInvalidCompany(SEInvalidRequestOfferChoiceException)`; class `SERequestOfferChoiceInvalidRequest(SEInvalidRequestOfferChoiceException)`
- `erp_models.records.request.offer_choice.offer_choice`: class `RequestOfferChoice(BaseModel)`
  - `REQUEST_MIN: ClassVar[int]`
  - `request: int`
  - `company: str`
  - `choice: OfferChoice`
  - `chosen_at: datetime`
- `erp_models.records.request.rating.exceptions`: re-exports `SEInvalidRequestRatingException`, `SERequestRatingInvalidCompany`, `SERequestRatingInvalidRatedAt`, `SERequestRatingInvalidRating`, `SERequestRatingInvalidRequest`
- `erp_models.records.request.rating.exceptions.request_rating_exceptions`: class `SEInvalidRequestRatingException(Exception)`; class `SERequestRatingInvalidCompany(SEInvalidRequestRatingException)`; class `SERequestRatingInvalidRatedAt(SEInvalidRequestRatingException)`; class `SERequestRatingInvalidRating(SEInvalidRequestRatingException)`; class `SERequestRatingInvalidRequest(SEInvalidRequestRatingException)`
- … 156 more line(s) left out: read the files above.

### T1.47

Commits on `origin/develop`: `451728d99` T1.47: Folders grouped by domain in the service, storage and models layers.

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
- `erp_devops.api.lifespan`: class `AppLifespan`
  - `def __init__(self, mcp_server: Optional[MountedApp]=None, jobs: Optional[List[AsyncRunnable]]=None, mounted: Optional[List[MountedApp]]=None, logger: Optional[Logger]=None) -> None`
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
- … 1218 more line(s) left out: read the files above.
