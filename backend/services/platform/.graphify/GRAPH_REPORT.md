# Graph Report - platform

## Corpus Check
- 70 files · ~6,074 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 405 nodes · 663 edges · 32 communities (10 shown, 22 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- app_factory.py
- ContractChange
- health.py
- file
- SEInvalidProblemDetailsException
- log_colors
- contracts/exceptions/__init__.py
- codes
- SEInvalidPlatformConfigException
- ContractReport
- ProblemHandler
- contract_service.py
- SEHealthStatusInvalidStatus
- SEErrorCodeCatalogUnreadableError
- SEProblemError
- app.yaml

## God Nodes (most connected - your core abstractions)
1. `ContractChange` - 17 edges
2. `ContractComparator` - 17 edges
3. `ProblemHandler` - 12 edges
4. `SEInvalidProblemDetailsException` - 12 edges
5. `HealthService` - 12 edges
6. `ProblemService` - 12 edges
7. `AppFactory` - 10 edges
8. `ContractReport` - 10 edges
9. `ProblemDetails` - 10 edges
10. `file` - 9 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `ProblemHandler`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/api/exception_handlers/problem_handler.py
- `AppFactory` --uses--> `PlatformConfig`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/models/config/platform_config.py
- `AppFactory` --uses--> `HealthService`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/service/health/health_service.py
- `ProblemHandler` --uses--> `ProblemService`  [INFERRED]
  src/erp_platform/api/exception_handlers/problem_handler.py → src/erp_platform/service/problems/problem_service.py
- `ContractReport` --uses--> `ContractChange`  [INFERRED]
  src/erp_platform/models/contracts/contract_report.py → src/erp_platform/models/contracts/contract_change.py

## Import Cycles
- None detected.

## Communities (32 total, 22 thin omitted)

### Community 0 - "app_factory.py"
Cohesion: 0.06
Nodes (3): AppFactory, ProblemService, ErrorCodeRepository

### Community 1 - "ContractChange"
Cohesion: 0.08
Nodes (4): ContractChange, ContractComparator, ContractService, OpenApiDocumentRepository

### Community 2 - "health.py"
Cohesion: 0.11
Nodes (6): get_health_service(), get_logger(), get_health(), HealthState, HealthStatus, HealthService

### Community 3 - "file"
Cohesion: 0.06
Nodes (30): level, service, disable_existing_loggers, backupCount, class, encoding, filename, filters (+22 more)

### Community 4 - "SEInvalidProblemDetailsException"
Cohesion: 0.13
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 5 - "log_colors"
Cohesion: 0.09
Nodes (28): class, datefmt, filters, format, formatter, level, log_colors, secondary_log_colors (+20 more)

### Community 6 - "contracts/exceptions/__init__.py"
Cohesion: 0.13
Nodes (5): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError

### Community 7 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 8 - "SEInvalidPlatformConfigException"
Cohesion: 0.16
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 9 - "ContractReport"
Cohesion: 0.14
Nodes (4): ContractReport, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContractChange` connect `ContractChange` to `ContractReport`, `contract_service.py`, `contracts/exceptions/__init__.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `ContractChange` (e.g. with `ContractReport` and `ContractComparator`) actually correct?**
  _`ContractChange` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `app_factory.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05550416281221091 - nodes in this community are weakly interconnected._
- **Why does `ContractComparator` connect `ContractChange` to `contract_service.py`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ContractComparator` (e.g. with `ContractChange` and `ContractService`) actually correct?**
  _`ContractComparator` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `ContractChange` be split into smaller, more focused modules?**
  _Cohesion score 0.0786308973172988 - nodes in this community are weakly interconnected._
- **Why does `ProblemHandler` connect `ProblemHandler` to `app_factory.py`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._