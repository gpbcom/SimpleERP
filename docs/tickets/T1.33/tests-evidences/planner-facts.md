# 🧭 Planner facts: T1.33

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

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (frontend/devops). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

- None: every such folder holds fewer than 4 Python files.

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.09

Commits on `origin/develop`: `5249a7b18` T1.09: Intake screens.

- `frontend/devops/src/App.vue`: component `App`
- `frontend/devops/src/app/createDevopsApp.ts`
  - `export function createDevopsApp(): VueApp`
- `frontend/devops/src/i18n/createDevopsI18n.ts`
  - `export type Params`
  - `export type Translate`
  - `export interface DevopsI18n`
  - `export const i18nKey: InjectionKey<DevopsI18n>`
  - `export function pickLanguage(tag: string): string`
  - `export function createDevopsI18n(tag: string`
- `frontend/devops/src/lists/usePagedList.ts`
  - `export const PAGE_SIZE`
  - `export type ListState`
  - `export interface Page<T>`
  - `export type PageQuery`
  - `export interface PagedList<T>`
  - `export function usePagedList<T>(fetchPage: (query: PageQuery)`
- `frontend/devops/src/navigation/items.ts`
  - `export interface NavigationItem`
  - `export const navigationItems: NavigationItem[]`
- `frontend/devops/src/network/useLoadProgress.ts`
  - `export interface LoadProgress`
  - `export function useLoadProgress(thresholdMs`
- `frontend/devops/src/network/useOnline.ts`
  - `export interface OnlineState`
  - `export function useOnline(): OnlineState`
- `frontend/devops/src/router/createDevopsRouter.ts`
  - `export function createDevopsRouter(): Router`
- `frontend/devops/src/router/routes.ts`
  - `export const routes: RouteRecordRaw[]`
- `frontend/devops/src/screenshot/maskPixels.ts`
  - `export interface MaskArea`
  - `export function maskPixels(`
- `frontend/devops/src/screenshot/maskScreenshot.ts`
  - `export async function maskScreenshot(image: Blob, areas: MaskArea[]): Promise<Blob>`
- `frontend/devops/src/shell/AppShell.vue`: component `AppShell`
- `frontend/devops/src/views/intake/intakeRoutes.ts`
  - `export const intakeRoutes: RouteRecordRaw[]`
- `frontend/devops/src/views/lists/listRoutes.ts`
  - `export const listRoutes: RouteRecordRaw[]`

### T1.23

Commits on `origin/develop`: `31c5cd12b` T1.23: Revisions from maintainers' comments.

- No Python or TypeScript source module: nothing to pin.

### T1.25

Commits on `origin/develop`: `57ed747db` T1.25: Costs, budgets and quality.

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
  - `def get_agent_run_service(request: Request) -> DevopsAgentRunService`
  - `def get_agent_rights_service(request: Request) -> DevopsAgentRightsService`
  - `def get_audit_service(request: Request) -> AuditService`
  - `def get_budget_service(request: Request) -> BudgetService`
- `erp_devops.api.exception_handlers.operation_problem_handler`: class `OperationProblemHandler(ReadProblemHandler)`
  - `ANSWERS: ClassVar[Dict[type, Tuple[str, int]]]`
  - `INVALID_REQUESTS: ClassVar[Tuple[type, ...]]`
- `erp_devops.api.role_guard`: class `RoleGuard`
  - `HEADER: ClassVar[str]`
  - `MAINTAINER: ClassVar[str]`
  - `HOSTING_ENGINEER: ClassVar[str]`
  - `OWNER: ClassVar[str]`
  - `def __init__(self, allowed: Tuple[str, ...], logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, request: Request) -> str`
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
- `erp_devops.api.v1.costs.costs_router`: class `CostsRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, costs: CostService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def page(self, page: Annotated[int, Query(ge=RequestCostsPage.PAGE_MIN, description='The page, from the first.')]=1, size: Annotated[int, Query(ge=RequestCostsPage.SIZE_MIN, le=RequestCostsPage.SIZE_MAX, description='How many requests a page holds.')]=50) -> Dict[str, JsonValue]`
  - `async def request_costs(self, request_id: Annotated[int, Path(ge=RequestCosts.REQUEST_MIN, description='The request number.')]) -> Dict[str, JsonValue]`
