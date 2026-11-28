# Graph Report - context

## Corpus Check
- 94 files · ~7,602 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 415 nodes · 861 edges · 40 communities (8 shown, 32 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 40 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- refusals/exceptions/__init__.py
- context/exceptions/__init__.py
- UserContext
- company_context_middleware.py
- RequestContext
- RefusalReason
- rights_decision.py
- Problem
- RefusalCode
- ContextConfig
- CompanyContextMiddleware
- entries

## God Nodes (most connected - your core abstractions)
1. `RequestContext` - 20 edges
2. `UserContext` - 20 edges
3. `SEInvalidProblemException` - 20 edges
4. `RecordRef` - 18 edges
5. `SEInvalidRefusalCodeException` - 18 edges
6. `CompanyContextService` - 18 edges
7. `SEAccessError` - 17 edges
8. `Problem` - 17 edges
9. `RefusalReason` - 15 edges
10. `RightsService` - 15 edges

## Surprising Connections (you probably didn't know these)
- `CompanyContextMiddleware` --uses--> `ProblemBuilder`  [INFERRED]
  src/erp_context/api/middleware/company_context_middleware.py → src/erp_context/api/problems/problem_builder.py
- `CompanyContextMiddleware` --uses--> `ProblemResponse`  [INFERRED]
  src/erp_context/api/middleware/company_context_middleware.py → src/erp_context/api/problems/problem_response.py
- `CompanyContextMiddleware` --uses--> `ContextConfig`  [INFERRED]
  src/erp_context/api/middleware/company_context_middleware.py → src/erp_context/models/context/context_config.py
- `CompanyContextMiddleware` --uses--> `RequestContext`  [INFERRED]
  src/erp_context/api/middleware/company_context_middleware.py → src/erp_context/models/context/request_context.py
- `CompanyContextMiddleware` --uses--> `UserContext`  [INFERRED]
  src/erp_context/api/middleware/company_context_middleware.py → src/erp_context/models/context/user_context.py

## Import Cycles
- None detected.

## Communities (40 total, 32 thin omitted)

### Community 0 - "refusals/exceptions/__init__.py"
Cohesion: 0.08
Nodes (17): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException (+9 more)

### Community 1 - "context/exceptions/__init__.py"
Cohesion: 0.08
Nodes (15): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException, SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId (+7 more)

### Community 2 - "UserContext"
Cohesion: 0.08
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 3 - "company_context_middleware.py"
Cohesion: 0.08
Nodes (7): ProblemBuilder, ProblemResponse, RefusalHandler, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 4 - "RequestContext"
Cohesion: 0.09
Nodes (3): RequestContext, CompanyContextService, RequestContextStore

### Community 5 - "RefusalReason"
Cohesion: 0.08
Nodes (5): RefusalReason, SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, RefusalCatalog

### Community 6 - "rights_decision.py"
Cohesion: 0.15
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 11 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

## Knowledge Gaps
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `UserContext` connect `UserContext` to `CompanyContextMiddleware`, `company_context_middleware.py`, `RequestContext`, `.validate_company_id`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `RequestContext` (e.g. with `CompanyContextMiddleware` and `UserContext`) actually correct?**
  _`RequestContext` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `refusals/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08395989974937343 - nodes in this community are weakly interconnected._
- **Why does `RequestContext` connect `RequestContext` to `UserContext`, `CompanyContextMiddleware`, `company_context_middleware.py`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `UserContext` (e.g. with `CompanyContextMiddleware` and `RequestContext`) actually correct?**
  _`UserContext` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `context/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07764876632801161 - nodes in this community are weakly interconnected._
- **Why does `CompanyContextService` connect `RequestContext` to `UserContext`, `ContextConfig`, `CompanyContextMiddleware`, `company_context_middleware.py`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._