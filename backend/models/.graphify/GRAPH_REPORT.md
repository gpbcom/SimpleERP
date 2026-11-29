# Graph Report - models

## Corpus Check
- 52 files · ~4,438 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 262 nodes · 447 edges · 25 communities (10 shown, 15 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 4 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- event_envelope.py
- codes
- money.py
- error_catalog.py
- OpaqueId
- error_code_entry.py
- FrozenErpModel
- cursor_page.py
- SEInvalidModelException
- SEUtcTimestampInvalidInstant
- idempotency_key.py
- SEInvalidOpaqueIdException
- SEInvalidYamlCatalogException

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 19 edges
2. `EventEnvelope` - 11 edges
3. `OpaqueId` - 10 edges
4. `ErrorCodeEntry` - 10 edges
5. `SEInvalidEventEnvelopeException` - 9 edges
6. `SEInvalidErrorCodeEntryException` - 8 edges
7. `SEInvalidModelException` - 8 edges
8. `Money` - 8 edges
9. `SEInvalidErrorCatalogException` - 7 edges
10. `SEInvalidMoneyException` - 7 edges

## Surprising Connections (you probably didn't know these)
- `EventEnvelope` --uses--> `CompanyId`  [INFERRED]
  src/erp_models/events/event_envelope.py → src/erp_models/ids/company_id.py
- `EventEnvelope` --uses--> `RecordId`  [INFERRED]
  src/erp_models/events/event_envelope.py → src/erp_models/ids/record_id.py
- `EventEnvelope` --uses--> `UtcTimestamp`  [INFERRED]
  src/erp_models/events/event_envelope.py → src/erp_models/times/utc_timestamp.py
- `OpaqueId` --inherits--> `FrozenErpModel`  [EXTRACTED]
  src/erp_models/base/opaque_id.py → src/erp_models/base/frozen_erp_model.py
- `YamlCatalog` --inherits--> `FrozenErpModel`  [EXTRACTED]
  src/erp_models/catalogs/yaml_catalog.py → src/erp_models/base/frozen_erp_model.py

## Import Cycles
- None detected.

## Communities (25 total, 15 thin omitted)

### Community 0 - "event_envelope.py"
Cohesion: 0.13
Nodes (7): EventEnvelope, SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 1 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 2 - "money.py"
Cohesion: 0.12
Nodes (5): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money

### Community 3 - "error_catalog.py"
Cohesion: 0.12
Nodes (7): YamlCatalog, ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, ErrorCodeEntry

### Community 4 - "OpaqueId"
Cohesion: 0.12
Nodes (7): OpaqueId, CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId

### Community 5 - "error_code_entry.py"
Cohesion: 0.16
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 6 - "FrozenErpModel"
Cohesion: 0.15
Nodes (4): ErpModel, FrozenErpModel, NoPayload, UtcTimestamp

### Community 7 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 8 - "SEInvalidModelException"
Cohesion: 0.28
Nodes (4): SEError, SEException, SEInvalidModelException, SEOperationNotSupportedError

### Community 10 - "idempotency_key.py"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

## Knowledge Gaps
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `event_envelope.py`, `money.py`, `error_catalog.py`, `OpaqueId`, `error_code_entry.py`, `cursor_page.py`?**
  _High betweenness centrality (0.306) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `EventEnvelope` (e.g. with `CompanyId` and `RecordId`) actually correct?**
  _`EventEnvelope` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `event_envelope.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12688172043010754 - nodes in this community are weakly interconnected._
- **Why does `ErrorCodeEntry` connect `error_catalog.py` to `error_code_entry.py`, `FrozenErpModel`?**
  _High betweenness centrality (0.082) - this node is a cross-community bridge._
- **Should `codes` be split into smaller, more focused modules?**
  _Cohesion score 0.07407407407407407 - nodes in this community are weakly interconnected._
- **Why does `Money` connect `money.py` to `FrozenErpModel`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Should `money.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1225071225071225 - nodes in this community are weakly interconnected._