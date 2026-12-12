# Graph Report - devops

## Corpus Check
- 212 files · ~82,808 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3133 nodes · 6532 edges · 236 communities (51 shown, 185 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 299 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- get_logger
- UserTicketRepository
- ._records
- AsyncRunnable
- VulnerabilityCaseRepository
- typing
- VulnerabilityRepository
- VulnerabilityCaseService
- PagedService
- file
- CostService
- RequestStatusService
- BaseRepository
- get_request_status_service
- CopyMcpServer
- get_vulnerability_case_service
- RepositoryOptions
- v1/agent/devops_agent.py
- AppFactory
- service/github/vulnerability_case.py
- storage/github/user/ticket/ticket.py
- KpiCalculator
- BudgetService
- ConfigurationRepository
- RequestStatusRepository
- set_budget
- storage/agent/devops_agent.py
- company_votes
- record_run
- paged.py
- request_context.py
- RequestContextMiddleware
- storage/request/request.py
- storage/spend/budget.py
- ToolRunner
- storage/copy/copy.py
- get_run_id
- codes
- copy_mcp_server.py
- AssistantMcpServer
- A2aAgent
- RequestContextErrorHandler
- service/request/exceptions/__init__.py
- RequestRepository
- case.py
- ProblemHandler
- RunProblemHandler
- SEConfigurationInvalidError
- UserIssueService
- page
- refresh
- HealthService
- get_request
- Masker
- service/agent/exceptions/__init__.py
- storage/request/exceptions/__init__.py
- get_user_ticket
- DevOpsAgentService
- Runnable
- operation_problem.py
- DevOpsAgentRepository
- CopyRefreshJob
- Clock
- SERequestVoteDuplicateError
- AuditRepository
- texts
- SECompanySourceUnreadableError
- statuses
- ._write
- RequestVoteRepository
- triage_targets
- RequestService
- github
- tools
- list_user_features
- SERequestIntakeRefusedError
- intake
- default
- SEDevOpsAgentRunAlreadyStoredError
- SEVulnerabilityCaseStorageError
- SEConfigurationFileUnreadableError
- app.yaml
- SERequestTriageTransitionError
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
3. `RequestStatusService` - 64 edges
4. `VulnerabilityCaseService` - 55 edges
5. `RequestService` - 54 edges
6. `RequestStatusRepository` - 45 edges
7. `RequestRepository` - 44 edges
8. `DevOpsAgentRepository` - 41 edges
9. `RepositoryOptions` - 40 edges
10. `DevOpsAgentService` - 37 edges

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

## Communities (236 total, 185 thin omitted)

### Community 0 - "get_logger"
Cohesion: 0.06
Nodes (18): get_audit_service(), get_company(), get_copy_service(), get_devops_agent_service(), get_logger(), get_quality_service(), get_request_service(), get_request_vote_service() (+10 more)

### Community 4 - "AsyncRunnable"
Cohesion: 0.05
Nodes (7): AppLifespan, DatabaseJobFactory, RunnableFactory, VulnerabilityDeadlineAlertJobFactory, DatabaseJob, VulnerabilityDeadlineAlertJob, AsyncRunnable

### Community 6 - "typing"
Cohesion: 0.08
Nodes (4): CopyService, CopyRefreshJobFactory, HealthDataGuard, CompanySourceRepository

### Community 10 - "file"
Cohesion: 0.05
Nodes (43): level, class, class, datefmt, format, filters, formatter, stream (+35 more)

### Community 11 - "CostService"
Cohesion: 0.08
Nodes (5): get_cost_service(), CostService, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 14 - "get_request_status_service"
Cohesion: 0.12
Nodes (9): get_request_status_service(), add_comment(), choose_factory_offer(), factory_offer(), get_status(), list_comments(), offer_factory(), rate() (+1 more)

### Community 16 - "get_vulnerability_case_service"
Cohesion: 0.13
Nodes (11): get_vulnerability_case_service(), case(), change(), close(), confirm(), create_case(), disclose(), history() (+3 more)

### Community 18 - "RepositoryOptions"
Cohesion: 0.13
Nodes (10): RepositoryOptions, RequestRecord, RequestStatusRecord, RequestVoteRecord, RequestListOptions, RequestReadOptions, RequestStatusListOptions, RequestStatusReadOptions (+2 more)

### Community 21 - "v1/agent/devops_agent.py"
Cohesion: 0.12
Nodes (4): SEDevOpsAgentRightForbiddenError, AuditingService, AuditReadOptions, AuditRecord

### Community 22 - "AppFactory"
Cohesion: 0.09
Nodes (4): AppFactory, BaseService, ConfigurationService, LogService

### Community 23 - "service/github/vulnerability_case.py"
Cohesion: 0.12
Nodes (8): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 24 - "storage/github/user/ticket/ticket.py"
Cohesion: 0.10
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 28 - "BudgetService"
Cohesion: 0.08
Nodes (3): get_budget_service(), RoleGuard, BudgetService

### Community 32 - "set_budget"
Cohesion: 0.13
Nodes (4): budget(), notices(), run_admission(), set_budget()

### Community 33 - "storage/agent/devops_agent.py"
Cohesion: 0.11
Nodes (3): AgentListOptions, AgentReadOptions, AgentRecord

### Community 34 - "company_votes"
Cohesion: 0.13
Nodes (4): cast(), company_votes(), public(), withdraw()

### Community 35 - "record_run"
Cohesion: 0.13
Nodes (6): authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 36 - "paged.py"
Cohesion: 0.17
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 37 - "request_context.py"
Cohesion: 0.11
Nodes (3): JsonLinesFormatter, LogContext, LogContextFilter

### Community 41 - "storage/spend/budget.py"
Cohesion: 0.12
Nodes (4): BudgetRepository, BudgetListOptions, BudgetReadOptions, BudgetRecord

### Community 44 - "storage/copy/copy.py"
Cohesion: 0.12
Nodes (3): CopyListOptions, CopyReadOptions, CopyRecord

### Community 45 - "get_run_id"
Cohesion: 0.11
Nodes (5): get_audit_query(), get_reference(), get_run_id(), get_voter(), list_audit()

### Community 46 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 52 - "service/request/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusNotShippedError, SERequestStatusOfferChoiceMadeError, SERequestStatusReasonMissingError, SERequestStatusTransitionError

### Community 54 - "case.py"
Cohesion: 0.13
Nodes (3): VulnerabilityCaseListOptions, VulnerabilityCaseReadOptions, VulnerabilityCaseRecord

### Community 58 - "RunProblemHandler"
Cohesion: 0.17
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 59 - "SEConfigurationInvalidError"
Cohesion: 0.14
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 65 - "refresh"
Cohesion: 0.15
Nodes (3): mcp_config(), refresh(), status()

### Community 66 - "HealthService"
Cohesion: 0.15
Nodes (3): get_health_service(), health(), HealthService

### Community 67 - "get_request"
Cohesion: 0.14
Nodes (3): get_request(), list_requests(), submit()

### Community 69 - "service/agent/exceptions/__init__.py"
Cohesion: 0.17
Nodes (5): SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 70 - "storage/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestOfferChoiceAlreadyStoredError, SERequestStatusStorageError

### Community 75 - "get_user_ticket"
Cohesion: 0.16
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 84 - "operation_problem.py"
Cohesion: 0.21
Nodes (4): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError

### Community 96 - "SERequestVoteDuplicateError"
Cohesion: 0.21
Nodes (4): SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 98 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 108 - "SECompanySourceUnreadableError"
Cohesion: 0.29
Nodes (3): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError

### Community 112 - "._write"
Cohesion: 0.27
Nodes (3): SERequestVoteAlreadyStoredError, SERequestVoteStorageError, SERequestVoteTicketMissingError

### Community 115 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 122 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 123 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 128 - "SERequestIntakeRefusedError"
Cohesion: 0.32
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 130 - "intake"
Cohesion: 0.29
Nodes (7): intake, hds_certified_model_path, health_sectors, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 131 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 138 - "app.yaml"
Cohesion: 0.33
Nodes (5): database, host, name, quality, min_runs

### Community 148 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 149 - "copies"
Cohesion: 0.50
Nodes (4): copies, hds_certified_path, health_data_sectors, masking_catalog_path

### Community 150 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

### Community 151 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

### Community 152 - "request_status"
Cohesion: 0.50
Nodes (4): request_status, notice_catalog_path, studied_label, vote_threshold

### Community 153 - "vulnerability_cases"
Cohesion: 0.50
Nodes (4): vulnerability_cases, alert_before_h, alert_interval_s, disclosure_delay_days

## Knowledge Gaps
- **185 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Database` connect `get_logger` to `UserTicketRepository`, `._records`, `AsyncRunnable`, `.__init__`, `typing`, `VulnerabilityCaseRepository`, `VulnerabilityCaseService`, `.__init__`, `RequestStatusService`, `CostService`, `.__init__`, `service/request/request.py`, `v1/agent/devops_agent.py`, `AppFactory`, `service/github/vulnerability_case.py`, `service/request/status.py`, `KpiCalculator`, `BudgetService`, `RequestStatusRepository`, `storage/agent/devops_agent.py`, `.__init__`, `.__init__`, `.__init__`, `storage/request/request.py`, `.__init__`, `storage/spend/budget.py`, `storage/copy/copy.py`, `RequestRepository`, `case.py`, `.__init__`, `DevOpsAgentService`, `DevOpsAgentRepository`, `Clock`, `AuditRepository`, `RequestVoteRepository`, `RequestService`, `.__init__`, `.__init__`?**
  _High betweenness centrality (0.195) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `Database` (e.g. with `DevOpsAgentService` and `QualityService`) actually correct?**
  _`Database` has 23 INFERRED edges - model-reasoned connections that need verification._
- **Should `get_logger` be split into smaller, more focused modules?**
  _Cohesion score 0.06453028972783142 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `get_logger`, `UserTicketRepository`, `get_request`, `.create_triage`, `VulnerabilityRepository`, `PagedService`, `._file_issues`, `IntakeSubmission`, `._updated`, `RepositoryOptions`, `service/request/request.py`, `RequestRepository`, `AppFactory`, `.__init__`, `Clock`, `.create`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `get_request_status_service()`) actually correct?**
  _`RequestStatusService` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.05472636815920398 - nodes in this community are weakly interconnected._
- **Why does `RequestStatusRepository` connect `RequestStatusRepository` to `get_logger`, `.__init__`, `._all`, `.__init__`, `storage/request/request.py`, `RequestStatusService`, `.create`, `RepositoryOptions`, `.list`, `service/request/status.py`, `.read`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._