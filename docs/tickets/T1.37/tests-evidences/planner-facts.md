# 🧭 Planner facts: T1.37

Written by `.claude/scripts/tickets/planning/planner_facts.py` on `53398ab91` before the planner ran (LV-P0-06, TKT-3). The planner uses them as they are and does not search for them again.

## 🔒 Open tickets and the files they hold (file lock, TKT-16)

A task of this plan that changes one of these files, or a file under one of these folders, makes the ticket wait for its holder: plan around them.

- **T1.19** (open): `.github/scripts/erp_ci/spec_checks/__init__.py`, `.github/scripts/erp_ci/spec_checks/new_statements/__init__.py`, `.github/scripts/erp_ci/spec_checks/new_statements/commands/__init__.py`, `.github/scripts/erp_ci/spec_checks/new_statements/commands/new_statements_command.py`, `.github/scripts/erp_ci/spec_checks/new_statements/new_statements.py`, `.github/scripts/erp_ci/spec_checks/new_statements/statement_reader.py`, `.github/scripts/erp_ci/spec_checks/new_statements/unsourced_values.py`, `.github/scripts/erp_ci/spec_checks/report/__init__.py`, `.github/scripts/erp_ci/spec_checks/report/ai_findings.py`, `.github/scripts/erp_ci/spec_checks/report/commands/__init__.py`, `.github/scripts/erp_ci/spec_checks/report/commands/report_command.py`, `.github/scripts/erp_ci/spec_checks/report/report.py`, `.github/scripts/erp_ci/spec_checks/report/report_comment.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/__init__.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/commands/__init__.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/commands/tool_checks_command.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/id_checker.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/link_checker.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/template_checker.py`, `.github/scripts/erp_ci/spec_checks/tool_checks/tool_checks.py`, `.github/scripts/spec_checks/new_statements.py`, `.github/scripts/spec_checks/report.py`, `.github/scripts/spec_checks/tool_checks.py`, `.github/workflows/spec-checks.yml`, `docs/technical/delivery/ci-cd-and-stages.md`, `tests/ci/spec_checks/new_statements/helpers.py`, `tests/ci/spec_checks/new_statements/test_new_statements.py`, `tests/ci/spec_checks/new_statements/test_resolver_reuse.py`, `tests/ci/spec_checks/new_statements/test_unsourced_values.py`, `tests/ci/spec_checks/report/helpers.py`, `tests/ci/spec_checks/report/test_ai_findings.py`, `tests/ci/spec_checks/report/test_report_comment.py`, `tests/ci/spec_checks/report/test_report_resolver_reuse.py`, `tests/ci/spec_checks/report/test_report_result.py`, `tests/ci/spec_checks/report/test_resolver_reuse.py`, `tests/ci/spec_checks/tool_checks/helpers.py`, `tests/ci/spec_checks/tool_checks/test_id_check.py`, `tests/ci/spec_checks/tool_checks/test_link_check.py`, `tests/ci/spec_checks/tool_checks/test_resolver_reuse.py`, `tests/ci/spec_checks/tool_checks/test_template_check.py`, `tests/ci/spec_checks/tool_checks/test_tool_checks_resolver_reuse.py`, `tests/ci/workflows/spec_checks/test_spec_checks_workflow.py`, `tests/ci/workflows/test_workflow_security.py`

## 🧩 Shared files

Files no area lock covers, that several tickets tend to change. Give each to one task only, and only when the ticket must change it.

| File | Held by |
| --- | --- |
| `backend/README.md` | free |
| `backend/services/README.md` | free |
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

The limit is 5 Python files a folder, `__init__.py` and `conftest.py` left out, counted in the folders of the ticket's areas (backend/services/devops, backend/services/platform, docs, frontend/packages, infra/compose, tests/ci, tests/infra, tests/layout). A task that adds a file to a folder at the limit plans a sub-folder and moves the files by entity type.

