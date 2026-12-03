# 🧭 Planner facts: T1.39

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `53398ab91` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket wait for its holder: plan around them.

- **T1.19** (open): `.github/scripts/erp_ci/spec_checks/__init__.py`, `.github/scripts/erp_ci/spec_checks/new_statements/__init__.py`, `.github/scripts/erp_ci/spec_checks/new_statements/commands/__init__.py`, `.github/scripts/erp_ci/spec_checks/new_statements/commands/new_statements_command.py`, `.github/scripts/erp_ci/spec_checks/new_statements/new_statements.py`, `.github/scripts/erp_ci/spec_checks/new_statements/statement_reader.py`, `.github/scripts/erp_ci/spec_checks/new_statements/unsourced_values.py`, `.github/scripts/erp_ci/spec_checks/report/__init__.py`, `.github/scripts/erp_ci/spec_checks/report/ai_findings.py`, `.github/scripts/erp_ci/spec_checks/report/commands/__init__.py`, `.github/scripts/erp_ci/spec_checks/report/commands/report_command.py`, `.github/scripts/erp_ci/spec_checks/report/report.py`, `.github/scripts/erp_ci/spec_checks/report/report_comment.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/__init__.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/commands/__init__.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/commands/tool_checks_command.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/id_checker.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/link_checker.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/template_checker.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/tool_checks.py`, `.github/scripts/spec_checks/new_statements.py`, `.github/scripts/spec_checks/report.py`, `.github/scripts/spec_checks/tool_checks.py`, `.github/workflows/spec-checks.yml`, `docs/technical/delivery/ci-cd-and-stages.md`, `tests/ci/spec_checks/new_statements/helpers.py`, `tests/ci/spec_checks/new_statements/test_new_statements.py`, `tests/ci/spec_checks/new_statements/test_resolver_reuse.py`, `tests/ci/spec_checks/new_statements/test_unsourced_values.py`, `tests/ci/spec_checks/report/helpers.py`, `tests/ci/spec_checks/report/test_ai_findings.py`, `tests/ci/spec_checks/report/test_report_comment.py`, `tests/ci/spec_checks/report/test_report_resolver_reuse.py`, `tests/ci/spec_checks/report/test_report_result.py`, `tests/ci/spec_checks/report/test_resolver_reuse.py`, `tests/ci/spec_checks/tool_checks/helpers.py`, `tests/ci/spec_checks/tool_checks/test_id_check.py`, `tests/ci/spec_checks/tool_checks/test_link_check.py`, `tests/ci/spec_checks/tool_checks/test_resolver_reuse.py`, `tests/ci/spec_checks/tool_checks/test_template_check.py`, `tests/ci/spec_checks/tool_checks/test_tool_checks_resolver_reuse.py`, `tests/ci/workflows/spec_checks/test_spec_checks_workflow.py`, `tests/ci/workflows/test_workflow_security.py`

## 🧩 Shared files

Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the ticket must change it.

| File | Held by |
| --- | --- |
| `backend/README.md` | free |
| `backend/README.md` | free |
| `backend/shared/README.md` | free |
| `docs/technical/delivery/ci-cd-and-stages.md` | T1.19 |
| `frontend/README.md` | free |
| `frontend/packages/README.md` | free |
| `infra/README.md` | free |
| `package.json` | free |
| `packs/README.md` | free |
| `pnpm-lock.yaml` | free |
| `pnpm-workspace.yaml` | free |
| `pyproject.toml` | free |
| `uv.lock` | free |

The other 32 page(s) of `docs/technical/` are free.

