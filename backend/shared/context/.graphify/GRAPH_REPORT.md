# Graph Report - context

## Corpus Check
- 47 files · ~7,410 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 381 nodes · 791 edges · 25 communities (9 shown, 16 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 53 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- company_context_middleware.py
- refusals/exceptions/__init__.py
- RefusalReason
- Problem
- context/exceptions/__init__.py
- context_config.py
- rights_decision.py
- RefusalCode
- CompanyContextMiddleware
- SEInvalidRequestContextException
- entries

## God Nodes (most connected - your core abstractions)
1. `CompanyContextService` - 22 edges
2. `RefusalReason` - 21 edges
3. `RequestContext` - 20 edges
4. `UserContext` - 20 edges
5. `Problem` - 20 edges
6. `RecordRef` - 18 edges
7. `RightsService` - 17 edges
8. `CompanyContextMiddleware` - 15 edges
9. `SEAccessError` - 15 edges
10. `RefusalCode` - 14 edges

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

## Communities (25 total, 16 thin omitted)

### Community 0 - "company_context_middleware.py"
Cohesion: 0.06
Nodes (9): ProblemBuilder, RefusalHandler, RightsGuard, RequestContext, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, CompanyContextService (+1 more)

### Community 1 - "refusals/exceptions/__init__.py"
Cohesion: 0.08
Nodes (20): SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode, SEProblemInvalidDetail, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidTitle (+12 more)

### Community 2 - "RefusalReason"
Cohesion: 0.07
Nodes (8): RecordRef, UserContext, RefusalReason, SEAccessDeniedError, RefusalCatalog, PolicyEffect, Policy, RightsService

### Community 3 - "Problem"
Cohesion: 0.07
Nodes (3): OperationNotSupportedHandler, ProblemResponse, Problem

### Community 4 - "context/exceptions/__init__.py"
Cohesion: 0.09
Nodes (7): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 5 - "context_config.py"
Cohesion: 0.10
Nodes (6): ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 6 - "rights_decision.py"
Cohesion: 0.14
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 9 - "SEInvalidRequestContextException"
Cohesion: 0.19
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 10 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RefusalReason` connect `RefusalReason` to `company_context_middleware.py`, `refusals/exceptions/__init__.py`, `rights_decision.py`, `RefusalCode`, `CompanyContextMiddleware`?**
  _High betweenness centrality (0.110) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `company_context_middleware.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05827505827505827 - nodes in this community are weakly interconnected._
- **Why does `CompanyContextService` connect `company_context_middleware.py` to `CompanyContextMiddleware`, `RefusalReason`, `Problem`, `context_config.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `RefusalReason` (e.g. with `CompanyContextMiddleware` and `SEAccessError`) actually correct?**
  _`RefusalReason` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `refusals/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07896575821104122 - nodes in this community are weakly interconnected._
- **Why does `UserContext` connect `RefusalReason` to `company_context_middleware.py`, `CompanyContextMiddleware`, `context/exceptions/__init__.py`, `SEInvalidRequestContextException`?**
  _High betweenness centrality (0.091) - this node is a cross-community bridge._