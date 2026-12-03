# Graph Report - context

## Corpus Check
- 24 files · ~3,053 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 168 nodes · 264 edges · 21 communities (2 shown, 19 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 24 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- company_context_middleware.py
- CompanyContextMiddleware
- ProblemResponse
- rights.py
- CompanyContextService
- RightsService
- entries

## God Nodes (most connected - your core abstractions)
1. `CompanyContextService` - 20 edges
2. `ProblemResponse` - 12 edges
3. `CompanyContextMiddleware` - 11 edges
4. `RightsService` - 11 edges
5. `ProblemBuilder` - 10 edges
6. `entries` - 8 edges
7. `RequestContextStore` - 8 edges
8. `RefusalHandler` - 7 edges
9. `Policy` - 7 edges
10. `OperationNotSupportedHandler` - 6 edges

## Surprising Connections (you probably didn't know these)
- `CompanyContextMiddleware` --uses--> `ProblemBuilder`  [INFERRED]
  src/erp_context/api/company_contexts/company_context_middleware.py → src/erp_context/api/problems/problem_builder.py
- `CompanyContextMiddleware` --uses--> `ProblemResponse`  [INFERRED]
  src/erp_context/api/company_contexts/company_context_middleware.py → src/erp_context/api/problems/problem.py
- `CompanyContextMiddleware` --uses--> `CompanyContextService`  [INFERRED]
  src/erp_context/api/company_contexts/company_context_middleware.py → src/erp_context/service/company_contexts/company_context.py
- `OperationNotSupportedHandler` --uses--> `CompanyContextService`  [INFERRED]
  src/erp_context/api/operation_not_supported_handlers/operation_not_supported_handler.py → src/erp_context/service/company_contexts/company_context.py
- `RefusalHandler` --uses--> `ProblemResponse`  [INFERRED]
  src/erp_context/api/refusal_handlers/refusal_handler.py → src/erp_context/api/problems/problem.py

## Import Cycles
- None detected.

## Communities (21 total, 19 thin omitted)

### Community 0 - "company_context_middleware.py"
Cohesion: 0.10
Nodes (3): ProblemBuilder, RefusalHandler, RequestContextStore

### Community 7 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

## Knowledge Gaps
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CompanyContextService` connect `CompanyContextService` to `company_context_middleware.py`, `CompanyContextMiddleware`, `.bind`, `ProblemResponse`?**
  _High betweenness centrality (0.332) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `company_context_middleware.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10252100840336134 - nodes in this community are weakly interconnected._
- **Why does `RightsService` connect `RightsService` to `rights.py`, `CompanyContextService`?**
  _High betweenness centrality (0.168) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `ProblemResponse` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`ProblemResponse` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `CompanyContextMiddleware` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `CompanyContextMiddleware` connect `CompanyContextMiddleware` to `company_context_middleware.py`, `ProblemResponse`, `CompanyContextService`?**
  _High betweenness centrality (0.126) - this node is a cross-community bridge._