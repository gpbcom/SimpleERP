# Graph Report - platform

## Corpus Check
- 29 files · ~4,039 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 274 nodes · 387 edges · 24 communities (4 shown, 20 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 12 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- file
- problem_service.py
- log_colors
- ContractComparator
- health.py
- app_factory.py
- codes
- .check
- ProblemHandler
- SEErrorCodeCatalogUnreadableError
- SEProblemUnknownCodeError
- app.yaml

## God Nodes (most connected - your core abstractions)
1. `ContractComparator` - 16 edges
2. `ProblemHandler` - 12 edges
3. `HealthService` - 11 edges
4. `ProblemService` - 11 edges
5. `file` - 9 edges
6. `AppFactory` - 9 edges
7. `get_health()` - 9 edges
8. `ErrorCodeRepository` - 7 edges
9. `OpenApiDocumentRepository` - 7 edges
10. `console` - 6 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `ProblemHandler`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/api/exception_handlers/problem_handler.py
- `AppFactory` --uses--> `HealthService`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/service/health/health_service.py
- `AppFactory` --uses--> `ProblemService`  [INFERRED]
  src/erp_platform/api/app_factory.py → src/erp_platform/service/problems/problem_service.py
- `ProblemHandler` --uses--> `ProblemService`  [INFERRED]
  src/erp_platform/api/exception_handlers/problem_handler.py → src/erp_platform/service/problems/problem_service.py
- `ContractService` --uses--> `ContractComparator`  [INFERRED]
  src/erp_platform/service/contracts/contract_service.py → src/erp_platform/service/contracts/contract_comparator.py

## Import Cycles
- None detected.

## Communities (24 total, 20 thin omitted)

### Community 0 - "file"
Cohesion: 0.06
Nodes (30): level, service, disable_existing_loggers, backupCount, class, encoding, filename, filters (+22 more)

### Community 2 - "log_colors"
Cohesion: 0.09
Nodes (28): class, datefmt, filters, format, formatter, level, log_colors, secondary_log_colors (+20 more)

### Community 4 - "health.py"
Cohesion: 0.11
Nodes (4): get_health_service(), get_logger(), get_health(), HealthService

### Community 6 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

## Knowledge Gaps
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ContractComparator` connect `ContractComparator` to `problem_service.py`, `.check`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ProblemHandler` (e.g. with `AppFactory` and `ProblemService`) actually correct?**
  _`ProblemHandler` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `file` be split into smaller, more focused modules?**
  _Cohesion score 0.06451612903225806 - nodes in this community are weakly interconnected._
- **Why does `ProblemHandler` connect `ProblemHandler` to `problem_service.py`, `app_factory.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `HealthService` (e.g. with `AppFactory` and `get_health_service()`) actually correct?**
  _`HealthService` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `problem_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10837438423645321 - nodes in this community are weakly interconnected._
- **Why does `ProblemService` connect `problem_service.py` to `ProblemHandler`, `SEProblemUnknownCodeError`, `app_factory.py`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._