| Folder | Python files | Open tickets adding files |
| --- | --- | --- |
| `backend/services/devops/src/erp_devops/models/config/intake/exceptions/github_app_config/identity` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/config/intake/exceptions/intake_config/paths` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/config/triage_targets/exceptions/triage_targets_config` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/github/exceptions/github_issue` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/github/exceptions/github_issue_draft` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/github/exceptions/user_feature` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/github/exceptions/user_ticket` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/intake/exceptions/intake_record` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/intake/exceptions/intake_submission` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/intake/exceptions/mask_region` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reach/exceptions` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/enums` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/list_page` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/page_filter` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/read_issue` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/request_filter` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/request_item/details` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/request_item/identity` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/ticket_draft` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/triage_summary` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/user_feature_item` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/user_ticket_detail/scalars` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/reads/exceptions/user_ticket_item` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/requests/exceptions/bug_or_feature_request` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/requests/exceptions/request_status` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/sanitising/exceptions` | 4 of 5 | none |
| `backend/services/devops/src/erp_devops/models/triage/exceptions/triage/fields` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/models/vulnerabilities/exceptions/fields` | 5 of 5 | none |
| `backend/services/devops/src/erp_devops/service/reads` | 4 of 5 | none |
| `backend/services/devops/tests/api/v1/intake/requests` | 4 of 5 | none |
| `backend/services/devops/tests/boundary` | 4 of 5 | none |
| `backend/services/devops/tests/conf` | 4 of 5 | none |
| `backend/services/devops/tests/service/intake/intake_service` | 5 of 5 | none |
| `backend/services/devops/tests/service/triage/triage_service` | 5 of 5 | none |
| `backend/services/devops/tests/storage/github/github_app_client` | 5 of 5 | none |
| `backend/services/devops/tests/support/stand_in` | 5 of 5 | none |
| `backend/services/platform/src/erp_platform/models/problems/exceptions` | 5 of 5 | none |
| `tests/ci/approval_guard` | 5 of 5 | none |
| `tests/ci/detect_changes` | 5 of 5 | none |
| `tests/ci/draft_pull_request` | 5 of 5 | none |
| `tests/ci/feature_study/study_note` | 5 of 5 | none |
| `tests/ci/rulesets` | 4 of 5 | none |
| `tests/ci/run_checkpoint` | 5 of 5 | none |
| `tests/ci/spec_checks/new_statements` | 4 of 5 | T1.19 |
| `tests/ci/spec_checks/report` | 5 of 5 | T1.19 |
| `tests/ci/spec_checks/tool_checks` | 5 of 5 | T1.19 |
| `tests/ci/specs_feature` | 4 of 5 | none |
| `tests/ci/work_contract` | 5 of 5 | none |
| `tests/ci/workflows` | 5 of 5 | T1.19 |
| `tests/ci/workflows/agent` | 4 of 5 | none |
| `tests/ci/workflows/checks` | 5 of 5 | none |
| `tests/infra/helm` | 4 of 5 | none |
| `tests/infra/helm/runners` | 5 of 5 | none |
| `tests/layout` | 4 of 5 | none |

## 🔌 Interfaces of the prerequisites

What each prerequisite delivered, read on `origin/develop`, or on `feature/tickets` for a prerequisite committed there and not merged yet. Pin the tests and the code of this ticket on these names and signatures, and never redefine them. Validators and private helpers are left out.

### T1.11

Commits on `origin/develop`: `a58ee0de4` T1.11: Triage targets.

- `erp_devops.models.config.devops_config`: class `DevopsConfig(BaseModel)`
  - `intake: IntakeConfig`
  - `github: GithubAppConfig`
  - `triage_targets: TriageTargetsConfig`
