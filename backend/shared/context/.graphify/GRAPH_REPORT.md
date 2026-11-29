# Graph Report - context

## Corpus Check
- 95 files · ~7,903 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 429 nodes · 891 edges · 43 communities (7 shown, 36 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 44 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- context/exceptions/__init__.py
- refusals/exceptions/__init__.py
- UserContext
- RequestContext
- Problem
- rights_decision.py
- CompanyContextService
- ContextConfig
- ProblemBuilder
- SEInvalidRefusalCatalogException
- typing
- refusal_catalog.py
- rights_service.py
- entries
- company_context_middleware.py
- OperationNotSupportedHandler

## God Nodes (most connected - your core abstractions)
1. `CompanyContextService` - 21 edges
2. `RequestContext` - 20 edges
3. `UserContext` - 20 edges
4. `SEInvalidProblemException` - 20 edges
5. `Problem` - 20 edges
6. `RecordRef` - 18 edges
7. `SEInvalidRefusalCodeException` - 18 edges
8. `SEAccessError` - 17 edges
9. `RefusalReason` - 15 edges
10. `RightsService` - 15 edges

## Surprising Connections (you probably didn't know these)
- `CompanyContextMiddleware` --uses--> `ProblemBuilder`  [INFERRED]
  src/erp_context/api/middleware/company_context_middleware.py → src/erp_context/api/problems/problem_builder.py
- `CompanyContextMiddleware` --uses--> `ProblemResponse`  [INFERRED]
  src/erp_context/api/middleware/company_context_middleware.py → src/erp_context/api/problems/problem_response.py
- `CompanyContextMiddleware` --uses--> `ContextConfig`  [INFERRED]
  src/erp_context/api/middleware/company_context_middleware.py → src/erp_context/models/context/context_config.py
- `CompanyContextMiddleware` --uses--> `UserContext`  [INFERRED]
  src/erp_context/api/middleware/company_context_middleware.py → src/erp_context/models/context/user_context.py
- `CompanyContextMiddleware` --uses--> `CompanyContextService`  [INFERRED]
  src/erp_context/api/middleware/company_context_middleware.py → src/erp_context/service/context/company_context_service.py

## Import Cycles
- None detected.

## Communities (43 total, 36 thin omitted)

### Community 0 - "context/exceptions/__init__.py"
Cohesion: 0.07
Nodes (15): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException, SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId (+7 more)

### Community 1 - "refusals/exceptions/__init__.py"
Cohesion: 0.08
Nodes (17): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException (+9 more)

### Community 2 - "UserContext"
Cohesion: 0.06
Nodes (6): RightsGuard, RecordRef, UserContext, PolicyEffect, Policy, RightsService

### Community 5 - "rights_decision.py"
Cohesion: 0.13
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 10 - "SEInvalidRefusalCatalogException"
Cohesion: 0.21
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 11 - "typing"
Cohesion: 0.29
Nodes (3): SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 14 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

## Knowledge Gaps
- **36 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `UserContext` connect `UserContext` to `context/exceptions/__init__.py`, `RequestContext`, `rights_service.py`, `company_context_middleware.py`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `context/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07422559906487435 - nodes in this community are weakly interconnected._
- **Why does `CompanyContextService` connect `CompanyContextService` to `UserContext`, `RequestContext`, `ContextConfig`, `ProblemBuilder`, `company_context_middleware.py`, `OperationNotSupportedHandler`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `RequestContext` (e.g. with `CompanyContextMiddleware` and `UserContext`) actually correct?**
  _`RequestContext` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `refusals/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08395989974937343 - nodes in this community are weakly interconnected._
- **Why does `RequestContext` connect `RequestContext` to `context/exceptions/__init__.py`, `UserContext`, `CompanyContextService`, `company_context_middleware.py`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._