- `erp_devops.api.v1.quality.quality_router`: class `QualityRouter(ResourceRouter)`
  - `PREFIX: ClassVar[str]`
  - `READERS: ClassVar[Tuple[str, ...]]`
  - `def __init__(self, quality: QualityService, logger: Optional[Logger]=None) -> None`
  - `@property def router(self) -> APIRouter`
  - `async def report(self, period_from: Annotated[datetime, Query(alias='from', description='The start of the period, included.')], period_to: Annotated[datetime, Query(alias='to', description='The end of the period, excluded.')]) -> Dict[str, JsonValue]`
- `erp_devops.models.budgets.budget_notice`: class `BudgetNotice(BaseModel)`
  - `REQUEST_MIN: ClassVar[int]`
  - `THRESHOLD_PCT_MIN: ClassVar[int]`
  - `THRESHOLD_PCT_MAX: ClassVar[int]`
  - `SPENT_EUR_MIN: ClassVar[Decimal]`
  - `AMOUNT_EUR_MIN: ClassVar[Decimal]`
  - `RECIPIENTS_DEFAULT: ClassVar[str]`
  - `request: int`
  - `notice_kind: BudgetNoticeKind`
  - `threshold_pct: int`
  - `spent_eur: Decimal`
  - `amount_eur: Decimal`
  - `raised_at: datetime`
  - `recipients: str`
- `erp_devops.models.budgets.budget_status`: class `BudgetStatus(BaseModel)`
  - `REQUEST_MIN: ClassVar[int]`
  - `AMOUNT_EUR_MIN: ClassVar[Decimal]`
  - `SPENT_EUR_MIN: ClassVar[Decimal]`
  - `SHARE_PCT_MIN: ClassVar[Decimal]`
  - `THRESHOLD_PCT_MIN: ClassVar[int]`
  - `THRESHOLD_PCT_MAX: ClassVar[int]`
  - `request: int`
  - `amount_eur: Optional[Decimal]`
  - `spent_eur: Decimal`
  - `share_pct: Decimal`
  - `state: BudgetState`
  - `thresholds_reached: List[int]`
