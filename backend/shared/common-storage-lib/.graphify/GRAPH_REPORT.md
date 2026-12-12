# Graph Report - common-storage-lib

## Corpus Check
- 153 files · ~28,760 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 987 nodes · 2247 edges · 100 communities (8 shown, 92 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 147 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- SEAdapterRowsError
- tables/base/table.py
- TableBase
- adapters/devops/request/submission/request.py
- .__init__
- .to_model
- adapters/devops/agent/run/run.py
- adapters/source/copy/company_source/sector.py
- database.py
- Migrator
- MaskedCopyEventValueAdapter
- adapters/devops/platform/audit_entry.py
- Database
- DatabaseSettings
- BudgetNoticeAdapter
- common
- CopyReadAdapter
- AgentRightAdapter
- RequestCommentAdapter
- RequestNoticeAdapter
- RequestRatingAdapter
- RequestWebhookAdapter
- TranslationAdapter
- AgentRunRequestAdapter
- VulnerabilityCaseAdapter
- VulnerabilityCaseHistoryAdapter
- VulnerabilityNoticeAdapter
- UserTicketHistoryAdapter
- UserTicketAdapter
- RequestVoteAdapter
- RequestBudgetAdapter
- RequestBudgetHistoryAdapter
- DocumentAdapter
- v0001_first_tables.py
- .__table_args__
- ValueKind

## God Nodes (most connected - your core abstractions)
1. `TableBase` - 252 edges
2. `SEAdapterRowsError` - 80 edges
3. `TableAdapter` - 78 edges
4. `DocumentAdapter` - 28 edges
5. `MaskedCopyHeader` - 22 edges
6. `MaskedCopyEventValueAdapter` - 16 edges
7. `MaskedCopyRecordValueAdapter` - 16 edges
8. `MaskedCopyAdapter` - 14 edges
9. `RequestScreenshotAdapter` - 14 edges
10. `OutboxEventValueAdapter` - 14 edges

## Surprising Connections (you probably didn't know these)
- `DocumentAdapter` --uses--> `ValueColumns`  [INFERRED]
  src/common_storage_lib/adapters/base/document.py → src/common_storage_lib/columns/value.py
- `DocumentAdapter` --uses--> `ValueKind`  [INFERRED]
  src/common_storage_lib/adapters/base/document.py → src/common_storage_lib/tables/base/enums.py
- `DocumentAdapter` --uses--> `TableBase`  [INFERRED]
  src/common_storage_lib/adapters/base/document.py → src/common_storage_lib/tables/base/table.py
- `TableAdapter` --uses--> `TableBase`  [INFERRED]
  src/common_storage_lib/adapters/base/table.py → src/common_storage_lib/tables/base/table.py
- `TranslationAdapter` --uses--> `TableBase`  [INFERRED]
  src/common_storage_lib/adapters/base/translation.py → src/common_storage_lib/tables/base/table.py

## Import Cycles
- None detected.

## Communities (100 total, 92 thin omitted)

### Community 0 - "SEAdapterRowsError"
Cohesion: 0.06
Nodes (14): SEAdapterError, SEAdapterRowsError, SEAdapterValueError, TableAdapter, MaskedCopyAdapter, MaskedCopyEventAdapter, MaskedCopyHeader, MaskedCopyLogAdapter (+6 more)

### Community 1 - "tables/base/table.py"
Cohesion: 0.10
Nodes (7): EntryColumns, FileColumns, RecordColumns, ValueColumns, MaskedCopyEventValueTable, MaskedCopyRecordValueTable, CompanySourceValueTable

### Community 2 - "TableBase"
Cohesion: 0.06
Nodes (7): RequestOfferChoiceAdapter, OutboxEventAdapter, OutboxEventValueAdapter, TableBase, RequestOfferChoiceTable, OutboxEventTable, OutboxEventValueTable

### Community 3 - "adapters/devops/request/submission/request.py"
Cohesion: 0.07
Nodes (6): RequestAdapter, RequestScreenshotRegionAdapter, RequestScreenshotAdapter, RequestTable, RequestScreenshotRegionTable, RequestScreenshotTable

### Community 6 - "adapters/devops/agent/run/run.py"
Cohesion: 0.08
Nodes (6): AgentRunReadAdapter, AgentRunAdapter, AgentRunWriteAdapter, AgentRunReadTable, AgentRunTable, AgentRunWriteTable

### Community 7 - "adapters/source/copy/company_source/sector.py"
Cohesion: 0.08
Nodes (5): CompanySourceAdapter, CompanySourceSectorAdapter, CompanySourceValueAdapter, CompanySourceTable, CompanySourceSectorTable

### Community 8 - "database.py"
Cohesion: 0.16
Nodes (6): SEDatabaseError, SEDatabaseMigrationError, SEDatabaseNotAnsweringError, SEDatabaseNotOpenError, SEDatabaseRefusedError, SEDatabaseSettingsError

### Community 17 - "common"
Cohesion: 0.14
Nodes (13): common, connect_timeout_s, host, pool_size, pool_timeout_s, port, databases, devops (+5 more)

## Knowledge Gaps
- **92 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TableBase` connect `TableBase` to `SEAdapterRowsError`, `tables/base/table.py`, `adapters/devops/request/submission/request.py`, `.__init__`, `.to_model`, `adapters/devops/agent/run/run.py`, `adapters/source/copy/company_source/sector.py`, `MaskedCopyEventValueAdapter`, `adapters/devops/platform/audit_entry.py`, `Database`, `BudgetNoticeAdapter`, `CopyReadAdapter`, `AgentRightAdapter`, `RequestCommentAdapter`, `RequestNoticeAdapter`, `RequestRatingAdapter`, `RequestWebhookAdapter`, `.to_document`, `TranslationAdapter`, `AgentRunRequestAdapter`, `VulnerabilityCaseAdapter`, `VulnerabilityCaseHistoryAdapter`, `VulnerabilityNoticeAdapter`, `UserTicketHistoryAdapter`, `UserTicketAdapter`, `RequestVoteAdapter`, `RequestBudgetAdapter`, `RequestBudgetHistoryAdapter`, `DocumentAdapter`, `._walk`, `._values`?**
  _High betweenness centrality (0.557) - this node is a cross-community bridge._
- **Are the 42 inferred relationships involving `TableBase` (e.g. with `DocumentAdapter` and `TableAdapter`) actually correct?**
  _`TableBase` has 42 INFERRED edges - model-reasoned connections that need verification._
- **Should `SEAdapterRowsError` be split into smaller, more focused modules?**
  _Cohesion score 0.06142643764002987 - nodes in this community are weakly interconnected._
- **Why does `TableAdapter` connect `SEAdapterRowsError` to `TableBase`, `adapters/devops/request/submission/request.py`, `.__init__`, `adapters/devops/agent/run/run.py`, `adapters/source/copy/company_source/sector.py`, `adapters/devops/platform/audit_entry.py`, `BudgetNoticeAdapter`, `CopyReadAdapter`, `AgentRightAdapter`, `RequestCommentAdapter`, `RequestNoticeAdapter`, `RequestRatingAdapter`, `RequestWebhookAdapter`, `TranslationAdapter`, `AgentRunRequestAdapter`, `VulnerabilityCaseAdapter`, `VulnerabilityCaseHistoryAdapter`, `VulnerabilityNoticeAdapter`, `UserTicketHistoryAdapter`, `UserTicketAdapter`, `RequestVoteAdapter`, `RequestBudgetAdapter`, `RequestBudgetHistoryAdapter`, `DocumentAdapter`, `.table`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Should `tables/base/table.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1005260081823495 - nodes in this community are weakly interconnected._
- **Why does `Statements` connect `Database` to `.connection`, `TableBase`, `._values`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Should `TableBase` be split into smaller, more focused modules?**
  _Cohesion score 0.06140350877192982 - nodes in this community are weakly interconnected._