# Graph Report - models

## Corpus Check
- 75 files · ~4,535 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 276 nodes · 504 edges · 26 communities (9 shown, 17 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- event_envelope.py
- SEInvalidEventEnvelopeException
- money.py
- error_code_entry.py
- error_catalog.py
- codes
- cursor_page.py
- ids/exceptions/__init__.py
- yaml_catalog.py
- erp_models/exceptions/__init__.py
- SEInvalidOpaqueIdException
- SEInvalidIdempotencyKeyException

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 17 edges
2. `SEInvalidEventEnvelopeException` - 14 edges
3. `SEInvalidErrorCodeEntryException` - 12 edges
4. `EventEnvelope` - 11 edges
5. `OpaqueId` - 10 edges
6. `SEInvalidErrorCatalogException` - 10 edges
7. `ErrorCodeEntry` - 10 edges
8. `SEInvalidMoneyException` - 10 edges
9. `SEException` - 8 edges
10. `SEInvalidModelException` - 8 edges

## Surprising Connections (you probably didn't know these)
- `ErrorCatalog` --uses--> `ErrorCodeEntry`  [INFERRED]
  src/erp_models/errors/catalogs/error_catalog.py → src/erp_models/errors/entries/error_code_entry.py
- `YamlCatalog` --inherits--> `FrozenErpModel`  [EXTRACTED]
  src/erp_models/catalogs/yaml_catalog.py → src/erp_models/base/frozen_erp_model.py
- `ErrorCodeEntry` --inherits--> `FrozenErpModel`  [EXTRACTED]
  src/erp_models/errors/entries/error_code_entry.py → src/erp_models/base/frozen_erp_model.py
- `Money` --inherits--> `FrozenErpModel`  [EXTRACTED]
  src/erp_models/money/money.py → src/erp_models/base/frozen_erp_model.py
- `CursorPage` --inherits--> `FrozenErpModel`  [EXTRACTED]
  src/erp_models/paging/cursor_page.py → src/erp_models/base/frozen_erp_model.py

## Import Cycles
- None detected.

## Communities (26 total, 17 thin omitted)

### Community 0 - "event_envelope.py"
Cohesion: 0.09
Nodes (10): ErpModel, FrozenErpModel, OpaqueId, EventEnvelope, IdempotencyKey, CompanyId, RecordId, SEInvalidUtcTimestampException (+2 more)

### Community 1 - "SEInvalidEventEnvelopeException"
Cohesion: 0.12
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 2 - "money.py"
Cohesion: 0.11
Nodes (5): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money

### Community 3 - "error_code_entry.py"
Cohesion: 0.15
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 4 - "error_catalog.py"
Cohesion: 0.13
Nodes (6): YamlCatalog, ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 5 - "codes"
Cohesion: 0.09
Nodes (21): codes, INVALID-INPUT-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference, title (+13 more)

### Community 6 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 7 - "ids/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 9 - "erp_models/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEError, SEException, SEInvalidModelException

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `event_envelope.py` to `money.py`, `error_code_entry.py`, `error_catalog.py`, `cursor_page.py`, `yaml_catalog.py`?**
  _High betweenness centrality (0.301) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `EventEnvelope` (e.g. with `CompanyId` and `RecordId`) actually correct?**
  _`EventEnvelope` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `event_envelope.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09191583610188261 - nodes in this community are weakly interconnected._
- **Why does `ErrorCodeEntry` connect `error_code_entry.py` to `event_envelope.py`, `error_catalog.py`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Should `SEInvalidEventEnvelopeException` be split into smaller, more focused modules?**
  _Cohesion score 0.12096774193548387 - nodes in this community are weakly interconnected._
- **Why does `Money` connect `money.py` to `event_envelope.py`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Should `money.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11397849462365592 - nodes in this community are weakly interconnected._