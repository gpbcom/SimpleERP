# Graph Report - shared

## Corpus Check
- 264 files · ~49,036 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1922 nodes · 3643 edges · 241 communities (23 shown, 218 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 227 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- SEAdapterRowsError
- adapters/devops/request/submission/request.py
- MaskedCopyHeader
- BaseService
- adapters/devops/agent/run/run.py
- erp_models_ids_company_id
- postgres_outbox.py
- TableBase
- DocumentAdapter
- country_rules.py
- OutboxRelay
- Runnable
- testing_plugin.py
- OutboxStore
- PostgresOutboxStore
- StandInHandler
- Statements
- LogCapture
- CompanyContextService
- service/company_context/company_context.py
- database.py
- ProblemBuilder
- MeteringServerRepository
- .__call__
- rights.py
- Database
- CompanyContextMiddleware
- MaskedCopyEventValueAdapter
- Migrator
- ProblemResponse
- user_builder.py
- LoggingSetup
- StandInServer
- EnvironmentOverrides
- MeteringClient
- erp_models_exceptions_errors
- adapters/devops/agent/right.py
- DatabaseSettings
- CompanyBuilder
- adapters/devops/spend/budget/notice.py
- common
- TranslationAdapter
- VulnerabilityCaseAdapter
- adapters/devops/request/feedback/offer_choice.py
- RequestNoticeAdapter
- UserTicketAdapter
- RequestVoteHistoryAdapter
- RequestVoteAdapter
- adapters/devops/platform/audit_entry.py
- adapters/devops/spend/budget/history.py
- AppConfigLoader
- logger.yaml
- ValueColumns
- CopyReadAdapter
- VulnerabilityCaseHistoryAdapter
- VulnerabilityNoticeAdapter
- RequestCommentAdapter
- UserTicketHistoryAdapter
- AsyncRunnable
- MaskedCopyEventAdapter
- .__call__
- entries
- LogContext
- file
- file
- json
- UserBuilder
- StandInHttpServer
- v0001_first_tables.py
- json_lines_formatter.py
- log_colors
- .__table_args__
- ValueKind
- ContextFilter
- console
- console
- synthetic.yaml
- adapters/devops/copy/read.py
- EntryColumns
- FileColumns
- RecordColumns

## God Nodes (most connected - your core abstractions)
1. `TableBase` - 253 edges
2. `SEAdapterRowsError` - 80 edges
3. `TableAdapter` - 78 edges
4. `DocumentAdapter` - 28 edges
5. `PostgresOutboxStore` - 26 edges
6. `MaskedCopyHeader` - 22 edges
7. `CompanyContextService` - 22 edges
8. `OutboxStore` - 21 edges
9. `StandInServer` - 20 edges
10. `TestingPlugin` - 18 edges

## Surprising Connections (you probably didn't know these)
- `PostgresOutboxStore` --uses--> `OutboxEventAdapter`  [INFERRED]
  outbox/src/erp_outbox/storage/postgres/postgres_outbox.py → common-storage-lib/src/common_storage_lib/adapters/outbox/event.py
- `PostgresOutboxStore` --uses--> `OutboxEventValueAdapter`  [INFERRED]
  outbox/src/erp_outbox/storage/postgres/postgres_outbox.py → common-storage-lib/src/common_storage_lib/adapters/outbox/value.py
- `PostgresOutboxStore` --uses--> `Database`  [INFERRED]
  outbox/src/erp_outbox/storage/postgres/postgres_outbox.py → common-storage-lib/src/common_storage_lib/database/database.py
- `PostgresOutboxStore` --uses--> `TableBase`  [INFERRED]
  outbox/src/erp_outbox/storage/postgres/postgres_outbox.py → common-storage-lib/src/common_storage_lib/tables/base/table.py
- `PostgresOutboxStore` --uses--> `OutboxEventTable`  [INFERRED]
  outbox/src/erp_outbox/storage/postgres/postgres_outbox.py → common-storage-lib/src/common_storage_lib/tables/outbox/event.py

## Import Cycles
- None detected.

## Communities (241 total, 218 thin omitted)

### Community 0 - "SEAdapterRowsError"
Cohesion: 0.06
Nodes (10): SEAdapterError, SEAdapterRowsError, SEAdapterValueError, TableAdapter, RequestRatingAdapter, RequestBudgetAdapter, RequestCommentTable, RequestRatingTable (+2 more)

### Community 1 - "adapters/devops/request/submission/request.py"
Cohesion: 0.07
Nodes (6): RequestAdapter, RequestScreenshotRegionAdapter, RequestScreenshotAdapter, RequestTable, RequestScreenshotRegionTable, RequestScreenshotTable

### Community 2 - "MaskedCopyHeader"
Cohesion: 0.08
Nodes (10): MaskedCopyAdapter, MaskedCopyHeader, MaskedCopyLogAdapter, MaskedCopyMetricAdapter, MaskedCopyRecordAdapter, MaskedCopyRecordValueAdapter, MaskedCopyTable, MaskedCopyLogTable (+2 more)

### Community 4 - "adapters/devops/agent/run/run.py"
Cohesion: 0.08
Nodes (6): AgentRunReadAdapter, AgentRunAdapter, AgentRunWriteAdapter, AgentRunReadTable, AgentRunTable, AgentRunWriteTable

### Community 5 - "erp_models_ids_company_id"
Cohesion: 0.08
Nodes (6): CompanySourceAdapter, CompanySourceSectorAdapter, CompanySourceValueAdapter, CompanySourceTable, CompanySourceSectorTable, CompanySourceValueTable

### Community 7 - "postgres_outbox.py"
Cohesion: 0.11
Nodes (4): OutboxEventAdapter, OutboxEventValueAdapter, OutboxEventTable, OutboxEventValueTable

### Community 8 - "TableBase"
Cohesion: 0.09
Nodes (7): AgentRunRequestAdapter, RequestWebhookAdapter, TableBase, AgentRunRequestTable, VulnerabilityCaseHistoryTable, VulnerabilityNoticeTable, RequestWebhookTable

### Community 11 - "OutboxRelay"
Cohesion: 0.10
Nodes (5): PostgresRelayFactory, RelayFactory, OutboxRelay, Publisher, RecordingPublisher

### Community 12 - "Runnable"
Cohesion: 0.11
Nodes (5): RunnableFactory, BaseRunnable, Runnable, HelperFactory, StandInServerFactory

### Community 13 - "testing_plugin.py"
Cohesion: 0.10
Nodes (3): PostgresContainerFactory, TestingPlugin, PostgresContainer

### Community 21 - "database.py"
Cohesion: 0.16
Nodes (6): SEDatabaseError, SEDatabaseMigrationError, SEDatabaseNotAnsweringError, SEDatabaseNotOpenError, SEDatabaseRefusedError, SEDatabaseSettingsError

### Community 25 - "rights.py"
Cohesion: 0.15
Nodes (3): RightsGuard, Policy, RightsService

### Community 42 - "common"
Cohesion: 0.14
Nodes (13): common, connect_timeout_s, host, pool_size, pool_timeout_s, port, databases, devops (+5 more)

### Community 57 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 59 - "ValueColumns"
Cohesion: 0.17
Nodes (3): ValueColumns, MaskedCopyEventValueTable, MaskedCopyRecordValueTable

### Community 76 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 79 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 80 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 81 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 89 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 94 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 95 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 96 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **218 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TableBase` connect `TableBase` to `SEAdapterRowsError`, `adapters/devops/request/submission/request.py`, `MaskedCopyHeader`, `adapters/devops/agent/run/run.py`, `erp_models_ids_company_id`, `typing`, `postgres_outbox.py`, `DocumentAdapter`, `PostgresOutboxStore`, `Statements`, `MaskedCopyEventValueAdapter`, `adapters/devops/agent/right.py`, `adapters/devops/spend/budget/notice.py`, `TranslationAdapter`, `VulnerabilityCaseAdapter`, `adapters/devops/request/feedback/offer_choice.py`, `RequestNoticeAdapter`, `UserTicketAdapter`, `RequestVoteHistoryAdapter`, `RequestVoteAdapter`, `adapters/devops/platform/audit_entry.py`, `adapters/devops/spend/budget/history.py`, `ValueColumns`, `CopyReadAdapter`, `VulnerabilityCaseHistoryAdapter`, `VulnerabilityNoticeAdapter`, `RequestCommentAdapter`, `UserTicketHistoryAdapter`, `.to_model`, `MaskedCopyEventAdapter`, `.to_model`, `.to_rows`, `.to_model`, `adapters/devops/copy/read.py`?**
  _High betweenness centrality (0.264) - this node is a cross-community bridge._
- **Are the 43 inferred relationships involving `TableBase` (e.g. with `DocumentAdapter` and `TableAdapter`) actually correct?**
  _`TableBase` has 43 INFERRED edges - model-reasoned connections that need verification._
- **Should `SEAdapterRowsError` be split into smaller, more focused modules?**
  _Cohesion score 0.06252587991718427 - nodes in this community are weakly interconnected._
- **Why does `PostgresOutboxStore` connect `PostgresOutboxStore` to `postgres_outbox.py`, `TableBase`, `OutboxRelay`, `OutboxStore`, `Database`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Should `adapters/devops/request/submission/request.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06938775510204082 - nodes in this community are weakly interconnected._
- **Why does `OutboxStore` connect `OutboxStore` to `erp_models_exceptions_errors`, `.__init__`, `postgres_outbox.py`, `OutboxRelay`, `.__init__`, `PostgresOutboxStore`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Should `MaskedCopyHeader` be split into smaller, more focused modules?**
  _Cohesion score 0.08421985815602837 - nodes in this community are weakly interconnected._