- `erp_devops.models.config.exceptions`: re-exports `SEDevopsConfigInvalidTriageTargets`, `SEInvalidDevopsConfigException`
- `erp_devops.models.config.exceptions.se_devops_config_invalid_triage_targets`: class `SEDevopsConfigInvalidTriageTargets(SEInvalidDevopsConfigException)`
- `erp_devops.models.config.exceptions.se_invalid_devops_config_exception`: class `SEInvalidDevopsConfigException(Exception)`
- `erp_devops.models.config.triage_targets.exceptions`: re-exports `SEInvalidTriageTargetException`, `SEInvalidTriageTargetsConfigException`, `SETriageTargetAcknowledgeAfterResolve`, `SETriageTargetAmbiguousResolution`, `SETriageTargetInvalidAcknowledgeWithinH`, `SETriageTargetInvalidResolveAtNextRelease`, `SETriageTargetInvalidResolveWithinH`, `SETriageTargetsConfigInvalidCritical`, `SETriageTargetsConfigInvalidHigh`, `SETriageTargetsConfigInvalidLow`, `SETriageTargetsConfigInvalidNormal`
- `erp_devops.models.config.triage_targets.exceptions.triage_target`: re-exports `SEInvalidTriageTargetException`, `SETriageTargetAcknowledgeAfterResolve`, `SETriageTargetAmbiguousResolution`, `SETriageTargetInvalidAcknowledgeWithinH`, `SETriageTargetInvalidResolveAtNextRelease`, `SETriageTargetInvalidResolveWithinH`
- `erp_devops.models.config.triage_targets.exceptions.triage_target.fields`: re-exports `SETriageTargetInvalidAcknowledgeWithinH`, `SETriageTargetInvalidResolveAtNextRelease`, `SETriageTargetInvalidResolveWithinH`
- `erp_devops.models.config.triage_targets.exceptions.triage_target.fields.se_triage_target_invalid_acknowledge_within_h`: class `SETriageTargetInvalidAcknowledgeWithinH(SEInvalidTriageTargetException)`
- `erp_devops.models.config.triage_targets.exceptions.triage_target.fields.se_triage_target_invalid_resolve_at_next_release`: class `SETriageTargetInvalidResolveAtNextRelease(SEInvalidTriageTargetException)`
- `erp_devops.models.config.triage_targets.exceptions.triage_target.fields.se_triage_target_invalid_resolve_within_h`: class `SETriageTargetInvalidResolveWithinH(SEInvalidTriageTargetException)`
- `erp_devops.models.config.triage_targets.exceptions.triage_target.se_invalid_triage_target_exception`: class `SEInvalidTriageTargetException(Exception)`
- `erp_devops.models.config.triage_targets.exceptions.triage_target.se_triage_target_acknowledge_after_resolve`: class `SETriageTargetAcknowledgeAfterResolve(SEInvalidTriageTargetException)`
- `erp_devops.models.config.triage_targets.exceptions.triage_target.se_triage_target_ambiguous_resolution`: class `SETriageTargetAmbiguousResolution(SEInvalidTriageTargetException)`
- `erp_devops.models.config.triage_targets.exceptions.triage_targets_config`: re-exports `SEInvalidTriageTargetsConfigException`, `SETriageTargetsConfigInvalidCritical`, `SETriageTargetsConfigInvalidHigh`, `SETriageTargetsConfigInvalidLow`, `SETriageTargetsConfigInvalidNormal`
- `erp_devops.models.config.triage_targets.exceptions.triage_targets_config.se_invalid_triage_targets_config_exception`: class `SEInvalidTriageTargetsConfigException(Exception)`
- `erp_devops.models.config.triage_targets.exceptions.triage_targets_config.se_triage_targets_config_invalid_critical`: class `SETriageTargetsConfigInvalidCritical(SEInvalidTriageTargetsConfigException)`
- `erp_devops.models.config.triage_targets.exceptions.triage_targets_config.se_triage_targets_config_invalid_high`: class `SETriageTargetsConfigInvalidHigh(SEInvalidTriageTargetsConfigException)`
- `erp_devops.models.config.triage_targets.exceptions.triage_targets_config.se_triage_targets_config_invalid_low`: class `SETriageTargetsConfigInvalidLow(SEInvalidTriageTargetsConfigException)`
- `erp_devops.models.config.triage_targets.exceptions.triage_targets_config.se_triage_targets_config_invalid_normal`: class `SETriageTargetsConfigInvalidNormal(SEInvalidTriageTargetsConfigException)`
- `erp_devops.models.config.triage_targets.triage_target`: class `TriageTarget(BaseModel)`
  - `ACKNOWLEDGE_WITHIN_H_MIN: ClassVar[int]`
  - `RESOLVE_WITHIN_H_MIN: ClassVar[int]`
  - `acknowledge_within_h: Optional[int]`
  - `resolve_within_h: Optional[int]`
  - `resolve_at_next_release: bool`
