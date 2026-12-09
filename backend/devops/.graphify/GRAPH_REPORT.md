# Graph Report - devops

## Corpus Check
- 174 files · ~65,124 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2601 nodes · 5249 edges · 188 communities (47 shown, 141 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 214 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- VulnerabilityCaseService
- UserTicketRepository
- BudgetService
- RequestStatusService
- DevOpsAgentRepository
- get_logger
- BudgetRepository
- VulnerabilityRepository
- assistant_mcp_server.py
- get_company
- service/copy/copy.py
- v1/github/vulnerability_case.py
- ToolRunner
- typing
- AsyncRunnable
- storage/copy/exceptions/__init__.py
- SEVulnerabilityCaseStorageError
- CopyMcpServer
- RunProblemHandler
- file
- UserTicketService
- service/spend/cost.py
- storage/request/status.py
- RequestRepository
- v1/agent/devops_agent.py
- company_votes
- service/request/status.py
- CopyService
- RequestVoteRepository
- CostService
- AppFactory
- LogService
- record_run
- SECopyStorageUnreadableError
- service/exceptions/__init__.py
- A2aAgent
- codes
- RequestStatusRepository
- v1/copy/copy.py
- operation_problem.py
- service/request/exceptions/__init__.py
- AuditRepository
- service/agent/exceptions/__init__.py
- RequestVoteService
- HealthService
- page
- ProblemHandler
- service/github/exceptions/__init__.py
- .create
- SEJsonLinesFileError
- storage/request/exceptions/__init__.py
- problem.py
- list_requests
- get_user_ticket
- RequestService
- KpiCalculator
- jobs/vulnerability_deadline_alert_job.py
- storage/exceptions/__init__.py
- DevOpsAgentService
- EvaluationSetBuilder
- triage_targets
- SEConfigurationInvalidError
- storage/platform/exceptions/__init__.py
- app.yaml
- request_status
- texts
- report
- github
- intake
- tools
- list_user_features
- copies
- default
- vulnerability_cases
- SERequestScreenshotUnreadableError
- low
- sanitiser-patterns.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `get_logger()` - 80 edges
2. `RequestStatusService` - 61 edges
3. `VulnerabilityCaseService` - 52 edges
4. `RequestService` - 52 edges
5. `RequestStatusRepository` - 39 edges
6. `UserTicketRepository` - 37 edges
7. `DevOpsAgentService` - 33 edges
8. `BudgetService` - 33 edges
9. `CopyService` - 31 edges
10. `AppFactory` - 30 edges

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

## Communities (188 total, 141 thin omitted)

### Community 2 - "BudgetService"
Cohesion: 0.05
Nodes (5): budget(), notices(), run_admission(), set_budget(), BudgetService

### Community 5 - "DevOpsAgentRepository"
Cohesion: 0.05
Nodes (6): DevOpsAgentRepository, SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 6 - "get_logger"
Cohesion: 0.09
Nodes (15): get_audit_service(), get_budget_service(), get_copy_service(), get_cost_service(), get_logger(), get_quality_service(), get_request_service(), get_request_vote_service() (+7 more)

### Community 7 - "BudgetRepository"
Cohesion: 0.06
Nodes (5): BudgetRepository, SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 9 - "assistant_mcp_server.py"
Cohesion: 0.07
Nodes (4): AssistantMcpServer, AppLifespan, McpServer, MountedApp

### Community 10 - "get_company"
Cohesion: 0.11
Nodes (12): get_company(), get_request_status_service(), add_comment(), choose_factory_offer(), factory_offer(), get_status(), list_comments(), notices() (+4 more)

### Community 11 - "service/copy/copy.py"
Cohesion: 0.09
Nodes (6): Masker, CopyRefreshJobFactory, CopyRefreshJob, HealthDataGuard, CompanySourceRepository, CopyRepository

### Community 12 - "v1/github/vulnerability_case.py"
Cohesion: 0.13
Nodes (12): get_vulnerability_case_service(), case(), change(), close(), confirm(), create_case(), disclose(), history() (+4 more)

### Community 15 - "typing"
Cohesion: 0.17
Nodes (3): BaseRepository, JsonLinesRepository, VulnerabilityCaseRepository

### Community 16 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 17 - "storage/copy/exceptions/__init__.py"
Cohesion: 0.08
Nodes (5): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError

### Community 18 - "SEVulnerabilityCaseStorageError"
Cohesion: 0.08
Nodes (3): SEVulnerabilityCaseRecordUnreadableError, SEVulnerabilityCaseStorageError, SEVulnerabilityNoticeRecordUnreadableError

### Community 20 - "RunProblemHandler"
Cohesion: 0.10
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 21 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 23 - "service/spend/cost.py"
Cohesion: 0.10
Nodes (4): BaseService, ConfigurationService, ConfigurationRepository, EntityOperations

### Community 24 - "storage/request/status.py"
Cohesion: 0.10
Nodes (7): SERequestCommentRecordUnreadableError, SERequestNoticeRecordUnreadableError, SERequestOfferChoiceRecordUnreadableError, SERequestRatingRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError

### Community 27 - "company_votes"
Cohesion: 0.11
Nodes (4): cast(), company_votes(), public(), withdraw()

### Community 35 - "record_run"
Cohesion: 0.17
Nodes (7): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 37 - "service/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 39 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 41 - "v1/copy/copy.py"
Cohesion: 0.13
Nodes (3): mcp_config(), refresh(), status()

### Community 42 - "operation_problem.py"
Cohesion: 0.16
Nodes (7): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 43 - "service/request/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusNotShippedError, SERequestStatusOfferChoiceMadeError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestTriageError, SERequestTriageTransitionError

### Community 47 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 49 - "RequestVoteService"
Cohesion: 0.12
Nodes (3): PagedService, UserIssueService, RequestVoteService

### Community 50 - "HealthService"
Cohesion: 0.15
Nodes (3): get_health_service(), health(), HealthService

### Community 53 - "service/github/exceptions/__init__.py"
Cohesion: 0.21
Nodes (7): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 54 - ".create"
Cohesion: 0.15
Nodes (4): SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 55 - "SEJsonLinesFileError"
Cohesion: 0.16
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 56 - "storage/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestVoteRecordUnreadableError, SERequestVoteStorageError

### Community 57 - "problem.py"
Cohesion: 0.15
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 58 - "list_requests"
Cohesion: 0.15
Nodes (3): get_request(), list_requests(), submit()

### Community 60 - "get_user_ticket"
Cohesion: 0.16
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 65 - "storage/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 71 - "triage_targets"
Cohesion: 0.15
Nodes (13): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release (+5 more)

### Community 73 - "SEConfigurationInvalidError"
Cohesion: 0.23
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 74 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 76 - "app.yaml"
Cohesion: 0.18
Nodes (10): budgets, default_turn_limit, turn_limits, warning_thresholds_pct, quality, min_runs, store, audit_path (+2 more)

### Community 77 - "request_status"
Cohesion: 0.18
Nodes (11): request_status, comments_path, notice_catalog_path, notices_path, offer_choices_path, ratings_path, statuses_path, studied_label (+3 more)

### Community 78 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 100 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 101 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 102 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 107 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 108 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 111 - "vulnerability_cases"
Cohesion: 0.33
Nodes (6): vulnerability_cases, alert_before_h, alert_interval_s, cases_path, disclosure_delay_days, notices_path

### Community 117 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **141 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestStatusService` connect `RequestStatusService` to `AppFactory`, `.list`, `get_logger`, `RequestStatusRepository`, `get_company`, `._unsupported`, `.add_comment`, `.choose_factory_offer`, `RequestVoteService`, `._row`, `RequestRepository`, `service/request/status.py`, `service/github/vulnerability_case.py`, `RequestVoteRepository`?**
  _High betweenness centrality (0.111) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `get_request_status_service()`) actually correct?**
  _`RequestStatusService` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `VulnerabilityCaseService` be split into smaller, more focused modules?**
  _Cohesion score 0.05403348554033485 - nodes in this community are weakly interconnected._
- **Why does `VulnerabilityCaseService` connect `VulnerabilityCaseService` to `jobs/vulnerability_deadline_alert_job.py`, `AppFactory`, `.list`, `get_logger`, `VulnerabilityRepository`, `v1/github/vulnerability_case.py`, `._unsupported`, `typing`, `RequestVoteService`, `service/request/status.py`, `service/github/vulnerability_case.py`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `VulnerabilityCaseService` (e.g. with `AppFactory` and `get_vulnerability_case_service()`) actually correct?**
  _`VulnerabilityCaseService` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.05472636815920398 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `AppFactory`, `UserTicketRepository`, `.list`, `get_logger`, `VulnerabilityRepository`, `._item`, `._file_issues`, `.create_triage`, `._unsupported`, `service/request/request.py`, `RequestVoteService`, `RequestRepository`, `list_requests`, `IntakeSubmission`, `service/request/status.py`, `._updated`, `.__init__`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._