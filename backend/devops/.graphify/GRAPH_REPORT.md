# Graph Report - devops

## Corpus Check
- 154 files · ~44,030 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1895 nodes · 3535 edges · 154 communities (32 shown, 122 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UserTicketRepository
- UserTicketService
- RequestRepository
- problem_handler.py
- UserFeatureService
- run_problem_handler.py
- DevOpsAgentRepository
- BudgetRepository
- typing
- CopyRepository
- BaseService
- get_logger
- file
- DevOpsAgentService
- app_factory.py
- AsyncRunnable
- VulnerabilityRepository
- storage/user_ticket/user_ticket.py
- Masker
- AppFactory
- CostService
- ConfigurationRepository
- AuditRepository
- CopyMcpServer
- BaseRepository
- service/devops_agent/devops_agent.py
- service/exceptions/__init__.py
- RequestService
- codes
- service/bases/base.py
- copy_mcp_server.py
- KpiCalculator
- CopyRefreshJobFactory
- CopyService
- BudgetService
- SECompanySourceUnreadableError
- AuditService
- .build
- cost.py
- service/configuration/configuration.py
- QualityService
- get_user_ticket
- CompanySourceRepository
- quality.py
- service/devops_agent/exceptions/__init__.py
- storage/budget/exceptions/__init__.py
- SECopyStorageUnreadableError
- operation_problem_handler.py
- triage_targets
- github
- intake
- app.yaml
- copies
- default
- SELoggingConfigInvalidError
- SEQualityInvalidPeriodError
- SEAuditRecordUnreadableError
- list_audit
- budgets
- high
- low
- sanitiser_patterns.yaml
- security_terms.yaml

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
- `AppFactory` --uses--> `AppLifespan`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/app_lifespan.py
- `AppFactory` --uses--> `CopyMcpServer`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/copy_mcp_server/copy_mcp_server.py
- `AppFactory` --uses--> `RunProblemHandler`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/exception_handlers/run_problem_handler.py
- `AppFactory` --uses--> `BudgetsRouter`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/v1/budget/budgets_router.py
- `AppFactory` --uses--> `CopiesRouter`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/v1/copy/copy_router.py

## Import Cycles
- None detected.

## Communities (154 total, 122 thin omitted)

### Community 2 - "RequestRepository"
Cohesion: 0.06
Nodes (5): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, RequestRepository

### Community 3 - "problem_handler.py"
Cohesion: 0.06
Nodes (9): ProblemHandler, ReadProblemHandler, SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError, SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestTriageError (+1 more)

### Community 4 - "UserFeatureService"
Cohesion: 0.06
Nodes (3): get_user_feature_service(), list_user_features(), UserFeatureService

### Community 5 - "run_problem_handler.py"
Cohesion: 0.07
Nodes (8): OperationProblemHandler, RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError, CopyRefreshJob

### Community 11 - "BaseService"
Cohesion: 0.07
Nodes (3): health(), BaseService, HealthService

### Community 12 - "get_logger"
Cohesion: 0.10
Nodes (9): get_audit_service(), get_budget_service(), get_health_service(), get_logger(), get_request_service(), get_user_ticket_service(), get_request(), list_requests() (+1 more)

### Community 13 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 14 - "DevOpsAgentService"
Cohesion: 0.16
Nodes (8): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run(), DevOpsAgentService

### Community 15 - "app_factory.py"
Cohesion: 0.14
Nodes (5): RoleGuard, BudgetsRouter, CostsRouter, QualityRouter, ResourceRouter

### Community 16 - "AsyncRunnable"
Cohesion: 0.10
Nodes (3): AsyncRunnable, BaseRunnable, Runnable

### Community 18 - "storage/user_ticket/user_ticket.py"
Cohesion: 0.13
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 21 - "AppFactory"
Cohesion: 0.11
Nodes (3): AppFactory, ConfigurationService, LogService

### Community 26 - "BaseRepository"
Cohesion: 0.14
Nodes (5): BaseRepository, SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError, JsonLinesRepository

### Community 27 - "service/devops_agent/devops_agent.py"
Cohesion: 0.14
Nodes (5): SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 29 - "service/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 31 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 41 - "SECompanySourceUnreadableError"
Cohesion: 0.16
Nodes (3): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError

### Community 46 - "cost.py"
Cohesion: 0.18
Nodes (3): SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 47 - "service/configuration/configuration.py"
Cohesion: 0.19
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 51 - "get_user_ticket"
Cohesion: 0.16
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 57 - "service/devops_agent/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError

### Community 58 - "storage/budget/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 59 - "SECopyStorageUnreadableError"
Cohesion: 0.23
Nodes (4): SECopyReadStorageError, SECopyReadUnreadableError, SECopyStorageError, SECopyStorageUnreadableError

### Community 71 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 75 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 76 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 77 - "app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 78 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 79 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 88 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 89 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 90 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **122 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `BaseRepository` connect `BaseRepository` to `service/bases/base.py`, `UserTicketRepository`, `RequestRepository`, `DevOpsAgentRepository`, `BudgetRepository`, `typing`, `CopyRepository`, `VulnerabilityRepository`, `storage/user_ticket/user_ticket.py`, `CompanySourceRepository`, `ConfigurationRepository`, `AuditRepository`, `service/devops_agent/devops_agent.py`, `.read`, `service/budget/budget.py`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.06954887218045112 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `UserTicketRepository`, `service/request/request.py`, `RequestRepository`, `._updated`, `.create`, `._unsupported`, `.__init__`, `BaseService`, `get_logger`, `.build`, `app_factory.py`, `IntakeSubmission`, `VulnerabilityRepository`, `._file_issues`, `AppFactory`, `._target_for`, `._file_advisory`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `UserTicketService` (e.g. with `AppFactory` and `get_user_ticket_service()`) actually correct?**
  _`UserTicketService` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketService` be split into smaller, more focused modules?**
  _Cohesion score 0.052597402597402594 - nodes in this community are weakly interconnected._
- **Why does `UserTicketService` connect `UserTicketService` to `UserTicketRepository`, `RequestRepository`, `._unsupported`, `BaseService`, `get_logger`, `.build`, `app_factory.py`, `get_user_ticket`, `AppFactory`, `service/user_ticket/user_ticket.py`, `service/exceptions/__init__.py`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._