- `erp_devops.models.config.triage_targets.triage_targets_config`: class `TriageTargetsConfig(BaseModel)`
  - `critical: TriageTarget`
  - `high: TriageTarget`
  - `normal: TriageTarget`
  - `low: TriageTarget`
- `erp_devops.models.reach.exceptions`: re-exports `SEInvalidReachException`, `SEReachInvalidCompanies`, `SEReachInvalidUsers`, `SEReachInvalidVotes`
- `erp_devops.models.reach.exceptions.se_invalid_reach_exception`: class `SEInvalidReachException(Exception)`
- `erp_devops.models.reach.exceptions.se_reach_invalid_companies`: class `SEReachInvalidCompanies(SEInvalidReachException)`
- `erp_devops.models.reach.exceptions.se_reach_invalid_users`: class `SEReachInvalidUsers(SEInvalidReachException)`
- `erp_devops.models.reach.exceptions.se_reach_invalid_votes`: class `SEReachInvalidVotes(SEInvalidReachException)`
- `erp_devops.models.reach.reach`: class `Reach(BaseModel)`
  - `COMPANIES_MIN: ClassVar[int]`
  - `USERS_MIN: ClassVar[int]`
  - `VOTES_MIN: ClassVar[int]`
  - `companies: int`
  - `users: int`
  - `votes: int`
- `erp_devops.models.triage.enums`: re-exports `Severity`, `TriageStage`, `TriageState`
- `erp_devops.models.triage.enums.severity`: class `Severity(StrEnum)`
- `erp_devops.models.triage.enums.triage_stage`: class `TriageStage(StrEnum)`
- `erp_devops.models.triage.enums.triage_state`: class `TriageState(StrEnum)`
- `erp_devops.models.triage.exceptions`: re-exports `SEInvalidTriageException`, `SEInvalidTriageTimeLeftException`, `SETriageAcknowledgeAfterResolve`, `SETriageAmbiguousResolution`, `SETriageInvalidAcknowledgeBy`, `SETriageInvalidPriority`, `SETriageInvalidResolveAtNextRelease`, `SETriageInvalidResolveBy`, `SETriageInvalidSeverity`, `SETriageInvalidStage`, `SETriageInvalidState`, `SETriageInvalidTicket`, `SETriageTimeLeftInvalidAcknowledgeLeftS`, `SETriageTimeLeftInvalidResolveLeftS`
- `erp_devops.models.triage.exceptions.triage`: re-exports `SEInvalidTriageException`, `SETriageAcknowledgeAfterResolve`, `SETriageAmbiguousResolution`, `SETriageInvalidAcknowledgeBy`, `SETriageInvalidPriority`, `SETriageInvalidResolveAtNextRelease`, `SETriageInvalidResolveBy`, `SETriageInvalidSeverity`, `SETriageInvalidStage`, `SETriageInvalidState`, `SETriageInvalidTicket`
- `erp_devops.models.triage.exceptions.triage.fields`: re-exports `SETriageInvalidPriority`, `SETriageInvalidSeverity`, `SETriageInvalidStage`, `SETriageInvalidState`, `SETriageInvalidTicket`
- `erp_devops.models.triage.exceptions.triage.fields.se_triage_invalid_priority`: class `SETriageInvalidPriority(SEInvalidTriageException)`
- `erp_devops.models.triage.exceptions.triage.fields.se_triage_invalid_severity`: class `SETriageInvalidSeverity(SEInvalidTriageException)`
- `erp_devops.models.triage.exceptions.triage.fields.se_triage_invalid_stage`: class `SETriageInvalidStage(SEInvalidTriageException)`
- `erp_devops.models.triage.exceptions.triage.fields.se_triage_invalid_state`: class `SETriageInvalidState(SEInvalidTriageException)`
- `erp_devops.models.triage.exceptions.triage.fields.se_triage_invalid_ticket`: class `SETriageInvalidTicket(SEInvalidTriageException)`
- `erp_devops.models.triage.exceptions.triage.se_invalid_triage_exception`: class `SEInvalidTriageException(Exception)`
- `erp_devops.models.triage.exceptions.triage.se_triage_acknowledge_after_resolve`: class `SETriageAcknowledgeAfterResolve(SEInvalidTriageException)`
- `erp_devops.models.triage.exceptions.triage.se_triage_ambiguous_resolution`: class `SETriageAmbiguousResolution(SEInvalidTriageException)`
- `erp_devops.models.triage.exceptions.triage.targets`: re-exports `SETriageInvalidAcknowledgeBy`, `SETriageInvalidResolveAtNextRelease`, `SETriageInvalidResolveBy`
- `erp_devops.models.triage.exceptions.triage.targets.se_triage_invalid_acknowledge_by`: class `SETriageInvalidAcknowledgeBy(SEInvalidTriageException)`
- `erp_devops.models.triage.exceptions.triage.targets.se_triage_invalid_resolve_at_next_release`: class `SETriageInvalidResolveAtNextRelease(SEInvalidTriageException)`
- `erp_devops.models.triage.exceptions.triage.targets.se_triage_invalid_resolve_by`: class `SETriageInvalidResolveBy(SEInvalidTriageException)`
- `erp_devops.models.triage.exceptions.triage_time_left`: re-exports `SEInvalidTriageTimeLeftException`, `SETriageTimeLeftInvalidAcknowledgeLeftS`, `SETriageTimeLeftInvalidResolveLeftS`
- `erp_devops.models.triage.exceptions.triage_time_left.se_invalid_triage_time_left_exception`: class `SEInvalidTriageTimeLeftException(Exception)`
- `erp_devops.models.triage.exceptions.triage_time_left.se_triage_time_left_invalid_acknowledge_left_s`: class `SETriageTimeLeftInvalidAcknowledgeLeftS(SEInvalidTriageTimeLeftException)`
- `erp_devops.models.triage.exceptions.triage_time_left.se_triage_time_left_invalid_resolve_left_s`: class `SETriageTimeLeftInvalidResolveLeftS(SEInvalidTriageTimeLeftException)`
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
  - `@classmethod def aware_date(cls, value: JsonValue) -> Optional[datetime]`
