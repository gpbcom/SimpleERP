# Graph Report - devops

## Corpus Check
- 174 files · ~64,360 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2625 nodes · 5251 edges · 193 communities (43 shown, 150 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 214 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- VulnerabilityCaseService
- UserTicketRepository
- service/request/request.py
- BudgetRepository
- DevOpsAgentRepository
- AuditRepository
- typing
- VulnerabilityRepository
- v1/github/vulnerability_case.py
- get_logger
- service/copy/copy.py
- app.py
- PagedService
- get_company
- CopyMcpServer
- file
- CopyService
- RequestRepository
- ConfigurationRepository
- ._load
- service/request/exceptions/__init__.py
- storage/request/exceptions/__init__.py
- set_budget
- company_votes
- service/agent/quality.py
- UserTicketService
- paged.py
- service/spend/cost.py
- AssistantMcpServer
- RunProblemHandler
- record_run
- storage/copy/exceptions/__init__.py
- ProblemHandler
- SECopyStorageUnreadableError
- MountedApp
- UserIssueService
- RequestVoteRepository
- codes
- A2aAgent
- ToolRunner
- JsonLinesRepository
- VulnerabilityCaseRepository
- service/github/exceptions/__init__.py
- page
- AsyncRunnable
- AuditService
- Runnable
- refresh
- list_requests
- get_user_ticket
- SERequestStatusError
- RequestService
- RequestStatusRepository
- KpiCalculator
- RequestVoteService
- Clock
- EvaluationSetBuilder
- triage_targets
- copy_mcp_server.py
- case.py
- service/agent/exceptions/__init__.py
- app.yaml
- request_status
- texts
- statuses
- jobs/vulnerability_deadline_alert_job.py
- RequestStatusService
- github
- intake
- tools
- copies
- default
- vulnerability_cases
- SEDevOpsAgentRunDuplicateError
- SERequestScreenshotUnreadableError
- SERequestVoteRecordUnreadableError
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

## Communities (193 total, 150 thin omitted)

### Community 2 - "service/request/request.py"
Cohesion: 0.05
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 3 - "BudgetRepository"
Cohesion: 0.05
Nodes (5): BudgetRepository, SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 4 - "DevOpsAgentRepository"
Cohesion: 0.05
Nodes (6): DevOpsAgentRepository, SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 5 - "AuditRepository"
Cohesion: 0.05
Nodes (5): AuditRepository, SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 8 - "v1/github/vulnerability_case.py"
Cohesion: 0.09
Nodes (12): get_vulnerability_case_service(), RoleGuard, case(), change(), close(), confirm(), create_case(), disclose() (+4 more)

### Community 9 - "get_logger"
Cohesion: 0.08
Nodes (12): get_budget_service(), get_copy_service(), get_cost_service(), get_devops_agent_service(), get_logger(), get_request_service(), get_request_status_service(), get_request_vote_service() (+4 more)

### Community 10 - "service/copy/copy.py"
Cohesion: 0.11
Nodes (7): Masker, CopyRefreshJobFactory, CopyRefreshJob, HealthDataGuard, BaseRepository, CompanySourceRepository, CopyRepository

### Community 11 - "app.py"
Cohesion: 0.07
Nodes (10): AppFactory, get_health_service(), health(), BaseService, VulnerabilityDeadlineAlertJobFactory, ConfigurationService, HealthService, LogService (+2 more)

### Community 14 - "get_company"
Cohesion: 0.12
Nodes (9): get_company(), add_comment(), choose_factory_offer(), factory_offer(), get_status(), list_comments(), offer_factory(), rate() (+1 more)

### Community 16 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 21 - "._load"
Cohesion: 0.10
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 22 - "service/request/exceptions/__init__.py"
Cohesion: 0.11
Nodes (9): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError, SERequestTriageError, SERequestTriageTransitionError, SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError (+1 more)

### Community 23 - "storage/request/exceptions/__init__.py"
Cohesion: 0.13
Nodes (11): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestCommentRecordUnreadableError, SERequestNoticeRecordUnreadableError, SERequestOfferChoiceRecordUnreadableError, SERequestRatingRecordUnreadableError (+3 more)

### Community 25 - "set_budget"
Cohesion: 0.13
Nodes (4): budget(), notices(), run_admission(), set_budget()

### Community 26 - "company_votes"
Cohesion: 0.12
Nodes (4): cast(), company_votes(), public(), withdraw()

### Community 27 - "service/agent/quality.py"
Cohesion: 0.10
Nodes (3): get_quality_service(), report(), QualityService

### Community 29 - "paged.py"
Cohesion: 0.17
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 30 - "service/spend/cost.py"
Cohesion: 0.13
Nodes (5): SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 32 - "RunProblemHandler"
Cohesion: 0.13
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 33 - "record_run"
Cohesion: 0.14
Nodes (6): authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 34 - "storage/copy/exceptions/__init__.py"
Cohesion: 0.11
Nodes (5): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError

### Community 35 - "ProblemHandler"
Cohesion: 0.12
Nodes (3): OperationProblemHandler, ProblemHandler, ReadProblemHandler

### Community 42 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 47 - "JsonLinesRepository"
Cohesion: 0.17
Nodes (4): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError, JsonLinesRepository

### Community 50 - "service/github/exceptions/__init__.py"
Cohesion: 0.19
Nodes (8): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 56 - "AuditService"
Cohesion: 0.17
Nodes (4): get_audit_service(), list_audit(), AuditingService, AuditService

### Community 58 - "refresh"
Cohesion: 0.16
Nodes (3): mcp_config(), refresh(), status()

### Community 60 - "list_requests"
Cohesion: 0.15
Nodes (3): get_request(), list_requests(), submit()

### Community 62 - "get_user_ticket"
Cohesion: 0.16
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 63 - "SERequestStatusError"
Cohesion: 0.17
Nodes (7): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusNotShippedError, SERequestStatusOfferChoiceMadeError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError

### Community 73 - "triage_targets"
Cohesion: 0.15
Nodes (13): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release (+5 more)

### Community 75 - "case.py"
Cohesion: 0.24
Nodes (3): SEVulnerabilityCaseRecordUnreadableError, SEVulnerabilityCaseStorageError, SEVulnerabilityNoticeRecordUnreadableError

### Community 76 - "service/agent/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEQualityError, SEQualityInvalidPeriodError

### Community 81 - "app.yaml"
Cohesion: 0.18
Nodes (10): budgets, default_turn_limit, turn_limits, warning_thresholds_pct, quality, min_runs, store, audit_path (+2 more)

### Community 82 - "request_status"
Cohesion: 0.18
Nodes (11): request_status, comments_path, notice_catalog_path, notices_path, offer_choices_path, ratings_path, statuses_path, studied_label (+3 more)

### Community 83 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 104 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 105 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 106 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 109 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 110 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 112 - "vulnerability_cases"
Cohesion: 0.33
Nodes (6): vulnerability_cases, alert_before_h, alert_interval_s, cases_path, disclosure_delay_days, notices_path

### Community 126 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **150 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestStatusService` connect `RequestStatusService` to `get_logger`, `app.py`, `PagedService`, `._unsupported`, `get_company`, `RequestRepository`, `service/request/status.py`, `RequestVoteRepository`, `RequestStatus`, `.offer_factory`, `RequestStatusRepository`, `._owned`, `RequestVoteService`, `Clock`, `service/request/vote.py`, `.choose_factory_offer`, `statuses`, `.add_comment`, `._row`, `.__init__`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `get_request_status_service()`) actually correct?**
  _`RequestStatusService` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `VulnerabilityCaseService` be split into smaller, more focused modules?**
  _Cohesion score 0.05403348554033485 - nodes in this community are weakly interconnected._
- **Why does `BaseRepository` connect `service/copy/copy.py` to `UserTicketRepository`, `.read`, `service/request/request.py`, `DevOpsAgentRepository`, `AuditRepository`, `typing`, `VulnerabilityRepository`, `service/request/status.py`, `RequestStatusRepository`, `RequestVoteRepository`, `case.py`, `BudgetRepository`, `service/request/vote.py`, `JsonLinesRepository`, `VulnerabilityCaseRepository`, `RequestRepository`, `ConfigurationRepository`, `service/github/user/ticket/ticket.py`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `VulnerabilityCaseService` (e.g. with `AppFactory` and `get_vulnerability_case_service()`) actually correct?**
  _`VulnerabilityCaseService` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.061343204653622425 - nodes in this community are weakly interconnected._
- **Why does `RequestStatusRepository` connect `RequestStatusRepository` to `RequestStatusService`, `._all_comments`, `service/request/status.py`, `Clock`, `._all_offer_choices`, `._all_ratings`, `service/copy/copy.py`, `.__init__`, `JsonLinesRepository`, `RequestNotice`, `RequestStatus`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._