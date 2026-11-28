# Graph Report - services

## Corpus Check
- 160 files · ~11,800 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 795 nodes · 1351 edges · 61 communities (19 shown, 42 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 35 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- requests/exceptions/__init__.py
- github/exceptions/__init__.py
- SEInvalidVulnerabilityCaseException
- problem_service.py
- contracts/exceptions/__init__.py
- erp_platform/api/http/app_builder.py
- typing
- erp_platform/api/app_factory.py
- ContractChange
- SEInvalidProblemDetailsException
- file
- codes
- DevopsConfig
- contract_service.py
- platform/conf/logger.yaml
- ConfigFileRepository
- LoggingService
- file
- file
- json
- SEDevopsConfigError
- SELoggingConfigInvalidError
- SEConfigStorageError
- log_colors
- console
- console
- app.yaml

## God Nodes (most connected - your core abstractions)
1. `SEInvalidVulnerabilityCaseException` - 25 edges
2. `ContractChange` - 17 edges
3. `ContractComparator` - 17 edges
4. `AppBuilder` - 13 edges
5. `SEInvalidBugOrFeatureRequestException` - 12 edges
6. `SEInvalidRequestStatusException` - 12 edges
7. `ProblemHandler` - 12 edges
8. `SEInvalidProblemDetailsException` - 12 edges
9. `ProblemService` - 12 edges
10. `AppBuilder` - 11 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `AppBuilder`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/api/http/app_builder.py
- `AppFactory` --uses--> `LoggingService`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/service/logs/logging_service.py
- `AppBuilder` --uses--> `DevopsConfig`  [INFERRED]
  devops/src/erp_devops/api/http/app_builder.py → devops/src/erp_devops/models/config/devops_config.py
- `ConfigService` --uses--> `ConfigFileRepository`  [INFERRED]
  devops/src/erp_devops/service/config/config_service.py → devops/src/erp_devops/storage/config/config_file_repository.py
- `LoggingService` --uses--> `ConfigFileRepository`  [INFERRED]
  devops/src/erp_devops/service/logs/logging_service.py → devops/src/erp_devops/storage/config/config_file_repository.py

## Import Cycles
- None detected.

## Communities (61 total, 42 thin omitted)

### Community 0 - "requests/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 1 - "github/exceptions/__init__.py"
Cohesion: 0.06
Nodes (12): UserFeatureLabel, UserTicketLabel, SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel (+4 more)

### Community 2 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 3 - "problem_service.py"
Cohesion: 0.05
Nodes (7): ProblemHandler, SEProblemError, SEProblemUnknownCodeError, ProblemService, ErrorCodeRepository, SEErrorCodeCatalogUnreadableError, SEErrorCodeStorageError

### Community 4 - "contracts/exceptions/__init__.py"
Cohesion: 0.06
Nodes (10): ContractReport, ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException (+2 more)

### Community 5 - "erp_platform/api/http/app_builder.py"
Cohesion: 0.05
Nodes (7): AppBuilder, HealthRouter, HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus, HealthService

### Community 6 - "typing"
Cohesion: 0.06
Nodes (8): AppBuilder, AppLifespan, HealthRouter, ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth, HealthService

### Community 7 - "erp_platform/api/app_factory.py"
Cohesion: 0.09
Nodes (5): AppFactory, SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 9 - "SEInvalidProblemDetailsException"
Cohesion: 0.13
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 10 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 11 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 12 - "DevopsConfig"
Cohesion: 0.14
Nodes (3): AppFactory, DevopsConfig, ConfigService

### Community 14 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 18 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 19 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 20 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 24 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 25 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 26 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

## Knowledge Gaps
- **42 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContractComparator` connect `ContractChange` to `contracts/exceptions/__init__.py`, `contract_service.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `ContractChange` (e.g. with `ContractReport` and `ContractComparator`) actually correct?**
  _`ContractChange` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `requests/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05109218807848945 - nodes in this community are weakly interconnected._
- **Why does `ContractChange` connect `ContractChange` to `contracts/exceptions/__init__.py`, `contract_service.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Should `github/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05961538461538462 - nodes in this community are weakly interconnected._
- **Why does `ProblemHandler` connect `problem_service.py` to `erp_platform/api/http/app_builder.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Should `SEInvalidVulnerabilityCaseException` be split into smaller, more focused modules?**
  _Cohesion score 0.06656426011264721 - nodes in this community are weakly interconnected._