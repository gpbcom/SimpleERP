# Graph Report - devops

## Corpus Check
- 179 files · ~66,148 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2659 nodes · 5262 edges · 205 communities (41 shown, 164 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 215 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ToolRunner
- UserTicketRepository
- VulnerabilityRepository
- DevOpsAgentRepository
- v1/request/status.py
- DevOpsAgentService
- logging
- .read_notice
- service/copy/copy.py
- VulnerabilityCaseRepository
- RequestRepository
- VulnerabilityCaseService
- CopyRepository
- app.py
- spend/cost.py
- VulnerabilityCaseRouter
- typing
- get_logger
- BudgetsRouter
- BudgetService
- devops_agent/devops_agent.py
- github/vulnerability_case.py
- v1/copy/copy.py
- file
- run_problem.py
- storage/copy/exceptions/__init__.py
- CopyMcpServer
- company_votes
- service/request/vote.py
- CostService
- AppFactory
- RequestVoteRepository
- Masker
- RequestStatusRepository
- paged.py
- record_run
- MountedApp
- service/request/exceptions/__init__.py
- codes
- AssistantMcpServer
- operation_problem.py
- VulnerabilityDeadlineAlertJob
- service/spend/budget.py
- ProblemHandler
- factories/runnable.py
- AuditRepository
- KpiCalculator
- service/agent/exceptions/__init__.py
- SEJsonLinesFileError
- storage/request/exceptions/__init__.py
- PagedService
- UserIssueService
- SERequestStatusStorageError
- problem.py
- storage/exceptions/__init__.py
- EvaluationSetBuilder
- triage_targets
- assistant_mcp_server.py
- storage/platform/exceptions/__init__.py
- app.yaml
- request_status
- texts
- RequestService
- UserFeatureService
- AsyncRunnable
- RequestStatusService
- github
- intake
- tools
- CopiesRouter
- copies
- default
- vulnerability_cases
- low
- sanitiser-patterns.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestStatusService` - 61 edges
2. `RequestService` - 52 edges
3. `get_logger()` - 51 edges
4. `VulnerabilityCaseService` - 42 edges
5. `RequestStatusRepository` - 39 edges
6. `UserTicketRepository` - 37 edges
7. `AppFactory` - 35 edges
8. `DevOpsAgentService` - 33 edges
9. `BudgetService` - 31 edges
10. `BaseRepository` - 30 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `A2aAgent`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/a2a_agent/a2a_agent.py
- `AppFactory` --uses--> `AssistantMcpServer`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py
- `AppFactory` --uses--> `CopyMcpServer`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/copy_mcp_server/copy_mcp_server.py
- `AppFactory` --uses--> `RunProblemHandler`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/exception_handlers/run_problem.py
- `AppFactory` --uses--> `AppLifespan`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/lifespan.py

## Import Cycles
- None detected.

## Communities (205 total, 164 thin omitted)

### Community 3 - "DevOpsAgentRepository"
Cohesion: 0.06
Nodes (5): DevOpsAgentRepository, SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 4 - "v1/request/status.py"
Cohesion: 0.12
Nodes (12): get_company(), get_request_status_service(), add_comment(), choose_factory_offer(), factory_offer(), get_status(), list_comments(), notices() (+4 more)

### Community 6 - "logging"
Cohesion: 0.08
Nodes (8): get_health_service(), get_user_ticket_service(), health(), get_draft(), get_user_ticket(), list_user_tickets(), UserTicketService, HealthService

### Community 7 - ".read_notice"
Cohesion: 0.06
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 8 - "service/copy/copy.py"
Cohesion: 0.08
Nodes (6): CopyService, CopyRefreshJobFactory, RunnableFactory, HealthDataGuard, CopyRefreshJob, CompanySourceRepository

### Community 9 - "VulnerabilityCaseRepository"
Cohesion: 0.07
Nodes (4): SEVulnerabilityCaseRecordUnreadableError, SEVulnerabilityCaseStorageError, SEVulnerabilityNoticeRecordUnreadableError, VulnerabilityCaseRepository

### Community 13 - "app.py"
Cohesion: 0.09
Nodes (8): BaseService, ConfigurationService, SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError, LogService, ConfigurationRepository

### Community 14 - "spend/cost.py"
Cohesion: 0.09
Nodes (4): RoleGuard, QualityRouter, ResourceRouter, QualityService

### Community 17 - "typing"
Cohesion: 0.17
Nodes (3): BaseRepository, JsonLinesRepository, EntityOperations

### Community 18 - "get_logger"
Cohesion: 0.08
Nodes (8): get_budget_service(), get_logger(), get_request_service(), get_user_feature_service(), get_request(), list_requests(), submit(), list_user_features()

### Community 21 - "devops_agent/devops_agent.py"
Cohesion: 0.10
Nodes (5): get_audit_service(), list_audit(), AuditingService, AuditService, SEDevOpsAgentRunAlreadyStoredError

### Community 22 - "github/vulnerability_case.py"
Cohesion: 0.12
Nodes (8): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 23 - "v1/copy/copy.py"
Cohesion: 0.10
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 24 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 25 - "run_problem.py"
Cohesion: 0.09
Nodes (7): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusNotShippedError, SERequestStatusOfferChoiceMadeError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError

### Community 26 - "storage/copy/exceptions/__init__.py"
Cohesion: 0.10
Nodes (7): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError, SECopyStorageError, SECopyStorageUnreadableError

### Community 28 - "company_votes"
Cohesion: 0.11
Nodes (4): cast(), company_votes(), public(), withdraw()

### Community 29 - "service/request/vote.py"
Cohesion: 0.11
Nodes (3): get_request_vote_service(), RequestVoteService, Clock

### Community 35 - "paged.py"
Cohesion: 0.17
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 36 - "record_run"
Cohesion: 0.17
Nodes (7): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 38 - "service/request/exceptions/__init__.py"
Cohesion: 0.14
Nodes (8): SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestTriageError, SERequestTriageTransitionError, SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 39 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 42 - "operation_problem.py"
Cohesion: 0.16
Nodes (7): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 54 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 57 - "SEJsonLinesFileError"
Cohesion: 0.16
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 58 - "storage/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestVoteRecordUnreadableError, SERequestVoteStorageError

### Community 65 - "SERequestStatusStorageError"
Cohesion: 0.17
Nodes (7): SERequestCommentRecordUnreadableError, SERequestNoticeRecordUnreadableError, SERequestOfferChoiceRecordUnreadableError, SERequestRatingRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError

### Community 67 - "problem.py"
Cohesion: 0.16
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 71 - "storage/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 74 - "triage_targets"
Cohesion: 0.15
Nodes (13): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release (+5 more)

### Community 79 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 82 - "app.yaml"
Cohesion: 0.18
Nodes (10): budgets, default_turn_limit, turn_limits, warning_thresholds_pct, quality, min_runs, store, audit_path (+2 more)

### Community 83 - "request_status"
Cohesion: 0.18
Nodes (11): request_status, comments_path, notice_catalog_path, notices_path, offer_choices_path, ratings_path, statuses_path, studied_label (+3 more)

### Community 84 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 105 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 106 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 107 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 111 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 112 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 116 - "vulnerability_cases"
Cohesion: 0.33
Nodes (6): vulnerability_cases, alert_before_h, alert_interval_s, cases_path, disclosure_delay_days, notices_path

### Community 131 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **164 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestStatusService` connect `RequestStatusService` to `v1/request/status.py`, `logging`, `RequestRepository`, `app.py`, `._unsupported`, `service/request/vote.py`, `AppFactory`, `RequestVoteRepository`, `RequestStatusRepository`, `service/request/status.py`, `RequestStatus`, `PagedService`, `.offer_factory`, `._owned`, `._offset_of`, `.choose_factory_offer`, `.__init__`, `.add_comment`, `._row`?**
  _High betweenness centrality (0.093) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `get_request_status_service()`) actually correct?**
  _`RequestStatusService` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `ToolRunner` be split into smaller, more focused modules?**
  _Cohesion score 0.06775956284153005 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `._call`, `UserTicketRepository`, `VulnerabilityRepository`, `logging`, `RequestRepository`, `app.py`, `._unsupported`, `get_logger`, `service/request/vote.py`, `AppFactory`, `._file_issues`, `service/request/request.py`, `IntakeSubmission`, `PagedService`, `._updated`, `._view_of`, `.__init__`, `.create_triage`, `.update`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.06954887218045112 - nodes in this community are weakly interconnected._
- **Why does `AppFactory` connect `AppFactory` to `ToolRunner`, `DevOpsAgentService`, `logging`, `service/copy/copy.py`, `VulnerabilityCaseService`, `app.py`, `spend/cost.py`, `VulnerabilityCaseRouter`, `BudgetsRouter`, `BudgetService`, `devops_agent/devops_agent.py`, `v1/copy/copy.py`, `CopyMcpServer`, `service/request/vote.py`, `CostService`, `MountedApp`, `AssistantMcpServer`, `VulnerabilityDeadlineAlertJob`, `RequestService`, `UserFeatureService`, `AsyncRunnable`, `RequestStatusService`, `CopiesRouter`?**
  _High betweenness centrality (0.079) - this node is a cross-community bridge._