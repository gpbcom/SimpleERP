# Graph Report - devops

## Corpus Check
- 168 files · ~58,198 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2413 nodes · 4714 edges · 183 communities (41 shown, 142 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 196 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UserTicketRepository
- DevOpsAgentRepository
- VulnerabilityRepository
- AsyncRunnable
- service/request/request.py
- RequestStatusRepository
- service/copy/copy.py
- app.py
- .read_notice
- VulnerabilityCaseRepository
- dependencies.py
- UserTicketService
- typing
- service/spend/budget.py
- service/request/status.py
- VulnerabilityCaseRouter
- CopyMcpServer
- PagedService
- VulnerabilityCaseService
- AuditEntry
- RunProblemHandler
- github/vulnerability_case.py
- file
- DevOpsAgentService
- devops_agent/devops_agent.py
- Masker
- paged.py
- CostService
- ConfigurationService
- CostsRouter
- company_source.py
- RequestVoteRepository
- SECopyStorageUnreadableError
- AppFactory
- service/request/exceptions/__init__.py
- ConfigurationRepository
- codes
- service/agent/exceptions/__init__.py
- RequestRepository
- KpiCalculator
- problem.py
- ProblemHandler
- SEJsonLinesFileError
- list_requests
- get_user_ticket
- RequestService
- EvaluationSetBuilder
- BaseService
- BudgetService
- SEConfigurationInvalidError
- lifespan.py
- RequestStatusService
- texts
- v1/copy/copy.py
- storage/request/exceptions/__init__.py
- SERequestVoteDuplicateError
- SERequestIntakeRecordStorageError
- triage_targets
- github
- intake
- request_status
- list_user_features
- .create
- app.yaml
- copies
- default
- vulnerability_cases
- SERequestVoteRecordUnreadableError
- critical
- normal
- store
- sanitiser-patterns.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestService` - 52 edges
2. `VulnerabilityCaseService` - 42 edges
3. `RequestStatusService` - 41 edges
4. `UserTicketRepository` - 37 edges
5. `AppFactory` - 34 edges
6. `get_logger()` - 33 edges
7. `DevOpsAgentService` - 33 edges
8. `BudgetService` - 31 edges
9. `BaseRepository` - 30 edges
10. `VulnerabilityRepository` - 29 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `CopyMcpServer`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/copy_mcp_server/copy_mcp_server.py
- `AppFactory` --uses--> `RunProblemHandler`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/exception_handlers/run_problem.py
- `AppFactory` --uses--> `AppLifespan`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/lifespan.py
- `AppFactory` --uses--> `BudgetsRouter`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/v1/budget/budget.py
- `AppFactory` --uses--> `CopiesRouter`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/v1/copy/copy.py

## Import Cycles
- None detected.

## Communities (183 total, 142 thin omitted)

### Community 1 - "DevOpsAgentRepository"
Cohesion: 0.05
Nodes (6): DevOpsAgentRepository, SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 3 - "AsyncRunnable"
Cohesion: 0.06
Nodes (6): RunnableFactory, VulnerabilityDeadlineAlertJobFactory, VulnerabilityDeadlineAlertJob, AsyncRunnable, BaseRunnable, Runnable

### Community 4 - "service/request/request.py"
Cohesion: 0.07
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 6 - "service/copy/copy.py"
Cohesion: 0.08
Nodes (6): CopyService, CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, CompanySourceRepository, CopyRepository

### Community 7 - "app.py"
Cohesion: 0.09
Nodes (7): RoleGuard, BudgetsRouter, QualityRouter, RequestStatusRouter, RequestVoteRouter, ResourceRouter, QualityService

### Community 9 - ".read_notice"
Cohesion: 0.06
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 10 - "VulnerabilityCaseRepository"
Cohesion: 0.07
Nodes (4): SEVulnerabilityCaseRecordUnreadableError, SEVulnerabilityCaseStorageError, SEVulnerabilityNoticeRecordUnreadableError, VulnerabilityCaseRepository

### Community 11 - "dependencies.py"
Cohesion: 0.08
Nodes (11): get_audit_service(), get_budget_service(), get_company(), get_health_service(), get_logger(), get_request_service(), get_user_feature_service(), get_user_ticket_service() (+3 more)

### Community 14 - "service/spend/budget.py"
Cohesion: 0.09
Nodes (8): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError, BudgetRepository

### Community 22 - "AuditEntry"
Cohesion: 0.09
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 23 - "RunProblemHandler"
Cohesion: 0.10
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 24 - "github/vulnerability_case.py"
Cohesion: 0.13
Nodes (8): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 25 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 26 - "DevOpsAgentService"
Cohesion: 0.11
Nodes (3): DevOpsAgentService, AuditingService, AuditRepository

### Community 27 - "devops_agent/devops_agent.py"
Cohesion: 0.15
Nodes (7): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 29 - "paged.py"
Cohesion: 0.17
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 33 - "company_source.py"
Cohesion: 0.12
Nodes (5): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError

### Community 36 - "AppFactory"
Cohesion: 0.11
Nodes (4): AppFactory, UserFeatureService, HealthService, LogService

### Community 38 - "service/request/exceptions/__init__.py"
Cohesion: 0.14
Nodes (8): SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestTriageError, SERequestTriageTransitionError

### Community 40 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 41 - "service/agent/exceptions/__init__.py"
Cohesion: 0.14
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 47 - "problem.py"
Cohesion: 0.13
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 52 - "SEJsonLinesFileError"
Cohesion: 0.16
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 53 - "list_requests"
Cohesion: 0.15
Nodes (3): get_request(), list_requests(), submit()

### Community 55 - "get_user_ticket"
Cohesion: 0.16
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 65 - "SEConfigurationInvalidError"
Cohesion: 0.23
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 69 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 76 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError

### Community 82 - "SERequestVoteDuplicateError"
Cohesion: 0.27
Nodes (4): SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 85 - "SERequestIntakeRecordStorageError"
Cohesion: 0.27
Nodes (4): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError

### Community 87 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, high (+1 more)

### Community 89 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 90 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 91 - "request_status"
Cohesion: 0.25
Nodes (8): request_status, notice_catalog_path, notices_path, statuses_path, studied_label, vote_threshold, votes_path, webhooks_path

### Community 97 - "app.yaml"
Cohesion: 0.29
Nodes (6): budgets, default_turn_limit, turn_limits, warning_thresholds_pct, quality, min_runs

### Community 98 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 99 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 101 - "vulnerability_cases"
Cohesion: 0.33
Nodes (6): vulnerability_cases, alert_before_h, alert_interval_s, cases_path, disclosure_delay_days, notices_path

### Community 114 - "critical"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, critical

### Community 115 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

### Community 116 - "store"
Cohesion: 0.50
Nodes (4): store, audit_path, rights_path, runs_path

## Knowledge Gaps
- **142 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BaseRepository` connect `typing` to `UserTicketRepository`, `DevOpsAgentRepository`, `company_source.py`, `VulnerabilityRepository`, `service/request/request.py`, `RequestStatusRepository`, `service/copy/copy.py`, `ConfigurationRepository`, `RequestVoteRepository`, `VulnerabilityCaseRepository`, `RequestRepository`, `service/spend/budget.py`, `.read`, `DevOpsAgentService`, `BaseService`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.06954887218045112 - nodes in this community are weakly interconnected._
- **Why does `AppFactory` connect `AppFactory` to `AsyncRunnable`, `service/copy/copy.py`, `app.py`, `dependencies.py`, `UserTicketService`, `service/request/status.py`, `VulnerabilityCaseRouter`, `CopyMcpServer`, `VulnerabilityCaseService`, `RunProblemHandler`, `DevOpsAgentService`, `CostService`, `ConfigurationService`, `CostsRouter`, `RequestService`, `BudgetService`, `lifespan.py`, `RequestStatusService`, `v1/copy/copy.py`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `VulnerabilityCaseService` (e.g. with `AppFactory` and `VulnerabilityCaseRouter`) actually correct?**
  _`VulnerabilityCaseService` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `DevOpsAgentRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.05451127819548872 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `._item`, `UserTicketRepository`, `VulnerabilityRepository`, `AppFactory`, `service/request/request.py`, `.create_triage`, `app.py`, `dependencies.py`, `._file_issues`, `RequestRepository`, `service/request/status.py`, `._unsupported`, `PagedService`, `list_requests`, `IntakeSubmission`, `._updated`, `.__init__`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._