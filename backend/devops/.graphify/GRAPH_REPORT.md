# Graph Report - devops

## Corpus Check
- 157 files · ~51,048 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2183 nodes · 4174 edges · 183 communities (37 shown, 146 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 161 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UserTicketRepository
- typing
- app.py
- dependencies.py
- AuditRepository
- DevOpsAgentRepository
- BudgetRepository
- service/copy/copy.py
- VulnerabilityRepository
- storage/copy/copy.py
- file
- storage/github/user/ticket/ticket.py
- RequestRepository
- DevOpsAgentService
- CostService
- ConfigurationRepository
- paged.py
- BaseService
- codes
- service/request/vote.py
- operation_problem.py
- AsyncRunnable
- RequestStatusRepository
- ConfigurationService
- CopyMcpServer
- RequestStatusService
- ProblemHandler
- service/github/user/ticket/ticket.py
- KpiCalculator
- CopiesRouter
- RequestService
- Clock
- SEJsonLinesFileUnreadableError
- storage/request/exceptions/__init__.py
- problem.py
- list_requests
- Runnable
- RunProblemHandler
- BudgetService
- EvaluationSetBuilder
- service/agent/exceptions/__init__.py
- SEConfigurationInvalidError
- service/request/exceptions/__init__.py
- PagedService
- SERequestStatusError
- texts
- SERequestVoteDuplicateError
- SERequestStatusStorageError
- triage_targets
- github
- intake
- request_status
- list_user_features
- app.yaml
- copies
- default
- SEDevOpsAgentRunDuplicateError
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
- `AppFactory` --uses--> `CopyMcpServer`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/copy_mcp_server/copy_mcp_server.py
- `AppFactory` --uses--> `RunProblemHandler`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/exception_handlers/run_problem.py
- `AppFactory` --uses--> `AppLifespan`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/lifespan.py
- `AppFactory` --uses--> `CopiesRouter`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/v1/copy/copy.py
- `AppFactory` --uses--> `DevOpsAgentService`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/service/agent/devops_agent.py

## Import Cycles
- None detected.

## Communities (183 total, 146 thin omitted)

### Community 1 - "typing"
Cohesion: 0.10
Nodes (4): AuditingService, BaseRepository, JsonLinesRepository, EntityOperations

### Community 2 - "app.py"
Cohesion: 0.07
Nodes (10): AppFactory, RoleGuard, BudgetsRouter, CostsRouter, QualityRouter, RequestStatusRouter, RequestVoteRouter, ResourceRouter (+2 more)

### Community 3 - "dependencies.py"
Cohesion: 0.07
Nodes (15): get_audit_service(), get_budget_service(), get_company(), get_devops_agent_service(), get_logger(), get_request_service(), get_user_feature_service(), get_user_ticket_service() (+7 more)

### Community 4 - "AuditRepository"
Cohesion: 0.05
Nodes (5): AuditRepository, SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 5 - "DevOpsAgentRepository"
Cohesion: 0.06
Nodes (6): DevOpsAgentRepository, SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 6 - "BudgetRepository"
Cohesion: 0.06
Nodes (5): BudgetRepository, SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 7 - "service/copy/copy.py"
Cohesion: 0.08
Nodes (7): CopyService, Masker, CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, CompanySourceRepository, CopyRepository

### Community 9 - "storage/copy/copy.py"
Cohesion: 0.08
Nodes (7): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError, SECopyStorageError, SECopyStorageUnreadableError

### Community 11 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 13 - "storage/github/user/ticket/ticket.py"
Cohesion: 0.11
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 15 - "DevOpsAgentService"
Cohesion: 0.16
Nodes (7): authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run(), DevOpsAgentService

### Community 18 - "paged.py"
Cohesion: 0.17
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 19 - "BaseService"
Cohesion: 0.11
Nodes (4): get_health_service(), health(), BaseService, HealthService

### Community 21 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 23 - "operation_problem.py"
Cohesion: 0.15
Nodes (7): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 44 - "SEJsonLinesFileUnreadableError"
Cohesion: 0.16
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 45 - "storage/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestVoteRecordUnreadableError, SERequestVoteStorageError

### Community 47 - "problem.py"
Cohesion: 0.15
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 48 - "list_requests"
Cohesion: 0.15
Nodes (3): get_request(), list_requests(), submit()

### Community 53 - "RunProblemHandler"
Cohesion: 0.25
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 57 - "service/agent/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEQualityError, SEQualityInvalidPeriodError

### Community 59 - "SEConfigurationInvalidError"
Cohesion: 0.23
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 60 - "service/request/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestTriageError, SERequestTriageTransitionError

### Community 64 - "SERequestStatusError"
Cohesion: 0.23
Nodes (5): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError

### Community 66 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 81 - "SERequestVoteDuplicateError"
Cohesion: 0.27
Nodes (4): SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 84 - "SERequestStatusStorageError"
Cohesion: 0.27
Nodes (4): SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError

### Community 86 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 92 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 93 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 94 - "request_status"
Cohesion: 0.25
Nodes (8): request_status, notice_catalog_path, notices_path, statuses_path, studied_label, vote_threshold, votes_path, webhooks_path

### Community 99 - "app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 100 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 101 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 115 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 116 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 117 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

## Knowledge Gaps
- **146 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestService` connect `RequestService` to `UserTicketRepository`, `app.py`, `dependencies.py`, `.create_triage`, `VulnerabilityRepository`, `._unsupported`, `Clock`, `RequestRepository`, `list_requests`, `IntakeSubmission`, `._file_issues`, `._updated`, `.create`, `.list`, `.__init__`, `service/request/request.py`, `PagedService`?**
  _High betweenness centrality (0.092) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.05472636815920398 - nodes in this community are weakly interconnected._
- **Why does `BaseRepository` connect `typing` to `UserTicketRepository`, `service/github/user/ticket/ticket.py`, `AuditRepository`, `DevOpsAgentRepository`, `RequestStatusRepository`, `service/copy/copy.py`, `VulnerabilityRepository`, `storage/copy/copy.py`, `BudgetRepository`, `storage/github/user/ticket/ticket.py`, `RequestRepository`, `ConfigurationRepository`, `service/request/vote.py`, `.read`, `service/request/status.py`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `RequestStatusRouter`) actually correct?**
  _`RequestStatusService` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.10042347247428918 - nodes in this community are weakly interconnected._
- **Why does `AppFactory` connect `app.py` to `RequestStatusService`, `dependencies.py`, `CopiesRouter`, `service/copy/copy.py`, `RequestService`, `DevOpsAgentService`, `CostService`, `BaseService`, `RunProblemHandler`, `service/request/vote.py`, `BudgetService`, `ConfigurationService`, `CopyMcpServer`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._