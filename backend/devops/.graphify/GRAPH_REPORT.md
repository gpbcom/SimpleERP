# Graph Report - devops

## Corpus Check
- 175 files · ~73,407 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2857 nodes · 5862 edges · 201 communities (44 shown, 157 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 246 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- VulnerabilityRepository
- get_logger
- UserTicketRepository
- service/copy/copy.py
- service/request/request.py
- RequestVoteService
- get_company
- RequestVoteRepository
- v1/github/vulnerability_case.py
- VulnerabilityCaseService
- file
- RequestStatusRepository
- storage/request/request.py
- ToolRunner
- ._records
- logging
- BudgetService
- CopyRepository
- v1/spend/budget.py
- CopyMcpServer
- copy_mcp_server.py
- app.py
- AppFactory
- KpiCalculator
- BudgetRepository
- RunProblemHandler
- CopyService
- typing
- user_issue.py
- Database
- service/request/exceptions/__init__.py
- PagedService
- record_run
- AsyncRunnable
- service/github/vulnerability_case.py
- Masker
- RequestStatusService
- A2aAgent
- v1/copy/copy.py
- AppLifespan
- codes
- operation_problem.py
- RunnableFactory
- AssistantMcpServer
- RequestContextMiddleware
- UserIssueService
- get_request
- service/agent/exceptions/__init__.py
- storage/request/exceptions/__init__.py
- page
- SECompanySourceUnreadableError
- QualityService
- ProblemHandler
- get_user_ticket
- DevOpsAgentService
- CostService
- RequestRepository
- SEConfigurationFileUnreadableError
- Clock
- SEConfigurationInvalidError
- LogContext
- texts
- RequestService
- SERequestVoteDuplicateError
- triage_targets
- DevOpsAgentRepository
- SEVulnerabilityCaseStorageError
- github
- tools
- list_user_features
- SERequestIntakeRefusedError
- SERequestVoteAlreadyStoredError
- intake
- default
- SEDevOpsAgentRunAlreadyStoredError
- app.yaml
- JsonLinesFormatter
- RequestContextErrorHandler
- budgets
- copies
- low
- normal
- request_status
- vulnerability_cases
- sanitiser-patterns.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `get_logger()` - 85 edges
2. `Database` - 73 edges
3. `RequestStatusService` - 62 edges
4. `VulnerabilityCaseService` - 54 edges
5. `RequestService` - 53 edges
6. `RequestRepository` - 40 edges
7. `RequestStatusRepository` - 39 edges
8. `UserTicketRepository` - 37 edges
9. `DevOpsAgentService` - 36 edges
10. `BudgetService` - 35 edges

## Surprising Connections (you probably didn't know these)
- `A2aAgent` --uses--> `ToolRunner`  [INFERRED]
  src/erp_devops/api/a2a_agent/a2a_agent.py → src/erp_devops/api/tool_runner/tool_runner.py
- `AppFactory` --uses--> `A2aAgent`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/a2a_agent/a2a_agent.py
- `AppFactory` --uses--> `AssistantMcpServer`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py
- `AppFactory` --uses--> `CopyMcpServer`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/copy_mcp_server/copy_mcp_server.py
- `AppFactory` --uses--> `RunProblemHandler`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/exception_handlers/run_problem.py

## Import Cycles
- None detected.

## Communities (201 total, 157 thin omitted)

### Community 0 - "VulnerabilityRepository"
Cohesion: 0.05
Nodes (6): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError, VulnerabilityRepository

### Community 1 - "get_logger"
Cohesion: 0.05
Nodes (15): get_audit_query(), get_audit_service(), get_cost_service(), get_health_service(), get_logger(), get_reference(), get_request_vote_service(), get_run_id() (+7 more)

### Community 3 - "service/copy/copy.py"
Cohesion: 0.07
Nodes (4): CopyRefreshJobFactory, CopyRefreshJob, HealthDataGuard, CompanySourceRepository

### Community 5 - "RequestVoteService"
Cohesion: 0.06
Nodes (5): cast(), company_votes(), public(), withdraw(), RequestVoteService

### Community 6 - "get_company"
Cohesion: 0.10
Nodes (12): get_company(), get_request_status_service(), add_comment(), choose_factory_offer(), factory_offer(), get_status(), list_comments(), notices() (+4 more)

### Community 8 - "v1/github/vulnerability_case.py"
Cohesion: 0.10
Nodes (12): get_vulnerability_case_service(), RoleGuard, case(), change(), close(), confirm(), create_case(), disclose() (+4 more)

### Community 10 - "file"
Cohesion: 0.05
Nodes (43): level, class, class, datefmt, format, filters, formatter, stream (+35 more)

### Community 17 - "logging"
Cohesion: 0.12
Nodes (3): AuditingService, AuditService, AuditRepository

### Community 20 - "v1/spend/budget.py"
Cohesion: 0.10
Nodes (5): get_budget_service(), budget(), notices(), run_admission(), set_budget()

### Community 23 - "app.py"
Cohesion: 0.09
Nodes (3): DatabaseJobFactory, DatabaseJob, ConfigurationRepository

### Community 27 - "RunProblemHandler"
Cohesion: 0.10
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 29 - "typing"
Cohesion: 0.11
Nodes (4): BaseService, LogService, BaseRepository, EntityOperations

### Community 30 - "user_issue.py"
Cohesion: 0.14
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 32 - "service/request/exceptions/__init__.py"
Cohesion: 0.12
Nodes (11): SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusNotShippedError, SERequestStatusOfferChoiceMadeError, SERequestStatusReasonMissingError, SERequestStatusTransitionError (+3 more)

### Community 35 - "record_run"
Cohesion: 0.13
Nodes (7): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 36 - "AsyncRunnable"
Cohesion: 0.10
Nodes (3): AsyncRunnable, BaseRunnable, Runnable

### Community 37 - "service/github/vulnerability_case.py"
Cohesion: 0.14
Nodes (8): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 42 - "v1/copy/copy.py"
Cohesion: 0.12
Nodes (4): get_copy_service(), mcp_config(), refresh(), status()

### Community 46 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 47 - "operation_problem.py"
Cohesion: 0.15
Nodes (7): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 49 - "RunnableFactory"
Cohesion: 0.12
Nodes (3): RunnableFactory, VulnerabilityDeadlineAlertJobFactory, VulnerabilityDeadlineAlertJob

### Community 56 - "get_request"
Cohesion: 0.13
Nodes (4): get_request_service(), get_request(), list_requests(), submit()

### Community 58 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 60 - "storage/request/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestOfferChoiceAlreadyStoredError, SERequestStatusStorageError, SERequestStatusTicketMissingError

### Community 62 - "SECompanySourceUnreadableError"
Cohesion: 0.16
Nodes (3): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError

### Community 63 - "QualityService"
Cohesion: 0.16
Nodes (3): get_quality_service(), report(), QualityService

### Community 66 - "get_user_ticket"
Cohesion: 0.16
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 77 - "SEConfigurationInvalidError"
Cohesion: 0.23
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 81 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 97 - "SERequestVoteDuplicateError"
Cohesion: 0.27
Nodes (4): SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 99 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 105 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 106 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 110 - "SERequestIntakeRefusedError"
Cohesion: 0.32
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 112 - "SERequestVoteAlreadyStoredError"
Cohesion: 0.32
Nodes (3): SERequestVoteAlreadyStoredError, SERequestVoteStorageError, SERequestVoteTicketMissingError

### Community 113 - "intake"
Cohesion: 0.29
Nodes (7): intake, hds_certified_model_path, health_sectors, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 114 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 119 - "app.yaml"
Cohesion: 0.33
Nodes (5): database, host, name, quality, min_runs

### Community 133 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 134 - "copies"
Cohesion: 0.50
Nodes (4): copies, hds_certified_path, health_data_sectors, masking_catalog_path

### Community 135 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

### Community 136 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

### Community 137 - "request_status"
Cohesion: 0.50
Nodes (4): request_status, notice_catalog_path, studied_label, vote_threshold

### Community 138 - "vulnerability_cases"
Cohesion: 0.50
Nodes (4): vulnerability_cases, alert_before_h, alert_interval_s, disclosure_delay_days

## Knowledge Gaps
- **157 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Database` connect `Database` to `service/copy/copy.py`, `service/request/request.py`, `RequestVoteService`, `.__init__`, `RequestVoteRepository`, `VulnerabilityCaseService`, `.__init__`, `service/request/status.py`, `storage/request/request.py`, `RequestStatusRepository`, `storage/agent/devops_agent.py`, `._records`, `logging`, `BudgetService`, `CopyRepository`, `app.py`, `KpiCalculator`, `BudgetRepository`, `CopyService`, `typing`, `service/github/vulnerability_case.py`, `RequestStatusService`, `QualityService`, `DevOpsAgentService`, `CostService`, `RequestRepository`, `Clock`, `RequestService`, `.__init__`, `.__init__`, `DevOpsAgentRepository`, `.__init__`?**
  _High betweenness centrality (0.163) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `Database` (e.g. with `DevOpsAgentService` and `QualityService`) actually correct?**
  _`Database` has 23 INFERRED edges - model-reasoned connections that need verification._
- **Should `VulnerabilityRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.052214452214452214 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `VulnerabilityRepository`, `get_logger`, `UserTicketRepository`, `service/request/request.py`, `app.py`, `AppFactory`, `Database`, `PagedService`, `._file_issues`, `get_request`, `IntakeSubmission`, `._updated`, `RequestRepository`, `._view_of`, `Clock`, `.create`, `.build`, `.__init__`, `.create_triage`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Are the 18 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `get_request_status_service()`) actually correct?**
  _`RequestStatusService` has 18 INFERRED edges - model-reasoned connections that need verification._
- **Should `get_logger` be split into smaller, more focused modules?**
  _Cohesion score 0.053939714436805924 - nodes in this community are weakly interconnected._
- **Why does `RequestStatusService` connect `RequestStatusService` to `get_logger`, `RequestVoteService`, `get_company`, `RequestVoteRepository`, `RequestStatusRepository`, `service/request/status.py`, `.update`, `app.py`, `AppFactory`, `Database`, `PagedService`, `._unsupported`, `RequestStatus`, `CompanyId`, `RequestRepository`, `Clock`, `.build`, `.choose_factory_offer`, `.__init__`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._