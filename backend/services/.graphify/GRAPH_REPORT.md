# Graph Report - services

## Corpus Check
- 69 files · ~6,052 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 405 nodes · 670 edges · 31 communities (9 shown, 22 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 24 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- app_builder.py
- AppBuilder
- app_factory.py
- file
- SEInvalidProblemDetailsException
- ContractChange
- log_colors
- contracts/exceptions/__init__.py
- codes
- ContractReport
- ProblemHandler
- ContractService
- SEHealthStatusInvalidStatus
- SEErrorCodeCatalogUnreadableError
- SEProblemError
- app.yaml

## God Nodes (most connected - your core abstractions)
1. `ContractChange` - 17 edges
2. `ContractComparator` - 17 edges
3. `AppBuilder` - 13 edges
4. `ProblemHandler` - 12 edges
5. `SEInvalidProblemDetailsException` - 12 edges
6. `ProblemService` - 12 edges
7. `HealthService` - 11 edges
8. `HealthRouter` - 10 edges
9. `PlatformConfig` - 10 edges
10. `ContractReport` - 10 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `AppBuilder`  [INFERRED]
  platform/src/erp_platform/api/app_factory.py → platform/src/erp_platform/api/http/app_builder.py
- `AppBuilder` --uses--> `ProblemHandler`  [INFERRED]
  platform/src/erp_platform/api/http/app_builder.py → platform/src/erp_platform/api/http/problem_handler.py
- `AppBuilder` --uses--> `PlatformConfig`  [INFERRED]
  platform/src/erp_platform/api/http/app_builder.py → platform/src/erp_platform/models/config/platform_config.py
- `AppBuilder` --uses--> `ProblemService`  [INFERRED]
  platform/src/erp_platform/api/http/app_builder.py → platform/src/erp_platform/service/problems/problem_service.py
- `ProblemHandler` --uses--> `ProblemService`  [INFERRED]
  platform/src/erp_platform/api/http/problem_handler.py → platform/src/erp_platform/service/problems/problem_service.py

## Import Cycles
- None detected.

## Communities (31 total, 22 thin omitted)

### Community 0 - "app_builder.py"
Cohesion: 0.08
Nodes (3): ContractChangeKind, ProblemService, ErrorCodeRepository

### Community 1 - "AppBuilder"
Cohesion: 0.07
Nodes (5): AppBuilder, HealthRouter, HealthState, HealthStatus, HealthService

### Community 2 - "app_factory.py"
Cohesion: 0.10
Nodes (5): AppFactory, SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 3 - "file"
Cohesion: 0.06
Nodes (30): level, service, disable_existing_loggers, backupCount, class, encoding, filename, filters (+22 more)

### Community 4 - "SEInvalidProblemDetailsException"
Cohesion: 0.13
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 6 - "log_colors"
Cohesion: 0.09
Nodes (28): class, datefmt, filters, format, formatter, level, log_colors, secondary_log_colors (+20 more)

### Community 7 - "contracts/exceptions/__init__.py"
Cohesion: 0.14
Nodes (5): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError

### Community 8 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 9 - "ContractReport"
Cohesion: 0.14
Nodes (4): ContractReport, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContractChange` connect `ContractChange` to `app_builder.py`, `ContractReport`, `ContractService`, `contracts/exceptions/__init__.py`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `ContractChange` (e.g. with `ContractReport` and `ContractComparator`) actually correct?**
  _`ContractChange` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `app_builder.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07878787878787878 - nodes in this community are weakly interconnected._
- **Why does `ContractComparator` connect `ContractChange` to `app_builder.py`, `ContractService`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ContractComparator` (e.g. with `ContractChange` and `ContractService`) actually correct?**
  _`ContractComparator` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `AppBuilder` be split into smaller, more focused modules?**
  _Cohesion score 0.06866002214839424 - nodes in this community are weakly interconnected._
- **Why does `ProblemHandler` connect `ProblemHandler` to `app_builder.py`, `AppBuilder`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._