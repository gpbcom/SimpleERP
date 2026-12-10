# Graph Report - devops

## Corpus Check
- 182 files · ~69,136 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2756 nodes · 5573 edges · 209 communities (47 shown, 162 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 223 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- BudgetRepository
- UserTicketRepository
- get_logger
- VulnerabilityRepository
- get_company
- service/copy/copy.py
- app.py
- CopyRepository
- file
- .__call__
- RequestRepository
- PagedService
- AsyncRunnable
- AuditEntry
- typing
- logging
- ._load
- VulnerabilityCaseService
- CostService
- service/github/vulnerability_case.py
- change
- DevOpsAgentService
- VulnerabilityCaseRepository
- RequestStatus
- CopyService
- v1/copy/copy.py
- RequestStatusService
- set_budget
- RequestVoteRepository
- paged.py
- storage/request/exceptions/__init__.py
- company_votes
- RequestStatusRepository
- storage/copy/exceptions/__init__.py
- VulnerabilityDeadlineAlertJob
- codes
- A2aAgent
- service/request/exceptions/__init__.py
- ToolRunner
- AuditRepository
- ProblemHandler
- copy_mcp_server.py
- get_request
- service/agent/exceptions/__init__.py
- RequestVoteService
- BudgetService
- page
- get_user_ticket
- CopyMcpServer
- refresh
- service/github/user/ticket/ticket.py
- SEJsonLinesFileError
- KpiCalculator
- storage/agent/exceptions/__init__.py
- storage/exceptions/__init__.py
- operation_problem.py
- EvaluationSetBuilder
- triage_targets
- Clock
- DevOpsAgentRepository
- app.yaml
- request_status
- texts
- RequestService
- list_user_features
- SERequestVoteDuplicateError
- SEVulnerabilityCaseStorageError
- github
- intake
- tools
- SERequestIntakeRefusedError
- copies
- default
- vulnerability_cases
- JsonLinesFormatter
- SERequestScreenshotUnreadableError
- SERequestVoteRecordUnreadableError
- low
- sanitiser-patterns.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `get_logger()` - 84 edges
2. `RequestStatusService` - 61 edges
3. `VulnerabilityCaseService` - 52 edges
4. `RequestService` - 52 edges
5. `RequestStatusRepository` - 39 edges
6. `UserTicketRepository` - 37 edges
7. `DevOpsAgentService` - 33 edges
8. `BudgetService` - 33 edges
9. `AppFactory` - 32 edges
10. `CopyService` - 31 edges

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

## Communities (209 total, 162 thin omitted)

### Community 0 - "BudgetRepository"
Cohesion: 0.05
Nodes (5): BudgetRepository, SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 2 - "get_logger"
Cohesion: 0.05
Nodes (15): get_audit_query(), get_audit_service(), get_copy_service(), get_cost_service(), get_health_service(), get_logger(), get_quality_service(), get_reference() (+7 more)

### Community 4 - "get_company"
Cohesion: 0.10
Nodes (12): get_company(), get_request_status_service(), add_comment(), choose_factory_offer(), factory_offer(), get_status(), list_comments(), notices() (+4 more)

### Community 5 - "service/copy/copy.py"
Cohesion: 0.08
Nodes (5): Masker, CopyRefreshJobFactory, CopyRefreshJob, HealthDataGuard, CompanySourceRepository

### Community 6 - "app.py"
Cohesion: 0.07
Nodes (9): AppFactory, AssistantMcpServer, AppLifespan, RequestContextErrorHandler, RequestContextMiddleware, UserTicketService, ConfigurationService, LogService (+1 more)

### Community 7 - "CopyRepository"
Cohesion: 0.07
Nodes (3): CopyRepository, SECopyStorageError, SECopyStorageUnreadableError

### Community 8 - "file"
Cohesion: 0.05
Nodes (43): level, class, class, datefmt, format, filters, formatter, stream (+35 more)

### Community 12 - "AsyncRunnable"
Cohesion: 0.07
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 13 - "AuditEntry"
Cohesion: 0.06
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 14 - "typing"
Cohesion: 0.15
Nodes (4): BaseRepository, JsonLinesRepository, ConfigurationRepository, EntityOperations

### Community 15 - "logging"
Cohesion: 0.12
Nodes (5): RoleGuard, QualityService, BaseService, UserFeatureService, HealthService

### Community 16 - "._load"
Cohesion: 0.07
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 18 - "CostService"
Cohesion: 0.09
Nodes (4): CostService, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 19 - "service/github/vulnerability_case.py"
Cohesion: 0.11
Nodes (8): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 20 - "change"
Cohesion: 0.12
Nodes (10): case(), change(), close(), confirm(), create_case(), disclose(), history(), list_cases() (+2 more)

### Community 21 - "DevOpsAgentService"
Cohesion: 0.13
Nodes (8): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run(), DevOpsAgentService

### Community 25 - "v1/copy/copy.py"
Cohesion: 0.11
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 28 - "set_budget"
Cohesion: 0.12
Nodes (5): get_budget_service(), budget(), notices(), run_admission(), set_budget()

### Community 31 - "paged.py"
Cohesion: 0.15
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 33 - "storage/request/exceptions/__init__.py"
Cohesion: 0.13
Nodes (11): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestCommentRecordUnreadableError, SERequestNoticeRecordUnreadableError, SERequestOfferChoiceRecordUnreadableError, SERequestRatingRecordUnreadableError (+3 more)

### Community 34 - "company_votes"
Cohesion: 0.13
Nodes (4): cast(), company_votes(), public(), withdraw()

### Community 37 - "storage/copy/exceptions/__init__.py"
Cohesion: 0.11
Nodes (5): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError

### Community 40 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 45 - "service/request/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusNotShippedError, SERequestStatusOfferChoiceMadeError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestTriageError, SERequestTriageTransitionError

### Community 47 - "AuditRepository"
Cohesion: 0.16
Nodes (3): AuditingService, AuditService, AuditRepository

### Community 52 - "get_request"
Cohesion: 0.13
Nodes (4): get_request_service(), get_request(), list_requests(), submit()

### Community 53 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 57 - "get_user_ticket"
Cohesion: 0.15
Nodes (4): get_user_ticket_service(), get_draft(), get_user_ticket(), list_user_tickets()

### Community 59 - "refresh"
Cohesion: 0.15
Nodes (3): mcp_config(), refresh(), status()

### Community 62 - "SEJsonLinesFileError"
Cohesion: 0.16
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 71 - "storage/agent/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 72 - "storage/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 73 - "operation_problem.py"
Cohesion: 0.21
Nodes (4): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError

### Community 77 - "triage_targets"
Cohesion: 0.15
Nodes (13): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release (+5 more)

### Community 83 - "app.yaml"
Cohesion: 0.18
Nodes (10): budgets, default_turn_limit, turn_limits, warning_thresholds_pct, quality, min_runs, store, audit_path (+2 more)

### Community 84 - "request_status"
Cohesion: 0.18
Nodes (11): request_status, comments_path, notice_catalog_path, notices_path, offer_choices_path, ratings_path, statuses_path, studied_label (+3 more)

### Community 85 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 98 - "SERequestVoteDuplicateError"
Cohesion: 0.27
Nodes (4): SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 103 - "SEVulnerabilityCaseStorageError"
Cohesion: 0.36
Nodes (3): SEVulnerabilityCaseRecordUnreadableError, SEVulnerabilityCaseStorageError, SEVulnerabilityNoticeRecordUnreadableError

### Community 106 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 107 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 108 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 111 - "SERequestIntakeRefusedError"
Cohesion: 0.32
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 112 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 113 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 116 - "vulnerability_cases"
Cohesion: 0.33
Nodes (6): vulnerability_cases, alert_before_h, alert_interval_s, cases_path, disclosure_delay_days, notices_path

### Community 130 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **162 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestService` connect `RequestService` to `IntakeSubmission`, `UserTicketRepository`, `._updated`, `VulnerabilityRepository`, `.__init__`, `app.py`, `._file_issues`, `PagedService`, `RequestRepository`, `Clock`, `logging`, `.create`, `service/request/request.py`, `get_request`, `.create_triage`?**
  _High betweenness centrality (0.089) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `get_request_status_service()`) actually correct?**
  _`RequestStatusService` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `BudgetRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.05325814536340852 - nodes in this community are weakly interconnected._
- **Why does `RequestStatusService` connect `RequestStatusService` to `._unsupported`, `get_company`, `RequestStatusRepository`, `app.py`, `._apply`, `service/request/status.py`, `RequestRepository`, `PagedService`, `Clock`, `logging`, `.__init__`, `.__init__`, `.update`, `RequestStatus`, `service/request/vote.py`, `RequestVoteService`, `.choose_factory_offer`, `RequestVoteRepository`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `VulnerabilityCaseService` (e.g. with `AppFactory` and `get_vulnerability_case_service()`) actually correct?**
  _`VulnerabilityCaseService` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.06954887218045112 - nodes in this community are weakly interconnected._
- **Why does `BaseRepository` connect `typing` to `BudgetRepository`, `UserTicketRepository`, `VulnerabilityRepository`, `RequestStatusRepository`, `service/copy/copy.py`, `.read`, `CopyRepository`, `storage/github/user/ticket/ticket.py`, `service/request/status.py`, `RequestRepository`, `AuditRepository`, `DevOpsAgentRepository`, `VulnerabilityCaseRepository`, `RequestVoteRepository`, `service/agent/devops_agent.py`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._