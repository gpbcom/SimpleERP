# Graph Report - models

## Corpus Check
- 78 files · ~4,656 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 288 nodes · 524 edges · 27 communities (10 shown, 17 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- event_envelope.py
- SEInvalidEventEnvelopeException
- error_code_entry.py
- codes
- error_catalog.py
- money.py
- SEInvalidCursorPageException
- typing
- ids/exceptions/__init__.py
- SEUtcTimestampInvalidInstant
- yaml_catalog.py
- SEInvalidIdempotencyKeyException
- SEInvalidOpaqueIdException

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 19 edges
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
- `IdempotencyKey` --inherits--> `OpaqueId`  [EXTRACTED]
  src/erp_models/idempotency/idempotency_key.py → src/erp_models/base/opaque_id.py
- `SEInvalidErrorCatalogException` --inherits--> `SEInvalidModelException`  [EXTRACTED]
  src/erp_models/errors/catalogs/exceptions/se_invalid_error_catalog_exception.py → src/erp_models/exceptions/se_invalid_model_exception.py

## Import Cycles
- None detected.

## Communities (27 total, 17 thin omitted)

### Community 0 - "event_envelope.py"
Cohesion: 0.09
Nodes (10): ErpModel, FrozenErpModel, NoPayload, OpaqueId, EventEnvelope, CompanyId, RecordId, Money (+2 more)

### Community 1 - "SEInvalidEventEnvelopeException"
Cohesion: 0.12
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 2 - "error_code_entry.py"
Cohesion: 0.15
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 3 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 4 - "error_catalog.py"
Cohesion: 0.13
Nodes (6): YamlCatalog, ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 5 - "money.py"
Cohesion: 0.14
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 6 - "SEInvalidCursorPageException"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 7 - "typing"
Cohesion: 0.27
Nodes (4): SEOperationNotSupportedError, SEError, SEException, SEInvalidModelException

### Community 8 - "ids/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 11 - "SEInvalidIdempotencyKeyException"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `event_envelope.py` to `yaml_catalog.py`, `error_code_entry.py`, `error_catalog.py`, `money.py`?**
  _High betweenness centrality (0.292) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `EventEnvelope` (e.g. with `CompanyId` and `RecordId`) actually correct?**
  _`EventEnvelope` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `event_envelope.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08658536585365853 - nodes in this community are weakly interconnected._
- **Why does `ErrorCodeEntry` connect `error_code_entry.py` to `event_envelope.py`, `error_catalog.py`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Should `SEInvalidEventEnvelopeException` be split into smaller, more focused modules?**
  _Cohesion score 0.12096774193548387 - nodes in this community are weakly interconnected._
- **Why does `Money` connect `event_envelope.py` to `money.py`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Should `error_code_entry.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14532019704433496 - nodes in this community are weakly interconnected._