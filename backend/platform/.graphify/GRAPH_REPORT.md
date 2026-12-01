# Graph Report - platform

## Corpus Check
- 28 files · ~5,168 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 344 nodes · 510 edges · 25 communities (4 shown, 21 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 13 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- app_factory.py
- ContractService
- HealthService
- file
- log_colors
- codes
- ProblemService
- ProblemHandler
- SEErrorCodeCatalogUnreadableError
- AppFactory
- SEProblemUnknownCodeError
- app.yaml

## God Nodes (most connected - your core abstractions)
1. `ContractService` - 26 edges
2. `ProblemService` - 19 edges
3. `HealthService` - 16 edges
4. `ContractRepository` - 13 edges
5. `ProblemRepository` - 13 edges
6. `ProblemHandler` - 12 edges
7. `AppFactory` - 10 edges
8. `file` - 9 edges
9. `get_health()` - 9 edges
10. `codes` - 6 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `ProblemHandler`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/api/exception_handlers/problem_handler.py
- `AppFactory` --uses--> `ContractService`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/service/contract/contract_service.py
- `AppFactory` --uses--> `HealthService`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/service/health/health_service.py
- `AppFactory` --uses--> `ProblemService`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/service/problem/problem_service.py
- `get_contract_service()` --uses--> `ContractService`  [INFERRED]
  src/erp_platform/api/dependencies.py → src/erp_platform/service/contract/contract_service.py

## Import Cycles
- None detected.

## Communities (25 total, 21 thin omitted)

### Community 2 - "HealthService"
Cohesion: 0.07
Nodes (6): get_contract_service(), get_health_service(), get_logger(), get_problem_service(), get_health(), HealthService

### Community 3 - "file"
Cohesion: 0.06
Nodes (30): level, service, disable_existing_loggers, backupCount, class, encoding, filename, filters (+22 more)

### Community 4 - "log_colors"
Cohesion: 0.09
Nodes (28): class, datefmt, filters, format, formatter, level, log_colors, secondary_log_colors (+20 more)

### Community 5 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

## Knowledge Gaps
- **21 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContractService` connect `ContractService` to `app_factory.py`, `AppFactory`, `HealthService`, `.__init__`?**
  _High betweenness centrality (0.181) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `ContractService` (e.g. with `AppFactory` and `get_contract_service()`) actually correct?**
  _`ContractService` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `app_factory.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05878084179970972 - nodes in this community are weakly interconnected._
- **Why does `ProblemService` connect `ProblemService` to `app_factory.py`, `AppFactory`, `HealthService`, `ProblemHandler`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `ProblemService` (e.g. with `AppFactory` and `get_problem_service()`) actually correct?**
  _`ProblemService` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `ContractService` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._
- **Why does `HealthService` connect `HealthService` to `app_factory.py`, `AppFactory`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._