## 📁 Folders at or near the folder limit (AGENT.md, File shape)

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/models, backend/shared/context, backend/shared/entities, tests/conventions). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/models/src/erp_models/errors/error_catalogs/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/errors/error_code_entries/exceptions` | 5 of 5 | none |
| `backend/models/src/erp_models/events/event_envelopes/exceptions/fields` | 5 of 5 | none |
| `backend/models/src/erp_models/ids/exceptions` | 4 of 5 | none |
| `backend/models/src/erp_models/money/money/exceptions` | 4 of 5 | none |
| `backend/models/tests/catalogs/yaml_catalog` | 4 of 5 | none |
| `backend/shared/context/src/erp_context/models/context` | 4 of 5 | none |
| `backend/shared/context/src/erp_context/models/context/exceptions/context_config` | 5 of 5 | none |
| `backend/shared/context/src/erp_context/models/context/exceptions/record_ref` | 4 of 5 | none |
| `backend/shared/context/src/erp_context/models/refusals/exceptions/access` | 4 of 5 | none |
| `backend/shared/context/src/erp_context/models/refusals/exceptions/codes/identity` | 4 of 5 | none |
| `backend/shared/context/src/erp_context/models/refusals/exceptions/problems/identity` | 5 of 5 | none |
| `backend/shared/context/src/erp_context/models/rights/exceptions` | 4 of 5 | none |
| `backend/shared/context/tests/api/rights` | 4 of 5 | none |
| `backend/shared/context/tests/models/context` | 4 of 5 | none |
| `backend/shared/context/tests/service/rights` | 4 of 5 | none |
| `tests/conventions` | 5 of 5 | none |
| `tests/conventions/harness` | 5 of 5 | none |
| `tests/conventions/scanner` | 5 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T0.09

Commits on `origin/develop`: `d22eb2e2e` T0.09: Company context and rights middleware.

- `erp_context.api.company_contexts.company_context_middleware`: class `CompanyContextMiddleware`
  - `WEBSOCKET_POLICY_VIOLATION: ClassVar[int]`
  - `def __init__(self, app: ASGIApp, config: ContextConfig, context: CompanyContextService, builder: ProblemBuilder, logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None`
- `erp_context.api.problems.problem_builder`: class `ProblemBuilder`
  - `def __init__(self, catalog: RefusalCatalog, logger: Optional[Logger]=None) -> None`
  - `def build(self, error: SEAccessError, request_id: Optional[str]) -> Problem`
- `erp_context.api.problems.problem`: class `ProblemResponse(JSONResponse)`
  - `@classmethod def of(cls, problem: Problem) -> ProblemResponse`
- `erp_context.api.refusal_handlers.refusal_handler`: class `RefusalHandler`
  - `def __init__(self, builder: ProblemBuilder, context: CompanyContextService, logger: Optional[Logger]=None) -> None`
  - `async def __call__(self, request: Request, error: SEAccessError) -> ProblemResponse`
- `erp_context.api.rights.rights_guard`: class `RightsGuard`
  - `def __init__(self, rights: RightsService, context: CompanyContextService, logger: Optional[Logger]=None) -> None`
  - `def check(self, action: str, record: RecordRef) -> None`
- `erp_models.configuration.context_configs.context_config`: class `ContextConfig(ErpModel)`
  - `company_header: str`
  - `user_header: str`
  - `request_header: str`
  - `public_paths: List[str]`
- `erp_models.context.exceptions`: re-exports `SEContextConfigInvalidCompanyHeader`, `SEContextConfigInvalidPublicPaths`, `SEContextConfigInvalidRequestHeader`, `SEContextConfigInvalidUserHeader`, `SEInvalidContextConfigException`, `SEInvalidRecordRefException`, `SEInvalidRequestContextException`, `SEInvalidUserContextException`, `SERecordRefInvalidCompanyId`, `SERecordRefInvalidRecordId`, `SERecordRefInvalidRecordType`, `SERequestContextInvalidRequestId`, `SERequestContextInvalidUser`, `SEUserContextInvalidCompanyId`, `SEUserContextInvalidUserId`
- `erp_context.models.context.exceptions.context_config.se_context_config_invalid_company_header`: class `SEContextConfigInvalidCompanyHeader(SEInvalidContextConfigException)`
- `erp_context.models.context.exceptions.context_config.se_context_config_invalid_public_paths`: class `SEContextConfigInvalidPublicPaths(SEInvalidContextConfigException)`
- `erp_context.models.context.exceptions.context_config.se_context_config_invalid_request_header`: class `SEContextConfigInvalidRequestHeader(SEInvalidContextConfigException)`
- `erp_context.models.context.exceptions.context_config.se_context_config_invalid_user_header`: class `SEContextConfigInvalidUserHeader(SEInvalidContextConfigException)`
- `erp_context.models.context.exceptions.context_config.se_invalid_context_config_exception`: class `SEInvalidContextConfigException(SEInvalidModelException)`
- `erp_context.models.context.exceptions.record_ref.se_invalid_record_ref_exception`: class `SEInvalidRecordRefException(SEInvalidModelException)`
- `erp_context.models.context.exceptions.record_ref.se_record_ref_invalid_company_id`: class `SERecordRefInvalidCompanyId(SEInvalidRecordRefException)`
- `erp_context.models.context.exceptions.record_ref.se_record_ref_invalid_record_id`: class `SERecordRefInvalidRecordId(SEInvalidRecordRefException)`
- `erp_context.models.context.exceptions.record_ref.se_record_ref_invalid_record_type`: class `SERecordRefInvalidRecordType(SEInvalidRecordRefException)`
- `erp_context.models.context.exceptions.request_context.se_invalid_request_context_exception`: class `SEInvalidRequestContextException(SEInvalidModelException)`
- `erp_context.models.context.exceptions.request_context.se_request_context_invalid_request_id`: class `SERequestContextInvalidRequestId(SEInvalidRequestContextException)`
- `erp_context.models.context.exceptions.request_context.se_request_context_invalid_user`: class `SERequestContextInvalidUser(SEInvalidRequestContextException)`
- `erp_context.models.context.exceptions.user_context.se_invalid_user_context_exception`: class `SEInvalidUserContextException(SEInvalidModelException)`
- `erp_context.models.context.exceptions.user_context.se_user_context_invalid_company_id`: class `SEUserContextInvalidCompanyId(SEInvalidUserContextException)`
- `erp_context.models.context.exceptions.user_context.se_user_context_invalid_user_id`: class `SEUserContextInvalidUserId(SEInvalidUserContextException)`
- `erp_models.context.record_refs.record_ref`: class `RecordRef(FrozenErpModel)`
  - `record_type: str`
  - `company_id: CompanyId`
  - `record_id: Optional[str]`
- `erp_models.context.request_contexts.request_context`: class `RequestContext(FrozenErpModel)`
  - `user: UserContext`
  - `request_id: str`
- `erp_models.context.user_contexts.user_context`: class `UserContext(FrozenErpModel)`
  - `user_id: str`
  - `company_id: CompanyId`
- `erp_models.context.enums`: re-exports `RefusalReason`
- `erp_models.context.enums`: class `RefusalReason(StrEnum)`
- `erp_context.models.refusals.exceptions`: re-exports `SEAccessDeniedError`, `SEAccessError`, `SEAccessNoCompanyError`, `SEAccessNoUserError`, `SEInvalidProblemException`, `SEInvalidRefusalCatalogException`, `SEInvalidRefusalCodeException`, `SEProblemInvalidAction`, `SEProblemInvalidCode`, `SEProblemInvalidDetail`, `SEProblemInvalidInstance`, `SEProblemInvalidReference`, `SEProblemInvalidStatus`, `SEProblemInvalidTitle`, `SEProblemInvalidType`, `SERefusalCatalogInvalidEntries`, `SERefusalCatalogUnreadable`, `SERefusalCodeInvalidActionKey`, `SERefusalCodeInvalidCode`, `SERefusalCodeInvalidReason`, `SERefusalCodeInvalidReference`, `SERefusalCodeInvalidStatus`, `SERefusalCodeInvalidTitleKey`, `SERefusalCodeInvalidWhyKey`
- `erp_context.models.refusals.exceptions.access.se_access_denied_error`: class `SEAccessDeniedError(SEAccessError)`
  - `CODE: ClassVar[str]`
- `erp_models.exceptions.errors.access_errors`: class `SEAccessError(SEError)`
  - `CODE: ClassVar[str]`
  - `def __init__(self, reason: RefusalReason, message: str) -> None`
- `erp_context.models.refusals.exceptions.access.se_access_no_company_error`: class `SEAccessNoCompanyError(SEAccessError)`
  - `CODE: ClassVar[str]`
- `erp_context.models.refusals.exceptions.access.se_access_no_user_error`: class `SEAccessNoUserError(SEAccessError)`
  - `CODE: ClassVar[str]`
- `erp_models.catalogs.refusals.exceptions.refusal_catalog_exceptions`: class `SEInvalidRefusalCatalogException(SEInvalidModelException)`
- `erp_context.models.refusals.exceptions.catalogs.se_refusal_catalog_invalid_entries`: class `SERefusalCatalogInvalidEntries(SEInvalidRefusalCatalogException)`
- `erp_context.models.refusals.exceptions.catalogs.se_refusal_catalog_unreadable`: class `SERefusalCatalogUnreadable(SEInvalidRefusalCatalogException)`
- `erp_context.models.refusals.exceptions.codes.identity.se_refusal_code_invalid_code`: class `SERefusalCodeInvalidCode(SEInvalidRefusalCodeException)`
- `erp_context.models.refusals.exceptions.codes.identity.se_refusal_code_invalid_reason`: class `SERefusalCodeInvalidReason(SEInvalidRefusalCodeException)`
- `erp_context.models.refusals.exceptions.codes.identity.se_refusal_code_invalid_reference`: class `SERefusalCodeInvalidReference(SEInvalidRefusalCodeException)`
- `erp_context.models.refusals.exceptions.codes.identity.se_refusal_code_invalid_status`: class `SERefusalCodeInvalidStatus(SEInvalidRefusalCodeException)`
- `erp_context.models.refusals.exceptions.codes.keys.se_refusal_code_invalid_action_key`: class `SERefusalCodeInvalidActionKey(SEInvalidRefusalCodeException)`
- `erp_context.models.refusals.exceptions.codes.keys.se_refusal_code_invalid_title_key`: class `SERefusalCodeInvalidTitleKey(SEInvalidRefusalCodeException)`
- `erp_context.models.refusals.exceptions.codes.keys.se_refusal_code_invalid_why_key`: class `SERefusalCodeInvalidWhyKey(SEInvalidRefusalCodeException)`
- `erp_context.models.refusals.exceptions.codes.se_invalid_refusal_code_exception`: class `SEInvalidRefusalCodeException(SEInvalidModelException)`
- `erp_context.models.refusals.exceptions.problems.identity.se_problem_invalid_code`: class `SEProblemInvalidCode(SEInvalidProblemException)`
- `erp_context.models.refusals.exceptions.problems.identity.se_problem_invalid_instance`: class `SEProblemInvalidInstance(SEInvalidProblemException)`
- `erp_context.models.refusals.exceptions.problems.identity.se_problem_invalid_reference`: class `SEProblemInvalidReference(SEInvalidProblemException)`
- `erp_context.models.refusals.exceptions.problems.identity.se_problem_invalid_status`: class `SEProblemInvalidStatus(SEInvalidProblemException)`
- `erp_context.models.refusals.exceptions.problems.identity.se_problem_invalid_type`: class `SEProblemInvalidType(SEInvalidProblemException)`
- `erp_context.models.refusals.exceptions.problems.message.se_problem_invalid_action`: class `SEProblemInvalidAction(SEInvalidProblemException)`
- `erp_context.models.refusals.exceptions.problems.message.se_problem_invalid_detail`: class `SEProblemInvalidDetail(SEInvalidProblemException)`
- `erp_context.models.refusals.exceptions.problems.message.se_problem_invalid_title`: class `SEProblemInvalidTitle(SEInvalidProblemException)`
- `erp_context.models.refusals.exceptions.problems.se_invalid_problem_exception`: class `SEInvalidProblemException(SEInvalidModelException)`
- `erp_models.schema.responses.problems.problem`: class `Problem(FrozenErpModel)`
  - `CODE_PATTERN: ClassVar[str]`
  - `KEY_PATTERN: ClassVar[str]`
  - `STATUS_MIN: ClassVar[int]`
  - `STATUS_MAX: ClassVar[int]`
  - `type: str`
  - `title: str`
  - `status: int`
  - `detail: str`
  - `code: str`
  - `action: str`
  - `reference: str`
  - `instance: Optional[str]`
- `erp_models.catalogs.refusals.refusal_catalog`: class `RefusalCatalog(YamlCatalog)`
  - `UNREADABLE: ClassVar[Type[Exception]]`
  - `entries: List[RefusalCode]`
  - `def code_for(self, reason: RefusalReason) -> RefusalCode`
- `erp_models.catalogs.refusals.refusal_code`: class `RefusalCode(FrozenErpModel)`
  - `CODE_PATTERN: ClassVar[str]`
  - `KEY_PATTERN: ClassVar[str]`
  - `STATUS_MIN: ClassVar[int]`
  - `STATUS_MAX: ClassVar[int]`
  - `reason: RefusalReason`
  - `code: str`
  - `status: int`
  - `title_key: str`
  - `why_key: str`
  - `action_key: str`
  - `reference: str`
- `erp_context.models.rights.enums`: re-exports `PolicyEffect`
- `erp_context.models.rights.enums`: class `PolicyEffect(StrEnum)`
- `erp_context.models.rights.exceptions`: re-exports `SEInvalidRightsDecisionException`, `SERightsDecisionInconsistent`, `SERightsDecisionInvalidAllowed`, `SERightsDecisionInvalidReason`
- `erp_context.models.rights.exceptions.se_invalid_rights_decision_exception`: class `SEInvalidRightsDecisionException(SEInvalidModelException)`
- `erp_context.models.rights.exceptions.se_rights_decision_inconsistent`: class `SERightsDecisionInconsistent(SEInvalidRightsDecisionException)`
- `erp_context.models.rights.exceptions.se_rights_decision_invalid_allowed`: class `SERightsDecisionInvalidAllowed(SEInvalidRightsDecisionException)`
- `erp_context.models.rights.exceptions.se_rights_decision_invalid_reason`: class `SERightsDecisionInvalidReason(SEInvalidRightsDecisionException)`
- `erp_models.context.rights_decisions.rights_decision`: class `RightsDecision(FrozenErpModel)`
  - `allowed: bool`
  - `reason: Optional[RefusalReason]`
- `erp_context.service.company_contexts.company_context`: class `CompanyContextService`
  - `def __init__(self, store: RequestContextStore, logger: Optional[Logger]=None) -> None`
  - `def bind(self, context: RequestContext) -> Token[Optional[RequestContext]]`
  - `def release(self, token: Token[Optional[RequestContext]]) -> None`
  - `def peek(self) -> Optional[RequestContext]`
  - `def current(self) -> RequestContext`
- `erp_context.service.policies.policy`: class `Policy(ABC)`
  - `def vote(self, user: UserContext, action: str, record: RecordRef) -> PolicyEffect`
- `erp_context.service.rights.rights`: class `RightsService`
  - `def __init__(self, policies: List[Policy], catalog: RefusalCatalog, logger: Optional[Logger]=None) -> None`
  - `def decide(self, user: UserContext, action: str, record: RecordRef) -> RightsDecision`
  - `def allowed(self, user: UserContext, action: str, record: RecordRef) -> bool`
  - `def enforce(self, user: UserContext, action: str, record: RecordRef) -> None`
- `erp_context.storage.request_contexts.request_context`: class `RequestContextStore`
  - `CURRENT: ClassVar[ContextVar[Optional[RequestContext]]]`
  - `def set(self, context: RequestContext) -> Token[Optional[RequestContext]]`
  - `def get(self) -> Optional[RequestContext]`
  - `def reset(self, token: Token[Optional[RequestContext]]) -> None`
