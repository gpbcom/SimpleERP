# Graph Report - devops

## Corpus Check
- 157 files · ~51,326 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2189 nodes · 4185 edges · 165 communities (41 shown, 124 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 161 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UserTicketRepository
- BudgetRepository
- UserTicketService
- service/request/request.py
- DevOpsAgentService
- DevOpsAgentRepository
- CopyRepository
- AuditRepository
- AppFactory
- service/copy/copy.py
- AsyncRunnable
- RequestStatusRepository
- service/request/vote.py
- app.py
- VulnerabilityRepository
- RunProblemHandler
- service/github/user/ticket/ticket.py
- pydantic
- PagedService
- file
- devops_agent/devops_agent.py
- service/spend/budget.py
- RequestStatusService
- storage/request/exceptions/__init__.py
- Masker
- get_logger
- paged.py
- CostService
- company_source.py
- RequestVoteRepository
- dependencies.py
- codes
- CopyService
- run_problem.py
- operation_problem.py
- ProblemHandler
- ConfigurationRepository
- JsonLinesRepository
- storage/agent/devops_agent.py
- problem.py
- KpiCalculator
- BudgetService
- list_requests
- get_user_ticket
- RequestService
- service/request/exceptions/__init__.py
- service/platform/configuration.py
- .offer_factory
- Clock
- EvaluationSetBuilder
- v1/copy/copy.py
- ConfigurationService
- storage/platform/exceptions/__init__.py
- texts
- triage_targets
- github
- intake
- request_status
- CostsRouter
- app.yaml
- copies
- default
- SERequestScreenshotUnreadableError
- budgets
- high
- normal
- sanitiser-patterns.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestService` - 52 edges
2. `RequestStatusService` - 41 edges
3. `UserTicketRepository` - 37 edges
4. `get_logger()` - 33 edges
5. `DevOpsAgentService` - 33 edges
6. `BudgetService` - 31 edges
7. `AppFactory` - 30 edges
8. `RequestRepository` - 29 edges
9. `CopyService` - 28 edges
10. `DevOpsAgentRepository` - 28 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `RunProblemHandler`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/exception_handlers/run_problem.py
- `AppFactory` --uses--> `BudgetsRouter`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/v1/budget/budget.py
- `AppFactory` --uses--> `CopiesRouter`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/v1/copy/copy.py
- `AppFactory` --uses--> `CostsRouter`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/v1/cost/cost.py
- `AppFactory` --uses--> `QualityRouter`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/v1/quality/quality.py

## Import Cycles
- None detected.

## Communities (165 total, 124 thin omitted)

### Community 1 - "BudgetRepository"
Cohesion: 0.06
Nodes (5): BudgetRepository, SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 3 - "service/request/request.py"
Cohesion: 0.07
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 6 - "CopyRepository"
Cohesion: 0.07
Nodes (3): CopyRepository, SECopyStorageError, SECopyStorageUnreadableError

### Community 9 - "AppFactory"
Cohesion: 0.06
Nodes (5): AppFactory, CopyMcpServer, AppLifespan, QualityService, RequestVoteService

### Community 10 - "service/copy/copy.py"
Cohesion: 0.10
Nodes (4): CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, CompanySourceRepository

### Community 11 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 14 - "app.py"
Cohesion: 0.13
Nodes (3): BaseService, HealthService, LogService

### Community 16 - "RunProblemHandler"
Cohesion: 0.10
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 17 - "service/github/user/ticket/ticket.py"
Cohesion: 0.12
Nodes (3): UserIssueService, UserFeatureService, RequestRepository

### Community 18 - "pydantic"
Cohesion: 0.14
Nodes (5): RoleGuard, QualityRouter, RequestStatusRouter, RequestVoteRouter, ResourceRouter

### Community 20 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 21 - "devops_agent/devops_agent.py"
Cohesion: 0.15
Nodes (7): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 22 - "service/spend/budget.py"
Cohesion: 0.11
Nodes (5): SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 24 - "storage/request/exceptions/__init__.py"
Cohesion: 0.12
Nodes (10): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError (+2 more)

### Community 27 - "get_logger"
Cohesion: 0.10
Nodes (7): get_budget_service(), get_company(), get_health_service(), get_logger(), get_user_feature_service(), health(), list_user_features()

### Community 28 - "paged.py"
Cohesion: 0.17
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 30 - "company_source.py"
Cohesion: 0.12
Nodes (5): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError

### Community 33 - "dependencies.py"
Cohesion: 0.14
Nodes (4): get_audit_service(), list_audit(), AuditingService, AuditService

### Community 35 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 38 - "run_problem.py"
Cohesion: 0.12
Nodes (4): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError

### Community 39 - "operation_problem.py"
Cohesion: 0.14
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 40 - "ProblemHandler"
Cohesion: 0.14
Nodes (3): OperationProblemHandler, ProblemHandler, ReadProblemHandler

### Community 42 - "JsonLinesRepository"
Cohesion: 0.17
Nodes (4): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError, JsonLinesRepository

### Community 44 - "storage/agent/devops_agent.py"
Cohesion: 0.17
Nodes (5): SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 45 - "problem.py"
Cohesion: 0.12
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 49 - "list_requests"
Cohesion: 0.14
Nodes (4): get_request_service(), get_request(), list_requests(), submit()

### Community 50 - "get_user_ticket"
Cohesion: 0.15
Nodes (4): get_user_ticket_service(), get_draft(), get_user_ticket(), list_user_tickets()

### Community 54 - "service/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SERequestTriageError, SERequestTriageTransitionError, SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 58 - "service/platform/configuration.py"
Cohesion: 0.20
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 68 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 70 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 83 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 85 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 86 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 87 - "request_status"
Cohesion: 0.25
Nodes (8): request_status, notice_catalog_path, notices_path, statuses_path, studied_label, vote_threshold, votes_path, webhooks_path

### Community 92 - "app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 93 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 94 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 103 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 104 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 105 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

## Knowledge Gaps
- **124 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestService` connect `RequestService` to `UserTicketRepository`, `dependencies.py`, `service/request/request.py`, `._unsupported`, `AppFactory`, `app.py`, `.create`, `VulnerabilityRepository`, `list_requests`, `service/github/user/ticket/ticket.py`, `PagedService`, `.__init__`, `IntakeSubmission`, `._file_issues`, `._updated`, `Clock`, `.create_triage`?**
  _High betweenness centrality (0.092) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.06954887218045112 - nodes in this community are weakly interconnected._
- **Why does `BaseRepository` connect `service/request/vote.py` to `UserTicketRepository`, `BudgetRepository`, `service/request/request.py`, `DevOpsAgentRepository`, `CopyRepository`, `AuditRepository`, `ConfigurationRepository`, `JsonLinesRepository`, `service/copy/copy.py`, `storage/agent/devops_agent.py`, `service/request/status.py`, `RequestStatusRepository`, `VulnerabilityRepository`, `service/github/user/ticket/ticket.py`, `.read`, `company_source.py`, `RequestVoteRepository`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `RequestStatusRouter`) actually correct?**
  _`RequestStatusService` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `BudgetRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.06033182503770739 - nodes in this community are weakly interconnected._
- **Why does `AppFactory` connect `AppFactory` to `._load`, `dependencies.py`, `UserTicketService`, `ConfigurationService`, `DevOpsAgentService`, `CopyService`, `app.py`, `RunProblemHandler`, `BudgetService`, `pydantic`, `service/github/user/ticket/ticket.py`, `RequestService`, `RequestStatusService`, `CostsRouter`, `CostService`, `v1/copy/copy.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._