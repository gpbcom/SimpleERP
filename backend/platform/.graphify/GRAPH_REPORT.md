# Graph Report - platform

## Corpus Check
- 51 files · ~5,877 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 386 nodes · 610 edges · 30 communities (9 shown, 21 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 24 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- contract_service.py
- problem_service.py
- ContractChange
- file
- contracts/exceptions/__init__.py
- log_colors
- problem_details.py
- ProblemHandler
- platform_config.py
- codes
- app_factory.py
- ContractReport
- SEHealthStatusInvalidStatus
- app.yaml

## God Nodes (most connected - your core abstractions)
1. `ContractChange` - 18 edges
2. `ContractComparator` - 18 edges
3. `HealthService` - 13 edges
4. `ProblemHandler` - 12 edges
5. `ProblemService` - 12 edges
6. `AppFactory` - 10 edges
7. `ContractReport` - 10 edges
8. `HealthStatus` - 10 edges
9. `ProblemDetails` - 10 edges
10. `file` - 9 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `ProblemHandler`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/api/exception_handlers/problem_handler.py
- `AppFactory` --uses--> `PlatformConfig`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/models/config/platform_config.py
- `AppFactory` --uses--> `HealthService`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/service/health/health_service.py
- `AppFactory` --uses--> `ProblemService`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/service/problems/problem_service.py
- `ProblemHandler` --uses--> `ProblemService`  [INFERRED]
  src/erp_platform/api/exception_handlers/problem_handler.py → src/erp_platform/service/problems/problem_service.py

## Import Cycles
- None detected.

## Communities (30 total, 21 thin omitted)

### Community 0 - "contract_service.py"
Cohesion: 0.07
Nodes (8): get_health_service(), get_logger(), get_health(), ContractChangeKind, HealthState, HealthStatus, HealthService, OpenApiDocumentRepository

### Community 1 - "problem_service.py"
Cohesion: 0.08
Nodes (6): SEProblemError, SEProblemUnknownCodeError, ProblemService, ErrorCodeRepository, SEErrorCodeCatalogUnreadableError, SEErrorCodeStorageError

### Community 2 - "ContractChange"
Cohesion: 0.12
Nodes (3): ContractChange, ContractComparator, ContractService

### Community 3 - "file"
Cohesion: 0.06
Nodes (30): level, service, disable_existing_loggers, backupCount, class, encoding, filename, filters (+22 more)

### Community 4 - "contracts/exceptions/__init__.py"
Cohesion: 0.10
Nodes (8): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException, SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError

### Community 5 - "log_colors"
Cohesion: 0.09
Nodes (28): class, datefmt, filters, format, formatter, level, log_colors, secondary_log_colors (+20 more)

### Community 6 - "problem_details.py"
Cohesion: 0.14
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 8 - "platform_config.py"
Cohesion: 0.13
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 9 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

## Knowledge Gaps
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContractComparator` connect `ContractChange` to `contract_service.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `ContractChange` (e.g. with `ContractChangeKind` and `ContractReport`) actually correct?**
  _`ContractChange` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `contract_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07137254901960784 - nodes in this community are weakly interconnected._
- **Why does `ContractChange` connect `ContractChange` to `contract_service.py`, `ContractReport`, `contracts/exceptions/__init__.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `ContractComparator` (e.g. with `ContractChange` and `ContractChangeKind`) actually correct?**
  _`ContractComparator` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `problem_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07936507936507936 - nodes in this community are weakly interconnected._
- **Why does `ProblemHandler` connect `ProblemHandler` to `problem_service.py`, `app_factory.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._