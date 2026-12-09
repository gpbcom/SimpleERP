# Graph Report - devops

## Corpus Check
- 174 files · ~64,921 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2601 nodes · 5248 edges · 198 communities (44 shown, 154 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 214 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- service/request/request.py
- UserTicketRepository
- VulnerabilityRepository
- BudgetRepository
- VulnerabilityCaseService
- service/copy/copy.py
- logging
- DevOpsAgentRepository
- PagedService
- get_logger
- AsyncRunnable
- RequestStatusRepository
- DevOpsAgentService
- get_company
- RequestVoteRepository
- assistant_mcp_server.py
- UserTicketService
- storage/platform/audit.py
- file
- typing
- service/github/vulnerability_case.py
- BaseRepository
- company_source.py
- AuditRepository
- app.py
- RequestRepository
- record_run
- v1/agent/devops_agent.py
- A2aAgent
- paged.py
- AssistantMcpServer
- jobs/vulnerability_deadline_alert_job.py
- ToolRunner
- run_problem.py
- VulnerabilityCaseRepository
- service/spend/budget.py
- UserIssueService
- ConfigurationRepository
- storage/request/exceptions/__init__.py
- codes
- v1/github/user/ticket/ticket.py
- case.py
- service/request/exceptions/__init__.py
- JsonLinesRepository
- run_admission
- service/agent/exceptions/__init__.py
- page
- problem.py
- CopyMcpServer
- refresh
- cast
- list_requests
- SECopyStorageUnreadableError
- RequestService
- KpiCalculator
- RequestVoteService
- SECostRequestUnknownError
- EvaluationSetBuilder
- triage_targets
- ProblemHandler
- SEConfigurationInvalidError
- .create
- RequestStatusService
- storage/platform/exceptions/__init__.py
- company_votes
- BudgetService
- app.yaml
- request_status
- texts
- .offer_factory
- statuses
- report
- SERequestIntakeRecordStorageError
- github
- intake
- tools
- list_user_features
- set_budget
- copies
- default
- operation_problem.py
- Clock
- vulnerability_cases
- list_audit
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

## Communities (198 total, 154 thin omitted)

### Community 0 - "service/request/request.py"
Cohesion: 0.06
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 3 - "BudgetRepository"
Cohesion: 0.06
Nodes (5): BudgetRepository, SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 5 - "service/copy/copy.py"
Cohesion: 0.09
Nodes (7): CopyService, Masker, CopyRefreshJobFactory, CopyRefreshJob, HealthDataGuard, CompanySourceRepository, CopyRepository

### Community 6 - "logging"
Cohesion: 0.08
Nodes (9): get_audit_service(), get_copy_service(), get_health_service(), get_quality_service(), get_request_service(), get_user_feature_service(), health(), UserFeatureService (+1 more)

### Community 9 - "get_logger"
Cohesion: 0.14
Nodes (13): get_logger(), get_vulnerability_case_service(), RoleGuard, case(), change(), close(), confirm(), create_case() (+5 more)

### Community 11 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 14 - "get_company"
Cohesion: 0.14
Nodes (10): get_company(), get_request_status_service(), add_comment(), choose_factory_offer(), factory_offer(), get_status(), list_comments(), offer_factory() (+2 more)

### Community 19 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 20 - "typing"
Cohesion: 0.14
Nodes (3): QualityService, BaseService, LogService

### Community 21 - "service/github/vulnerability_case.py"
Cohesion: 0.14
Nodes (8): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 23 - "company_source.py"
Cohesion: 0.10
Nodes (5): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError

### Community 25 - "app.py"
Cohesion: 0.10
Nodes (3): AppFactory, AppLifespan, ConfigurationService

### Community 27 - "record_run"
Cohesion: 0.13
Nodes (8): get_budget_service(), get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 28 - "v1/agent/devops_agent.py"
Cohesion: 0.14
Nodes (5): SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 30 - "paged.py"
Cohesion: 0.17
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 34 - "run_problem.py"
Cohesion: 0.14
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 40 - "storage/request/exceptions/__init__.py"
Cohesion: 0.15
Nodes (9): SERequestCommentRecordUnreadableError, SERequestNoticeRecordUnreadableError, SERequestOfferChoiceRecordUnreadableError, SERequestRatingRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError, SERequestVoteRecordUnreadableError (+1 more)

### Community 41 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 42 - "v1/github/user/ticket/ticket.py"
Cohesion: 0.13
Nodes (4): get_user_ticket_service(), get_draft(), get_user_ticket(), list_user_tickets()

### Community 43 - "case.py"
Cohesion: 0.14
Nodes (3): SEVulnerabilityCaseRecordUnreadableError, SEVulnerabilityCaseStorageError, SEVulnerabilityNoticeRecordUnreadableError

### Community 45 - "service/request/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusNotShippedError, SERequestStatusOfferChoiceMadeError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestTriageError, SERequestTriageTransitionError

### Community 48 - "JsonLinesRepository"
Cohesion: 0.17
Nodes (4): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError, JsonLinesRepository

### Community 49 - "run_admission"
Cohesion: 0.17
Nodes (3): budget(), notices(), run_admission()

### Community 50 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 53 - "problem.py"
Cohesion: 0.14
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 56 - "refresh"
Cohesion: 0.16
Nodes (3): mcp_config(), refresh(), status()

### Community 57 - "cast"
Cohesion: 0.15
Nodes (3): get_request_vote_service(), cast(), withdraw()

### Community 58 - "list_requests"
Cohesion: 0.15
Nodes (3): get_request(), list_requests(), submit()

### Community 65 - "SECostRequestUnknownError"
Cohesion: 0.21
Nodes (5): SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 69 - "triage_targets"
Cohesion: 0.15
Nodes (13): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release (+5 more)

### Community 71 - "SEConfigurationInvalidError"
Cohesion: 0.23
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 72 - ".create"
Cohesion: 0.21
Nodes (4): SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 76 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 80 - "app.yaml"
Cohesion: 0.18
Nodes (10): budgets, default_turn_limit, turn_limits, warning_thresholds_pct, quality, min_runs, store, audit_path (+2 more)

### Community 81 - "request_status"
Cohesion: 0.18
Nodes (11): request_status, comments_path, notice_catalog_path, notices_path, offer_choices_path, ratings_path, statuses_path, studied_label (+3 more)

### Community 82 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 98 - "SERequestIntakeRecordStorageError"
Cohesion: 0.27
Nodes (4): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError

### Community 105 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 106 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 107 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 115 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 116 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 120 - "vulnerability_cases"
Cohesion: 0.33
Nodes (6): vulnerability_cases, alert_before_h, alert_interval_s, cases_path, disclosure_delay_days, notices_path

### Community 133 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **154 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestStatusService` connect `RequestStatusService` to `.__init__`, `logging`, `PagedService`, `.rate`, `._unsupported`, `RequestStatusRepository`, `get_company`, `RequestVoteRepository`, `app.py`, `RequestRepository`, `service/request/status.py`, `RequestStatus`, `RequestVoteService`, `._owned`, `.offer_factory`, `.choose_factory_offer`, `statuses`, `._item`, `service/request/vote.py`, `Clock`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `get_request_status_service()`) actually correct?**
  _`RequestStatusService` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `service/request/request.py` be split into smaller, more focused modules?**
  _Cohesion score 0.055288461538461536 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `service/request/request.py`, `UserTicketRepository`, `VulnerabilityRepository`, `RequestRepository`, `.__init__`, `logging`, `PagedService`, `._unsupported`, `._file_issues`, `._item`, `.create_triage`, `Clock`, `app.py`, `list_requests`, `IntakeSubmission`, `._updated`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `VulnerabilityCaseService` (e.g. with `AppFactory` and `get_vulnerability_case_service()`) actually correct?**
  _`VulnerabilityCaseService` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.061343204653622425 - nodes in this community are weakly interconnected._
- **Why does `AppFactory` connect `app.py` to `VulnerabilityCaseService`, `service/copy/copy.py`, `logging`, `AsyncRunnable`, `DevOpsAgentService`, `UserTicketService`, `storage/platform/audit.py`, `typing`, `A2aAgent`, `AssistantMcpServer`, `jobs/vulnerability_deadline_alert_job.py`, `ToolRunner`, `run_problem.py`, `service/spend/budget.py`, `CopyMcpServer`, `RequestService`, `RequestVoteService`, `RequestStatusService`, `BudgetService`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._