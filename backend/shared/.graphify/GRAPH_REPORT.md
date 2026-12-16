# Graph Report - shared

## Corpus Check
- 267 files · ~49,615 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1947 nodes · 3705 edges · 228 communities (26 shown, 202 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 229 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- LogContext
- typing
- MeteringServerRepository
- CompanySourceValueAdapter
- tables/base/table.py
- app_config_loader.py
- RequestScreenshotAdapter
- adapters/devops/agent/run/run.py
- adapters/devops/copy/masked/record/value.py
- MaskedCopyHeader
- adapters/devops/copy/masked/event/value.py
- TableBase
- DocumentAdapter
- BaseService
- adapters/outbox/value.py
- OutboxStore
- LogCapture
- Statements
- Database
- .to_model
- company_context.py
- database.py
- CompanyContextService
- BaseRepository
- PostgresOutboxStore
- ProblemBuilder
- rights/rights.py
- testing_plugin.py
- PostgresContainer
- ProblemResponse
- StandInHandler
- CompanyContextMiddleware
- TestingPlugin
- Migrator
- .value
- CountryPackRepository
- LoggingSetup
- StandInServer
- CompanyBuilder
- user_builder.py
- Publisher
- v0001_first_tables.py
- erp_models_exceptions_errors
- adapters/devops/agent/right.py
- DatabaseSettings
- OutboxRelay
- common
- TranslationAdapter
- adapters/devops/github/vulnerability/notice.py
- RequestCommentAdapter
- RequestNoticeAdapter
- UserTicketHistoryAdapter
- UserTicketAdapter
- RequestVoteHistoryAdapter
- RequestBudgetAdapter
- adapters/devops/platform/audit_entry.py
- adapters/devops/github/vulnerability/case/case.py
- logger.yaml
- AsyncRunnable
- BudgetNoticeAdapter
- AgentRunRequestAdapter
- CopyReadAdapter
- VulnerabilityCaseHistoryAdapter
- RequestOfferChoiceAdapter
- RequestRatingAdapter
- RequestBudgetHistoryAdapter
- metering_server.py
- entries
- Runnable
- file
- file
- json
- UserBuilder
- StandInHttpServer
- runnables/runnable.py
- postgres_outbox.py
- factories/runnable.py
- log_colors
- .__table_args__
- console
- console
- synthetic.yaml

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

## Communities (228 total, 202 thin omitted)

### Community 0 - "LogContext"
Cohesion: 0.05
Nodes (4): LogContext, RequestContextErrorHandler, ContextFilter, RequestContextMiddleware

### Community 1 - "typing"
Cohesion: 0.10
Nodes (5): SEAdapterError, SEAdapterRowsError, SEAdapterValueError, TableAdapter, CompanySourceSectorTable

### Community 3 - "CompanySourceValueAdapter"
Cohesion: 0.05
Nodes (7): CompanySourceAdapter, CompanySourceSectorAdapter, CompanySourceValueAdapter, ValueColumns, ValueKind, CompanySourceTable, CompanySourceValueTable

### Community 4 - "tables/base/table.py"
Cohesion: 0.14
Nodes (3): EntryColumns, FileColumns, RecordColumns

### Community 6 - "RequestScreenshotAdapter"
Cohesion: 0.07
Nodes (6): RequestAdapter, RequestScreenshotRegionAdapter, RequestScreenshotAdapter, RequestTable, RequestScreenshotRegionTable, RequestScreenshotTable

### Community 7 - "adapters/devops/agent/run/run.py"
Cohesion: 0.09
Nodes (6): AgentRunReadAdapter, AgentRunAdapter, AgentRunWriteAdapter, AgentRunReadTable, AgentRunTable, AgentRunWriteTable

### Community 8 - "adapters/devops/copy/masked/record/value.py"
Cohesion: 0.08
Nodes (4): MaskedCopyRecordAdapter, MaskedCopyRecordValueAdapter, MaskedCopyRecordTable, MaskedCopyRecordValueTable

### Community 9 - "MaskedCopyHeader"
Cohesion: 0.10
Nodes (6): MaskedCopyAdapter, MaskedCopyHeader, MaskedCopyLogAdapter, MaskedCopyMetricAdapter, MaskedCopyTable, MaskedCopyMetricTable

### Community 10 - "adapters/devops/copy/masked/event/value.py"
Cohesion: 0.09
Nodes (4): MaskedCopyEventAdapter, MaskedCopyEventValueAdapter, MaskedCopyEventTable, MaskedCopyEventValueTable

### Community 11 - "TableBase"
Cohesion: 0.09
Nodes (5): RequestWebhookAdapter, RequestVoteAdapter, TableBase, RequestWebhookTable, RequestVoteTable

### Community 14 - "adapters/outbox/value.py"
Cohesion: 0.14
Nodes (4): OutboxEventAdapter, OutboxEventValueAdapter, OutboxEventTable, OutboxEventValueTable

### Community 21 - "database.py"
Cohesion: 0.16
Nodes (6): SEDatabaseError, SEDatabaseMigrationError, SEDatabaseNotAnsweringError, SEDatabaseNotOpenError, SEDatabaseRefusedError, SEDatabaseSettingsError

### Community 26 - "rights/rights.py"
Cohesion: 0.15
Nodes (3): RightsGuard, Policy, RightsService

### Community 27 - "testing_plugin.py"
Cohesion: 0.15
Nodes (3): HelperFactory, PostgresContainerFactory, StandInServerFactory

### Community 41 - "v0001_first_tables.py"
Cohesion: 0.15
Nodes (3): downgrade(), upgrade(), JsonLinesFormatter

### Community 47 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): PostgresRelayFactory, RelayFactory, OutboxRelay

### Community 49 - "common"
Cohesion: 0.14
Nodes (13): common, connect_timeout_s, host, pool_size, pool_timeout_s, port, databases, devops (+5 more)

### Community 61 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 79 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 81 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 82 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 83 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 89 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 93 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 94 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 95 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **202 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TableBase` connect `TableBase` to `typing`, `CompanySourceValueAdapter`, `tables/base/table.py`, `RequestScreenshotAdapter`, `adapters/devops/agent/run/run.py`, `adapters/devops/copy/masked/record/value.py`, `MaskedCopyHeader`, `adapters/devops/copy/masked/event/value.py`, `DocumentAdapter`, `adapters/outbox/value.py`, `Statements`, `.to_model`, `PostgresOutboxStore`, `adapters/devops/agent/right.py`, `TranslationAdapter`, `adapters/devops/github/vulnerability/notice.py`, `RequestCommentAdapter`, `RequestNoticeAdapter`, `UserTicketHistoryAdapter`, `UserTicketAdapter`, `RequestVoteHistoryAdapter`, `RequestBudgetAdapter`, `adapters/devops/platform/audit_entry.py`, `adapters/devops/github/vulnerability/case/case.py`, `adapters/devops/request/submission/request.py`, `.to_rows`, `BudgetNoticeAdapter`, `AgentRunRequestAdapter`, `CopyReadAdapter`, `VulnerabilityCaseHistoryAdapter`, `RequestOfferChoiceAdapter`, `RequestRatingAdapter`, `RequestBudgetHistoryAdapter`, `.to_model`?**
  _High betweenness centrality (0.264) - this node is a cross-community bridge._
- **Are the 43 inferred relationships involving `TableBase` (e.g. with `DocumentAdapter` and `TableAdapter`) actually correct?**
  _`TableBase` has 43 INFERRED edges - model-reasoned connections that need verification._
- **Should `LogContext` be split into smaller, more focused modules?**
  _Cohesion score 0.05009920634920635 - nodes in this community are weakly interconnected._
- **Why does `PostgresOutboxStore` connect `PostgresOutboxStore` to `Publisher`, `TableBase`, `adapters/outbox/value.py`, `OutboxRelay`, `OutboxStore`, `Database`, `postgres_outbox.py`, `.__init__`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.09890710382513661 - nodes in this community are weakly interconnected._
- **Why does `OutboxStore` connect `OutboxStore` to `.__init__`, `erp_models_exceptions_errors`, `OutboxRelay`, `postgres_outbox.py`, `PostgresOutboxStore`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Should `MeteringServerRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.055218855218855216 - nodes in this community are weakly interconnected._