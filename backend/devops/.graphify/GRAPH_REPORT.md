# Graph Report - devops

## Corpus Check
- 179 files · ~62,698 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2553 nodes · 4984 edges · 212 communities (42 shown, 170 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 209 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ToolRunner
- UserTicketRepository
- typing
- DevOpsAgentRepository
- BudgetRepository
- VulnerabilityRepository
- RequestStatusRepository
- CopyMcpServer
- app.py
- DevOpsAgentService
- dependencies.py
- BaseService
- service/copy/copy.py
- VulnerabilityCaseRouter
- SEVulnerabilityCaseStorageError
- CopyRepository
- RoleGuard
- PagedService
- file
- run_problem.py
- storage/github/user/ticket/ticket.py
- RequestStatusService
- devops_agent/devops_agent.py
- UserIssueService
- storage/copy/copy.py
- v1/copy/copy.py
- Masker
- VulnerabilityCaseService
- paged.py
- CopyService
- RequestVoteRepository
- service/spend/budget.py
- get_company
- A2aAgent
- codes
- ProblemHandler
- user_ticket.py
- AuditRepository
- KpiCalculator
- AuditService
- ConfigurationService
- JsonLinesRepository
- problem.py
- list_requests
- QualityRouter
- service/request/exceptions/__init__.py
- AsyncRunnable
- RequestRepository
- .offer_factory
- UserTicketService
- jobs/vulnerability_deadline_alert_job.py
- service/agent/devops_agent.py
- .now
- EvaluationSetBuilder
- service/agent/exceptions/__init__.py
- SEConfigurationInvalidError
- storage/platform/exceptions/__init__.py
- MountedApp
- assistant_mcp_server.py
- texts
- RequestService
- CostService
- Runnable
- storage/request/exceptions/__init__.py
- RunnableFactory
- RequestVoteService
- SERequestStatusError
- SERequestStatusStorageError
- triage_targets
- github
- intake
- request_status
- tools
- BudgetService
- app.yaml
- copies
- default
- vulnerability_cases
- list_audit
- SEQualityInvalidPeriodError
- SERequestScreenshotUnreadableError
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
4. `AppFactory` - 37 edges
5. `UserTicketRepository` - 37 edges
6. `get_logger()` - 33 edges
7. `DevOpsAgentService` - 33 edges
8. `BudgetService` - 31 edges
9. `BaseRepository` - 30 edges
10. `VulnerabilityRepository` - 29 edges

## Surprising Connections (you probably didn't know these)
- `A2aAgent` --uses--> `ToolRunner`  [INFERRED]
  src/erp_devops/api/a2a_agent/a2a_agent.py → src/erp_devops/api/tool_runner/tool_runner.py
- `AppFactory` --uses--> `A2aAgent`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/a2a_agent/a2a_agent.py
- `AppFactory` --uses--> `CopyMcpServer`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/copy_mcp_server/copy_mcp_server.py
- `AppFactory` --uses--> `RunProblemHandler`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/exception_handlers/run_problem.py
- `AppFactory` --uses--> `ToolRunner`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/tool_runner/tool_runner.py

## Import Cycles
- None detected.

## Communities (212 total, 170 thin omitted)

### Community 2 - "typing"
Cohesion: 0.11
Nodes (3): BaseRepository, VulnerabilityCaseRepository, ConfigurationRepository

### Community 3 - "DevOpsAgentRepository"
Cohesion: 0.06
Nodes (6): DevOpsAgentRepository, SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 4 - "BudgetRepository"
Cohesion: 0.06
Nodes (5): BudgetRepository, SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 9 - "app.py"
Cohesion: 0.08
Nodes (7): AppFactory, AssistantMcpServer, AppLifespan, CopiesRouter, QualityService, UserFeatureService, LogService

### Community 11 - "dependencies.py"
Cohesion: 0.09
Nodes (8): get_audit_service(), get_budget_service(), get_health_service(), get_logger(), get_user_feature_service(), health(), list_user_features(), HealthService

### Community 13 - "service/copy/copy.py"
Cohesion: 0.11
Nodes (4): CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, CompanySourceRepository

### Community 15 - "SEVulnerabilityCaseStorageError"
Cohesion: 0.08
Nodes (3): SEVulnerabilityCaseRecordUnreadableError, SEVulnerabilityCaseStorageError, SEVulnerabilityNoticeRecordUnreadableError

### Community 17 - "RoleGuard"
Cohesion: 0.12
Nodes (5): RoleGuard, BudgetsRouter, CostsRouter, RequestStatusRouter, ResourceRouter

### Community 19 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 20 - "run_problem.py"
Cohesion: 0.12
Nodes (8): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 21 - "storage/github/user/ticket/ticket.py"
Cohesion: 0.11
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 23 - "devops_agent/devops_agent.py"
Cohesion: 0.15
Nodes (7): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 25 - "storage/copy/copy.py"
Cohesion: 0.11
Nodes (7): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError, SECopyStorageError, SECopyStorageUnreadableError

### Community 26 - "v1/copy/copy.py"
Cohesion: 0.13
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 29 - "paged.py"
Cohesion: 0.17
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 32 - "service/spend/budget.py"
Cohesion: 0.13
Nodes (4): SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError

### Community 36 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 37 - "ProblemHandler"
Cohesion: 0.14
Nodes (3): OperationProblemHandler, ProblemHandler, ReadProblemHandler

### Community 41 - "user_ticket.py"
Cohesion: 0.15
Nodes (4): get_user_ticket_service(), get_draft(), get_user_ticket(), list_user_tickets()

### Community 47 - "JsonLinesRepository"
Cohesion: 0.16
Nodes (4): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError, JsonLinesRepository

### Community 48 - "problem.py"
Cohesion: 0.13
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 49 - "list_requests"
Cohesion: 0.14
Nodes (4): get_request_service(), get_request(), list_requests(), submit()

### Community 53 - "service/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SERequestTriageError, SERequestTriageTransitionError, SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 68 - "service/agent/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError

### Community 69 - "SEConfigurationInvalidError"
Cohesion: 0.23
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 72 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 77 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 89 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError

### Community 97 - "SERequestStatusError"
Cohesion: 0.27
Nodes (4): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError

### Community 100 - "SERequestStatusStorageError"
Cohesion: 0.27
Nodes (4): SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError

### Community 101 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, high (+1 more)

### Community 103 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 104 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 105 - "request_status"
Cohesion: 0.25
Nodes (8): request_status, notice_catalog_path, notices_path, statuses_path, studied_label, vote_threshold, votes_path, webhooks_path

### Community 106 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 110 - "app.yaml"
Cohesion: 0.29
Nodes (6): budgets, default_turn_limit, turn_limits, warning_thresholds_pct, quality, min_runs

### Community 111 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 112 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 115 - "vulnerability_cases"
Cohesion: 0.33
Nodes (6): vulnerability_cases, alert_before_h, alert_interval_s, cases_path, disclosure_delay_days, notices_path

### Community 134 - "critical"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, critical

### Community 135 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

### Community 136 - "store"
Cohesion: 0.50
Nodes (4): store, audit_path, rights_path, runs_path

## Knowledge Gaps
- **170 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestService` connect `RequestService` to `UserTicketRepository`, `._call`, `VulnerabilityRepository`, `._file_issues`, `service/request/request.py`, `._unsupported`, `app.py`, `.__init__`, `dependencies.py`, `list_requests`, `PagedService`, `.create_triage`, `RequestRepository`, `IntakeSubmission`, `.update`, `._updated`, `.now`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `ToolRunner` be split into smaller, more focused modules?**
  _Cohesion score 0.06533575317604355 - nodes in this community are weakly interconnected._
- **Why does `AppFactory` connect `app.py` to `ToolRunner`, `CopyMcpServer`, `DevOpsAgentService`, `dependencies.py`, `VulnerabilityCaseRouter`, `RoleGuard`, `RequestStatusService`, `v1/copy/copy.py`, `VulnerabilityCaseService`, `CopyService`, `A2aAgent`, `AuditService`, `ConfigurationService`, `QualityRouter`, `AsyncRunnable`, `UserTicketService`, `jobs/vulnerability_deadline_alert_job.py`, `RequestService`, `CostService`, `RequestVoteService`, `BudgetService`, `._load`?**
  _High betweenness centrality (0.082) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `VulnerabilityCaseService` (e.g. with `AppFactory` and `VulnerabilityCaseRouter`) actually correct?**
  _`VulnerabilityCaseService` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.06954887218045112 - nodes in this community are weakly interconnected._
- **Why does `RequestStatusService` connect `RequestStatusService` to `typing`, `.list`, `RequestStatusRepository`, `._unsupported`, `app.py`, `RoleGuard`, `PagedService`, `.__init__`, `.__init__`, `RequestVoteService`, `RequestRepository`, `.offer_factory`, `.__init__`, `.update`, `.now`, `RequestVoteRepository`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._