# Graph Report - devops

## Corpus Check
- 212 files · ~82,836 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3133 nodes · 6532 edges · 229 communities (49 shown, 180 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 299 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- VulnerabilityCaseService
- RequestRepository
- UserTicketRepository
- service/request/request.py
- Database
- ._records
- VulnerabilityRepository
- get_company
- BudgetRepository
- CopyMcpServer
- file
- get_logger
- DevOpsAgentService
- VulnerabilityCaseRepository
- ToolRunner
- RequestStatusRepository
- typing
- RepositoryOptions
- get_vulnerability_case_service
- jobs/copy_refresh_job.py
- KpiCalculator
- CopyService
- mcp/copy.py
- logging
- ConfigurationRepository
- app.py
- storage/agent/devops_agent.py
- middlewares/context.py
- company_votes
- record_run
- A2aAgent
- jobs/database_job.py
- .run
- Masker
- ._add
- set_budget
- v1/copy/copy.py
- storage/copy/copy.py
- AuditRepository
- SEReadNotFoundError
- codes
- AgentRecord
- ._load
- storage/request/exceptions/__init__.py
- get_request
- service/agent/exceptions/__init__.py
- jobs/vulnerability_deadline_alert_job.py
- service/github/exceptions/__init__.py
- page
- get_user_ticket
- refresh
- AuditingService
- service/request/exceptions/__init__.py
- problem.py
- RequestVoteRepository
- ProblemHandler
- factories/runnable.py
- HealthService
- AsyncRunnable
- BudgetService
- service/request/vote.py
- SERequestStatusError
- DevOpsAgentRepository
- operation.py
- .create
- SECostRequestUnknownError
- texts
- .tags
- RequestService
- RequestStatusService
- report
- triage_targets
- github
- tools
- list_user_features
- SERequestVoteAlreadyStoredError
- intake
- default
- SEConfigurationFileUnreadableError
- app.yaml
- RunnableFactory
- SERequestScreenshotUnreadableError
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
  src/erp_devops/api/ai/a2a/agent.py → src/erp_devops/api/ai/tool/runner.py
- `AppFactory` --uses--> `A2aAgent`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/ai/a2a/agent.py
- `AppLifespan` --uses--> `MountedApp`  [INFERRED]
  src/erp_devops/api/lifespan.py → src/erp_devops/api/ai/bases/mounted_app.py
- `AssistantMcpServer` --uses--> `ToolRunner`  [INFERRED]
  src/erp_devops/api/ai/mcp/assistant.py → src/erp_devops/api/ai/tool/runner.py
- `AppFactory` --uses--> `AssistantMcpServer`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/ai/mcp/assistant.py

## Import Cycles
- None detected.

## Communities (229 total, 180 thin omitted)

### Community 3 - "service/request/request.py"
Cohesion: 0.05
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 8 - "get_company"
Cohesion: 0.10
Nodes (12): get_company(), get_request_status_service(), add_comment(), choose_factory_offer(), factory_offer(), get_status(), list_comments(), notices() (+4 more)

### Community 9 - "BudgetRepository"
Cohesion: 0.06
Nodes (4): BudgetRepository, BudgetListOptions, BudgetReadOptions, BudgetRecord

### Community 11 - "file"
Cohesion: 0.05
Nodes (43): level, class, class, datefmt, format, filters, formatter, stream (+35 more)

### Community 12 - "get_logger"
Cohesion: 0.08
Nodes (13): get_audit_query(), get_audit_service(), get_budget_service(), get_copy_service(), get_cost_service(), get_logger(), get_quality_service(), get_reference() (+5 more)

### Community 17 - "typing"
Cohesion: 0.10
Nodes (3): BaseService, BaseRepository, EntityOperations

### Community 18 - "RepositoryOptions"
Cohesion: 0.12
Nodes (11): RepositoryOptions, VulnerabilityCaseReadOptions, RequestRecord, RequestStatusRecord, RequestVoteRecord, RequestListOptions, RequestReadOptions, RequestStatusListOptions (+3 more)

### Community 19 - "get_vulnerability_case_service"
Cohesion: 0.13
Nodes (11): get_vulnerability_case_service(), case(), change(), close(), confirm(), create_case(), disclose(), history() (+3 more)

### Community 20 - "jobs/copy_refresh_job.py"
Cohesion: 0.09
Nodes (4): CopyRefreshJobFactory, CopyRefreshJob, HealthDataGuard, CompanySourceRepository

### Community 25 - "mcp/copy.py"
Cohesion: 0.11
Nodes (3): MountedApp, AssistantMcpServer, McpServer

### Community 29 - "app.py"
Cohesion: 0.12
Nodes (8): AppFactory, AppLifespan, QualityService, UserIssueService, UserFeatureService, UserTicketService, ConfigurationService, LogService

### Community 31 - "middlewares/context.py"
Cohesion: 0.10
Nodes (4): RequestContextErrorHandler, RequestContextMiddleware, JsonLinesFormatter, LogContext

### Community 32 - "company_votes"
Cohesion: 0.12
Nodes (5): get_request_vote_service(), cast(), company_votes(), public(), withdraw()

### Community 33 - "record_run"
Cohesion: 0.13
Nodes (7): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 36 - ".run"
Cohesion: 0.10
Nodes (3): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError

### Community 40 - "set_budget"
Cohesion: 0.13
Nodes (4): budget(), notices(), run_admission(), set_budget()

### Community 41 - "v1/copy/copy.py"
Cohesion: 0.13
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 43 - "storage/copy/copy.py"
Cohesion: 0.12
Nodes (3): CopyListOptions, CopyReadOptions, CopyRecord

### Community 44 - "AuditRepository"
Cohesion: 0.18
Nodes (4): AuditService, AuditRepository, AuditReadOptions, AuditRecord

### Community 45 - "SEReadNotFoundError"
Cohesion: 0.18
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 46 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 49 - "AgentRecord"
Cohesion: 0.13
Nodes (5): AgentListOptions, AgentReadOptions, AgentRecord, VulnerabilityCaseListOptions, VulnerabilityCaseRecord

### Community 50 - "._load"
Cohesion: 0.13
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 51 - "storage/request/exceptions/__init__.py"
Cohesion: 0.16
Nodes (7): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestOfferChoiceAlreadyStoredError, SERequestStatusStorageError, SERequestStatusTicketMissingError

### Community 52 - "get_request"
Cohesion: 0.13
Nodes (4): get_request_service(), get_request(), list_requests(), submit()

### Community 53 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 55 - "service/github/exceptions/__init__.py"
Cohesion: 0.19
Nodes (8): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 58 - "get_user_ticket"
Cohesion: 0.15
Nodes (4): get_user_ticket_service(), get_draft(), get_user_ticket(), list_user_tickets()

### Community 60 - "refresh"
Cohesion: 0.15
Nodes (3): mcp_config(), refresh(), status()

### Community 62 - "service/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SERequestTriageError, SERequestTriageTransitionError, SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 64 - "problem.py"
Cohesion: 0.15
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 75 - "HealthService"
Cohesion: 0.16
Nodes (3): get_health_service(), health(), HealthService

### Community 86 - "SERequestStatusError"
Cohesion: 0.20
Nodes (6): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusNotShippedError, SERequestStatusOfferChoiceMadeError, SERequestStatusReasonMissingError, SERequestStatusTransitionError

### Community 90 - "operation.py"
Cohesion: 0.21
Nodes (4): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError

### Community 98 - "SECostRequestUnknownError"
Cohesion: 0.24
Nodes (3): SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 99 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 117 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 122 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 123 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 128 - "SERequestVoteAlreadyStoredError"
Cohesion: 0.32
Nodes (3): SERequestVoteAlreadyStoredError, SERequestVoteStorageError, SERequestVoteTicketMissingError

### Community 129 - "intake"
Cohesion: 0.29
Nodes (7): intake, hds_certified_model_path, health_sectors, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 130 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 135 - "app.yaml"
Cohesion: 0.33
Nodes (5): database, host, name, quality, min_runs

### Community 146 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 147 - "copies"
Cohesion: 0.50
Nodes (4): copies, hds_certified_path, health_data_sectors, masking_catalog_path

### Community 148 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

### Community 149 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

### Community 150 - "request_status"
Cohesion: 0.50
Nodes (4): request_status, notice_catalog_path, studied_label, vote_threshold

### Community 151 - "vulnerability_cases"
Cohesion: 0.50
Nodes (4): vulnerability_cases, alert_before_h, alert_interval_s, disclosure_delay_days

## Knowledge Gaps
- **180 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Database` connect `Database` to `VulnerabilityCaseService`, `RequestRepository`, `UserTicketRepository`, `service/request/request.py`, `.__init__`, `._records`, `BudgetRepository`, `DevOpsAgentService`, `.__init__`, `VulnerabilityCaseRepository`, `RequestStatusRepository`, `typing`, `.__init__`, `jobs/copy_refresh_job.py`, `KpiCalculator`, `service/request/status.py`, `CopyService`, `.__init__`, `logging`, `.__init__`, `app.py`, `storage/agent/devops_agent.py`, `jobs/database_job.py`, `.__init__`, `storage/copy/copy.py`, `AuditRepository`, `service/github/user/ticket/ticket.py`, `RequestVoteRepository`, `BudgetService`, `service/request/vote.py`, `DevOpsAgentRepository`, `RequestService`, `RequestStatusService`, `.__init__`, `.__init__`?**
  _High betweenness centrality (0.196) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `Database` (e.g. with `DevOpsAgentService` and `QualityService`) actually correct?**
  _`Database` has 23 INFERRED edges - model-reasoned connections that need verification._
- **Should `VulnerabilityCaseService` be split into smaller, more focused modules?**
  _Cohesion score 0.0563165905631659 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `VulnerabilityCaseService`, `RequestRepository`, `IntakeSubmission`, `service/request/request.py`, `.create_triage`, `Database`, `UserTicketRepository`, `VulnerabilityRepository`, `._updated`, `get_logger`, `._file_issues`, `service/request/vote.py`, `RepositoryOptions`, `get_request`, `.create`, `.__init__`, `._view_of`, `app.py`?**
  _High betweenness centrality (0.085) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `get_request_status_service()`) actually correct?**
  _`RequestStatusService` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `RequestRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.05046948356807512 - nodes in this community are weakly interconnected._
- **Why does `RequestStatusRepository` connect `RequestStatusRepository` to `.__init__`, `Database`, `.read`, `.create`, `RequestStatusService`, `RepositoryOptions`, `storage/request/exceptions/__init__.py`, `service/request/status.py`, `.__init__`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._