- `erp_devops.models.budgets.enums`: class `AdmissionDecision(StrEnum)`; class `BudgetNoticeKind(StrEnum)`; class `BudgetState(StrEnum)`
- `erp_devops.models.budgets.exceptions`: re-exports `SEBudgetNoticeInvalidAmountEur`, `SEBudgetNoticeInvalidNoticeKind`, `SEBudgetNoticeInvalidRaisedAt`, `SEBudgetNoticeInvalidRecipients`, `SEBudgetNoticeInvalidRequest`, `SEBudgetNoticeInvalidSpentEur`, `SEBudgetNoticeInvalidThresholdPct`, `SEBudgetStatusInvalidAmountEur`, `SEBudgetStatusInvalidRequest`, `SEBudgetStatusInvalidSharePct`, `SEBudgetStatusInvalidSpentEur`, `SEBudgetStatusInvalidState`, `SEBudgetStatusInvalidThresholdsReached`, `SEInvalidBudgetNoticeException`, `SEInvalidBudgetStatusException`, `SEInvalidRequestBudgetException`, `SEInvalidRunAdmissionException`, `SERequestBudgetInvalidAmountEur`, `SERequestBudgetInvalidRequest`, `SERequestBudgetInvalidSetAt`, `SERequestBudgetInvalidSetBy`, `SERunAdmissionInvalidDecision`, `SERunAdmissionInvalidRequest`, `SERunAdmissionInvalidStatus`, `SERunAdmissionInvalidTurnLimit`, `SERunAdmissionInvalidWorkKind`
- `erp_devops.models.budgets.exceptions.budget_notice_exceptions`: class `SEInvalidBudgetNoticeException(Exception)`; class `SEBudgetNoticeInvalidAmountEur(SEInvalidBudgetNoticeException)`; class `SEBudgetNoticeInvalidNoticeKind(SEInvalidBudgetNoticeException)`; class `SEBudgetNoticeInvalidRaisedAt(SEInvalidBudgetNoticeException)`; class `SEBudgetNoticeInvalidRecipients(SEInvalidBudgetNoticeException)`; class `SEBudgetNoticeInvalidRequest(SEInvalidBudgetNoticeException)`; class `SEBudgetNoticeInvalidSpentEur(SEInvalidBudgetNoticeException)`; class `SEBudgetNoticeInvalidThresholdPct(SEInvalidBudgetNoticeException)`
- `erp_devops.models.budgets.exceptions.budget_status_exceptions`: class `SEInvalidBudgetStatusException(Exception)`; class `SEBudgetStatusInvalidAmountEur(SEInvalidBudgetStatusException)`; class `SEBudgetStatusInvalidRequest(SEInvalidBudgetStatusException)`; class `SEBudgetStatusInvalidSharePct(SEInvalidBudgetStatusException)`; class `SEBudgetStatusInvalidSpentEur(SEInvalidBudgetStatusException)`; class `SEBudgetStatusInvalidState(SEInvalidBudgetStatusException)`; class `SEBudgetStatusInvalidThresholdsReached(SEInvalidBudgetStatusException)`
- `erp_devops.models.quality.enums`: class `KpiName(StrEnum)`
- `erp_devops.models.quality.exceptions`: re-exports `SEEvaluationCaseInvalidApprovedFirstTime`, `SEEvaluationCaseInvalidCandidateCommitsRejected`, `SEEvaluationCaseInvalidFirstCandidatePassed`, `SEEvaluationCaseInvalidKind`, `SEEvaluationCaseInvalidReleasedAt`, `SEEvaluationCaseInvalidRequestId`, `SEEvaluationCaseInvalidRequestedAt`, `SEEvaluationCaseInvalidRevisionRuns`, `SEEvaluationCaseInvalidSpecChecksPassed`, `SEEvaluationCaseInvalidSpecChecksRun`, `SEEvaluationCaseInvalidUserTicketAt`, `SEInvalidEvaluationCaseException`, `SEInvalidKindQualityException`, `SEInvalidKpiFigureException`, `SEInvalidQualityReportException`, `SEKindQualityInvalidFigures`, `SEKindQualityInvalidKind`, `SEKindQualityInvalidMessage`, `SEKindQualityInvalidRunCount`, `SEKpiFigureInvalidEnough`, `SEKpiFigureInvalidName`, `SEKpiFigureInvalidSampleSize`, `SEKpiFigureInvalidUnit`, `SEKpiFigureInvalidValue`, `SEQualityReportInvalidEnough`, `SEQualityReportInvalidMessage`, `SEQualityReportInvalidOverall`, `SEQualityReportInvalidPerKind`, `SEQualityReportInvalidPeriodFrom`, `SEQualityReportInvalidPeriodTo`
- `erp_devops.models.quality.exceptions.quality_report_exceptions`: class `SEInvalidQualityReportException(Exception)`; class `SEQualityReportInvalidEnough(SEInvalidQualityReportException)`; class `SEQualityReportInvalidMessage(SEInvalidQualityReportException)`; class `SEQualityReportInvalidOverall(SEInvalidQualityReportException)`; class `SEQualityReportInvalidPerKind(SEInvalidQualityReportException)`; class `SEQualityReportInvalidPeriodFrom(SEInvalidQualityReportException)`; class `SEQualityReportInvalidPeriodTo(SEInvalidQualityReportException)`
- `erp_devops.models.quality.quality_report`: class `QualityReport(BaseModel)`
  - `NOT_ENOUGH_MESSAGE: ClassVar[str]`
  - `period_from: datetime`
  - `period_to: datetime`
  - `overall: List[KpiFigure]`
  - `per_kind: List[KindQuality]`
  - `enough: bool`
  - `message: Optional[str]`
- `erp_devops.service.quality.exceptions`: re-exports `SEQualityError`, `SEQualityInvalidPeriodError`
- `erp_devops.service.quality.exceptions.quality_errors`: class `SEQualityError(Exception)`; class `SEQualityInvalidPeriodError(SEQualityError)`