- `erp_devops.models.triage.triage_time_left`: class `TriageTimeLeft(BaseModel)`
  - `acknowledge_left_s: Optional[int]`
  - `resolve_left_s: Optional[int]`
- `erp_devops.service.clock.clock`: class `Clock(ABC)`
  - `def now(self) -> datetime`
- `erp_devops.service.clock.system_clock`: class `SystemClock(Clock)`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `def now(self) -> datetime`
- `erp_devops.service.priority.triage_prioritiser`: class `TriagePrioritiser`
  - `def __init__(self, logger: Optional[Logger]=None) -> None`
  - `def rank(self, reaches: Dict[int, Reach]) -> Dict[int, int]`
- `erp_devops.service.triage.exceptions`: re-exports `SETriageError`, `SETriageTransitionError`
- `erp_devops.service.triage.exceptions.se_triage_error`: class `SETriageError(Exception)`
- `erp_devops.service.triage.exceptions.se_triage_transition_error`: class `SETriageTransitionError(SETriageError)`
- `erp_devops.service.triage.triage_service`: class `TriageService`
  - `def __init__(self, targets: TriageTargetsConfig, clock: Clock, logger: Optional[Logger]=None) -> None`
  - `def target_for(self, severity: Severity) -> TriageTarget`
  - `def triage(self, ticket: int, severity: Severity, priority: int) -> Triage`
  - `def time_left(self, triage: Triage) -> TriageTimeLeft`
  - `def check(self, triage: Triage) -> Triage`
  - `def flag_late(self, triages: List[Triage]) -> List[Triage]`
  - `def acknowledge(self, triage: Triage) -> Triage`
  - `def resolve(self, triage: Triage) -> Triage`
