# Graph Report - devops

## Corpus Check
- 142 files · ~44,021 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1884 nodes · 3535 edges · 161 communities (31 shown, 130 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UserTicketRepository
- DevOpsAgentRepository
- VulnerabilityRepository
- UserTicketService
- RequestRepository
- service/copy/copy.py
- AsyncRunnable
- UserFeatureService
- run_problem.py
- app.py
- DevOpsAgentService
- file
- storage/github/user/ticket/ticket.py
- .read_notice
- CopyMcpServer
- devops_agent/devops_agent.py
- get_logger
- AppFactory
- storage/copy/exceptions/__init__.py
- SECopyStorageUnreadableError
- service/agent/devops_agent.py
- service/exceptions/__init__.py
- RequestService
- LogService
- typing
- codes
- BudgetRepository
- logging
- operation_problem.py
- JsonLinesRepository
- AuditRepository
- KpiCalculator
- service/agent/exceptions/__init__.py
- list_requests
- ProblemHandler
- get_user_ticket
- service/request/exceptions/__init__.py
- BudgetService
- CopiesRouter
- EvaluationSetBuilder
- storage/platform/exceptions/__init__.py
- lifespan.py
- QualityService
- triage_targets
- github
- intake
- app.yaml
- copies
- default
- CostService
- list_audit
- health
- SERequestScreenshotUnreadableError
- budgets
- high
- low
- sanitiser-patterns.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestService` - 58 edges
2. `UserTicketService` - 37 edges
3. `UserTicketRepository` - 35 edges
4. `DevOpsAgentService` - 33 edges
5. `get_logger()` - 32 edges
6. `BudgetService` - 31 edges
7. `UserFeatureService` - 29 edges
8. `CopyService` - 28 edges
9. `DevOpsAgentRepository` - 28 edges
10. `AppFactory` - 26 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `CopyMcpServer`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/copy_mcp_server/copy_mcp_server.py
- `AppFactory` --uses--> `RunProblemHandler`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/exception_handlers/run_problem.py
- `AppFactory` --uses--> `AppLifespan`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/lifespan.py
- `AppFactory` --uses--> `CopiesRouter`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/v1/copy/copy.py
- `AppFactory` --uses--> `QualityRouter`  [INFERRED]
  src/erp_devops/api/app.py → src/erp_devops/api/v1/quality/quality.py

## Import Cycles
- None detected.

## Communities (161 total, 130 thin omitted)

### Community 1 - "DevOpsAgentRepository"
Cohesion: 0.06
Nodes (6): DevOpsAgentRepository, SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 4 - "RequestRepository"
Cohesion: 0.06
Nodes (5): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, RequestRepository

### Community 5 - "service/copy/copy.py"
Cohesion: 0.09
Nodes (7): CopyService, Masker, CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, CompanySourceRepository, CopyRepository

### Community 6 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 8 - "run_problem.py"
Cohesion: 0.09
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 9 - "app.py"
Cohesion: 0.09
Nodes (8): BaseService, ConfigurationService, SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError, HealthService, ConfigurationRepository

### Community 12 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 13 - "storage/github/user/ticket/ticket.py"
Cohesion: 0.11
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 14 - ".read_notice"
Cohesion: 0.10
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 16 - "devops_agent/devops_agent.py"
Cohesion: 0.17
Nodes (7): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 17 - "get_logger"
Cohesion: 0.13
Nodes (7): get_audit_service(), get_budget_service(), get_health_service(), get_logger(), get_user_feature_service(), get_user_ticket_service(), list_user_features()

### Community 18 - "AppFactory"
Cohesion: 0.10
Nodes (3): AppFactory, BudgetsRouter, CostsRouter

### Community 19 - "storage/copy/exceptions/__init__.py"
Cohesion: 0.12
Nodes (5): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError

### Community 22 - "service/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 26 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 34 - "operation_problem.py"
Cohesion: 0.17
Nodes (7): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 35 - "JsonLinesRepository"
Cohesion: 0.17
Nodes (4): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError, JsonLinesRepository

### Community 39 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 40 - "list_requests"
Cohesion: 0.14
Nodes (4): get_request_service(), get_request(), list_requests(), submit()

### Community 44 - "get_user_ticket"
Cohesion: 0.16
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 47 - "service/request/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError, SERequestTriageError, SERequestTriageTransitionError

### Community 54 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 73 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 78 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 79 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 81 - "app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 82 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 83 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 94 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 95 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 96 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **130 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestService` connect `RequestService` to `UserTicketRepository`, `VulnerabilityRepository`, `RequestRepository`, `service/request/request.py`, `.create`, `.delete`, `list_requests`, `app.py`, `._target_for`, `IntakeSubmission`, `._file_issues`, `.__init__`, `get_logger`, `AppFactory`, `._file_advisory`, `._updated`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.06954887218045112 - nodes in this community are weakly interconnected._
- **Why does `BaseRepository` connect `typing` to `UserTicketRepository`, `DevOpsAgentRepository`, `VulnerabilityRepository`, `.read`, `JsonLinesRepository`, `service/copy/copy.py`, `AuditRepository`, `RequestRepository`, `app.py`, `storage/github/user/ticket/ticket.py`, `agent/quality.py`, `service/spend/budget.py`, `service/agent/devops_agent.py`, `BudgetRepository`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `UserTicketService` (e.g. with `AppFactory` and `get_user_ticket_service()`) actually correct?**
  _`UserTicketService` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `DevOpsAgentRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.0602322206095791 - nodes in this community are weakly interconnected._
- **Why does `UserTicketRepository` connect `UserTicketRepository` to `UserTicketService`, `RequestRepository`, `service/request/request.py`, `UserFeatureService`, `._unsupported`, `.__init__`, `storage/github/user/ticket/ticket.py`, `RequestService`, `typing`, `service/github/user/ticket/ticket.py`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._