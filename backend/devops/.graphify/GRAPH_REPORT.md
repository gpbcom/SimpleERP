# Graph Report - devops

## Corpus Check
- 231 files · ~84,493 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3037 nodes · 6446 edges · 240 communities (51 shown, 189 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 300 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UserTicketRepository
- VulnerabilityRepository
- RequestRepository
- service/request/request.py
- ._all
- RequestContextMiddleware
- dependencies.py
- jobs/vulnerability_deadline_alert_job.py
- VulnerabilityCaseService
- file
- service/copy/copy.py
- RequestVoteRepository
- VulnerabilityCaseRepository
- RequestStatusRepository
- CopyRepository
- PagedService
- AuditRepository
- RequestStatusService
- get_vulnerability_case_service
- AppFactory
- add_comment
- Database
- AsyncRunnable
- KpiCalculator
- CopyService
- UserTicketService
- sqlalchemy
- get_company
- ConfigurationRepository
- run_problem.py
- BaseService
- app.py
- set_budget
- service/request/exceptions/__init__.py
- get_logger
- storage/request/request.py
- storage/request/exceptions/__init__.py
- TableBase
- record_run
- paged.py
- RunProblemHandler
- DevOpsAgentService
- ToolRunner
- BudgetService
- codes
- service/request/vote.py
- database.py
- typing
- storage/copy/company_source.py
- operation_problem.py
- page
- refresh
- storage/request/status.py
- get_request
- DatabaseJob
- Migrator
- copy_mcp_server.py
- service/github/user/ticket/ticket.py
- get_user_ticket
- RequestVoteService
- DevOpsAgentRepository
- CopyMcpServer
- storage/agent/devops_agent.py
- service/github/vulnerability_case.py
- RequestService
- ProblemHandler
- SERequestStatusError
- service/agent/exceptions/__init__.py
- LogService
- Clock
- database
- storage/spend/budget.py
- texts
- report
- statuses
- triage_targets
- github
- tools
- list_user_features
- SEDevOpsAgentRunDuplicateError
- v0001_first_tables.py
- app.yaml
- intake
- default
- list_audit
- SEDevOpsAgentRunAlreadyStoredError
- SEVulnerabilityCaseAlreadyStoredError
- SEConfigurationFileUnreadableError
- get_voter
- budgets
- copies
- high
- normal
- vulnerability_cases
- sanitiser-patterns.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `get_logger()` - 85 edges
2. `Database` - 80 edges
3. `TableBase` - 65 edges
4. `RequestStatusService` - 62 edges
5. `VulnerabilityCaseService` - 54 edges
6. `RequestService` - 53 edges
7. `RequestStatusRepository` - 51 edges
8. `DevOpsAgentRepository` - 46 edges
9. `RequestRepository` - 43 edges
10. `UserTicketRepository` - 37 edges

## Surprising Connections (you probably didn't know these)
- `A2aAgent` --uses--> `ToolRunner`  [INFERRED]
  src/erp_devops/api/a2a_agent/a2a_agent.py → src/erp_devops/api/tool_runner/tool_runner.py
- `AppFactory` --uses--> `CopyMcpServer`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/copy_mcp_server/copy_mcp_server.py
- `AppFactory` --uses--> `RunProblemHandler`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/exception_handlers/run_problem.py
- `AppFactory` --uses--> `AppLifespan`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/lifespan.py
- `AppFactory` --uses--> `RequestContextErrorHandler`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/request_context/request_context_error.py

## Import Cycles
- None detected.

## Communities (240 total, 189 thin omitted)

### Community 3 - "service/request/request.py"
Cohesion: 0.07
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 6 - "dependencies.py"
Cohesion: 0.08
Nodes (4): RoleGuard, QualityService, UserFeatureService, CostService

### Community 7 - "jobs/vulnerability_deadline_alert_job.py"
Cohesion: 0.06
Nodes (6): DatabaseJobFactory, RunnableFactory, VulnerabilityDeadlineAlertJobFactory, VulnerabilityDeadlineAlertJob, BaseRunnable, Runnable

### Community 9 - "file"
Cohesion: 0.05
Nodes (43): level, class, class, datefmt, format, filters, formatter, stream (+35 more)

### Community 10 - "service/copy/copy.py"
Cohesion: 0.09
Nodes (5): Masker, CopyRefreshJobFactory, CopyRefreshJob, HealthDataGuard, CompanySourceRepository

### Community 18 - "get_vulnerability_case_service"
Cohesion: 0.13
Nodes (11): get_vulnerability_case_service(), case(), change(), close(), confirm(), create_case(), disclose(), history() (+3 more)

### Community 19 - "AppFactory"
Cohesion: 0.07
Nodes (5): A2aAgent, AppFactory, AssistantMcpServer, refuse_nul_text(), HealthService

### Community 20 - "add_comment"
Cohesion: 0.12
Nodes (8): add_comment(), choose_factory_offer(), factory_offer(), get_status(), list_comments(), offer_factory(), rate(), record_event()

### Community 26 - "sqlalchemy"
Cohesion: 0.22
Nodes (3): VulnerabilityCaseTable, VulnerabilityCaseHistoryTable, VulnerabilityNoticeTable

### Community 27 - "get_company"
Cohesion: 0.12
Nodes (6): get_company(), get_request_vote_service(), cast(), company_votes(), public(), withdraw()

### Community 29 - "run_problem.py"
Cohesion: 0.12
Nodes (7): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 30 - "BaseService"
Cohesion: 0.09
Nodes (3): BaseService, BaseRepository, EntityOperations

### Community 31 - "app.py"
Cohesion: 0.12
Nodes (5): ConfigurationService, SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 32 - "set_budget"
Cohesion: 0.12
Nodes (5): get_budget_service(), budget(), notices(), run_admission(), set_budget()

### Community 33 - "service/request/exceptions/__init__.py"
Cohesion: 0.11
Nodes (7): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError, SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestTriageError, SERequestTriageTransitionError

### Community 34 - "get_logger"
Cohesion: 0.10
Nodes (9): get_audit_query(), get_health_service(), get_logger(), get_quality_service(), get_reference(), get_request_status_service(), get_run_id(), get_user_feature_service() (+1 more)

### Community 35 - "storage/request/request.py"
Cohesion: 0.10
Nodes (6): SqlRepository, RequestScreenshotRegionTable, RequestScreenshotTable, UserTicketTable, RequestVoteHistoryTable, RequestVoteTable

### Community 36 - "storage/request/exceptions/__init__.py"
Cohesion: 0.12
Nodes (10): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestOfferChoiceAlreadyStoredError, SERequestStatusStorageError, SERequestStatusTicketMissingError, SERequestVoteAlreadyStoredError (+2 more)

### Community 37 - "TableBase"
Cohesion: 0.12
Nodes (9): AgentRunReadTable, TableBase, MaskedCopyTable, MaskedCopyEventTable, MaskedCopyLogTable, MaskedCopyMetricTable, MaskedCopyRecordTable, CopyReadTable (+1 more)

### Community 38 - "record_run"
Cohesion: 0.13
Nodes (6): authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 39 - "paged.py"
Cohesion: 0.17
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 41 - "RunProblemHandler"
Cohesion: 0.13
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 42 - "DevOpsAgentService"
Cohesion: 0.17
Nodes (5): get_audit_service(), get_devops_agent_service(), DevOpsAgentService, AuditingService, AuditService

### Community 46 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 47 - "service/request/vote.py"
Cohesion: 0.13
Nodes (4): SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 48 - "database.py"
Cohesion: 0.18
Nodes (5): SEDatabaseError, SEDatabaseMigrationError, SEDatabaseNotAnsweringError, SEDatabaseNotOpenError, SEDatabaseRefusedError

### Community 49 - "typing"
Cohesion: 0.16
Nodes (3): RequestContextErrorHandler, JsonLinesFormatter, LogContext

### Community 50 - "storage/copy/company_source.py"
Cohesion: 0.14
Nodes (3): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError

### Community 51 - "operation_problem.py"
Cohesion: 0.16
Nodes (7): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 54 - "page"
Cohesion: 0.13
Nodes (3): get_cost_service(), page(), request_costs()

### Community 56 - "refresh"
Cohesion: 0.15
Nodes (4): get_copy_service(), mcp_config(), refresh(), status()

### Community 57 - "storage/request/status.py"
Cohesion: 0.11
Nodes (7): RequestCommentTable, RequestOfferChoiceTable, RequestRatingTable, RequestNoticeTable, RequestWebhookTable, RequestTable, UserTicketHistoryTable

### Community 58 - "get_request"
Cohesion: 0.13
Nodes (4): get_request_service(), get_request(), list_requests(), submit()

### Community 63 - "get_user_ticket"
Cohesion: 0.15
Nodes (4): get_user_ticket_service(), get_draft(), get_user_ticket(), list_user_tickets()

### Community 67 - "storage/agent/devops_agent.py"
Cohesion: 0.13
Nodes (4): AgentRightTable, AgentRunRequestTable, AgentRunTable, AgentRunWriteTable

### Community 76 - "SERequestStatusError"
Cohesion: 0.17
Nodes (7): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusNotShippedError, SERequestStatusOfferChoiceMadeError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError

### Community 87 - "service/agent/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEQualityError, SEQualityInvalidPeriodError

### Community 90 - "database"
Cohesion: 0.17
Nodes (12): database, connect_timeout_s, host, loader_user, name, owner_password_key, owner_user, pool_size (+4 more)

### Community 92 - "storage/spend/budget.py"
Cohesion: 0.18
Nodes (4): CompanySourceTable, RequestBudgetTable, RequestBudgetHistoryTable, BudgetNoticeTable

### Community 95 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 112 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 116 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 117 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 125 - "app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, request_status, notice_catalog_path, studied_label, vote_threshold

### Community 126 - "intake"
Cohesion: 0.29
Nodes (7): intake, hds_certified_model_path, health_sectors, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 127 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 147 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 148 - "copies"
Cohesion: 0.50
Nodes (4): copies, hds_certified_path, health_data_sectors, masking_catalog_path

### Community 149 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 150 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

### Community 151 - "vulnerability_cases"
Cohesion: 0.50
Nodes (4): vulnerability_cases, alert_before_h, alert_interval_s, disclosure_delay_days

## Knowledge Gaps
- **189 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Database` connect `Database` to `UserTicketRepository`, `.__init__`, `RequestRepository`, `service/request/request.py`, `._all`, `dependencies.py`, `.connection`, `VulnerabilityCaseService`, `service/copy/copy.py`, `RequestVoteRepository`, `.__init__`, `VulnerabilityCaseRepository`, `CopyRepository`, `RequestStatusRepository`, `AuditRepository`, `.__init__`, `RequestStatusService`, `.__init__`, `.__init__`, `KpiCalculator`, `CopyService`, `UserTicketService`, `sqlalchemy`, `._password`, `storage/request/request.py`, `TableBase`, `.__init__`, `DevOpsAgentService`, `BudgetService`, `service/request/vote.py`, `database.py`, `storage/copy/company_source.py`, `storage/request/status.py`, `DatabaseJob`, `service/github/user/ticket/ticket.py`, `RequestVoteService`, `DevOpsAgentRepository`, `storage/agent/devops_agent.py`, `service/github/vulnerability_case.py`, `RequestService`, `service/request/status.py`, `service/spend/budget.py`, `Clock`, `storage/spend/budget.py`, `.__init__`?**
  _High betweenness centrality (0.179) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `Database` (e.g. with `DevOpsAgentService` and `QualityService`) actually correct?**
  _`Database` has 23 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.061343204653622425 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `UserTicketRepository`, `.create_triage`, `VulnerabilityRepository`, `service/request/request.py`, `.create`, `RequestRepository`, `dependencies.py`, `IntakeSubmission`, `._file_issues`, `._updated`, `PagedService`, `.update`, `.__init__`, `AppFactory`, `Database`, `Clock`, `get_request`, `app.py`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Should `VulnerabilityRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.06823529411764706 - nodes in this community are weakly interconnected._
- **Why does `RequestStatusService` connect `RequestStatusService` to `.__init__`, `RequestRepository`, `dependencies.py`, `RequestVoteRepository`, `RequestStatusRepository`, `PagedService`, `AppFactory`, `add_comment`, `Database`, `app.py`, `get_logger`, `._unsupported`, `service/request/vote.py`, `CompanyId`, `RequestVoteService`, `service/request/status.py`, `.offer_factory`, `Clock`, `.choose_factory_offer`, `statuses`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Should `RequestRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.0782312925170068 - nodes in this community are weakly interconnected._