# Graph Report - shared

## Corpus Check
- 269 files · ~49,611 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1949 nodes · 3705 edges · 237 communities (26 shown, 211 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 229 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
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
- rights.py
- BaseService
- OutboxStore
- LogCapture
- Statements
- Database
- .to_model
- api/company_context/company_context.py
- service/company_context/company_context.py
- database.py
- CompanyContextService
- BaseRepository
- PostgresOutboxStore
- testing_plugin.py
- .__call__
- PostgresContainer
- StandInHandler
- adapters/outbox/value.py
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
- adapters/devops/agent/right.py
- DatabaseSettings
- OutboxRelay
- metering_client.py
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
- .__call__
- LogContext
- logger.yaml
- OutboxEventAdapter
- AsyncRunnable
- BudgetNoticeAdapter
- AgentRunRequestAdapter
- CopyReadAdapter
- VulnerabilityCaseHistoryAdapter
- RequestOfferChoiceAdapter
- RequestRatingAdapter
- RequestBudgetHistoryAdapter
- metering_server.py
- .__call__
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

## Communities (237 total, 211 thin omitted)

### Community 0 - "typing"
Cohesion: 0.10
Nodes (5): SEAdapterError, SEAdapterRowsError, SEAdapterValueError, TableAdapter, CompanySourceSectorTable

### Community 2 - "CompanySourceValueAdapter"
Cohesion: 0.05
Nodes (7): CompanySourceAdapter, CompanySourceSectorAdapter, CompanySourceValueAdapter, ValueColumns, ValueKind, CompanySourceTable, CompanySourceValueTable

### Community 3 - "tables/base/table.py"
Cohesion: 0.14
Nodes (3): EntryColumns, FileColumns, RecordColumns

### Community 5 - "RequestScreenshotAdapter"
Cohesion: 0.07
Nodes (6): RequestAdapter, RequestScreenshotRegionAdapter, RequestScreenshotAdapter, RequestTable, RequestScreenshotRegionTable, RequestScreenshotTable

### Community 6 - "adapters/devops/agent/run/run.py"
Cohesion: 0.09
Nodes (6): AgentRunReadAdapter, AgentRunAdapter, AgentRunWriteAdapter, AgentRunReadTable, AgentRunTable, AgentRunWriteTable

### Community 7 - "adapters/devops/copy/masked/record/value.py"
Cohesion: 0.08
Nodes (4): MaskedCopyRecordAdapter, MaskedCopyRecordValueAdapter, MaskedCopyRecordTable, MaskedCopyRecordValueTable

### Community 8 - "MaskedCopyHeader"
Cohesion: 0.10
Nodes (6): MaskedCopyAdapter, MaskedCopyHeader, MaskedCopyLogAdapter, MaskedCopyMetricAdapter, MaskedCopyTable, MaskedCopyMetricTable

### Community 9 - "adapters/devops/copy/masked/event/value.py"
Cohesion: 0.09
Nodes (4): MaskedCopyEventAdapter, MaskedCopyEventValueAdapter, MaskedCopyEventTable, MaskedCopyEventValueTable

### Community 10 - "TableBase"
Cohesion: 0.09
Nodes (5): RequestWebhookAdapter, RequestVoteAdapter, TableBase, RequestWebhookTable, RequestVoteTable

### Community 12 - "rights.py"
Cohesion: 0.11
Nodes (3): RightsGuard, Policy, RightsService

### Community 19 - "api/company_context/company_context.py"
Cohesion: 0.14
Nodes (4): CompanyContextMiddleware, ProblemBuilder, ProblemResponse, RefusalHandler

### Community 21 - "database.py"
Cohesion: 0.16
Nodes (6): SEDatabaseError, SEDatabaseMigrationError, SEDatabaseNotAnsweringError, SEDatabaseNotOpenError, SEDatabaseRefusedError, SEDatabaseSettingsError

### Community 25 - "testing_plugin.py"
Cohesion: 0.15
Nodes (3): HelperFactory, PostgresContainerFactory, StandInServerFactory

### Community 29 - "adapters/outbox/value.py"
Cohesion: 0.19
Nodes (3): OutboxEventValueAdapter, OutboxEventTable, OutboxEventValueTable

### Community 40 - "v0001_first_tables.py"
Cohesion: 0.15
Nodes (3): downgrade(), upgrade(), JsonLinesFormatter

### Community 44 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): PostgresRelayFactory, RelayFactory, OutboxRelay

### Community 47 - "common"
Cohesion: 0.14
Nodes (13): common, connect_timeout_s, host, pool_size, pool_timeout_s, port, databases, devops (+5 more)

### Community 61 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 82 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 85 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 86 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 87 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 93 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 97 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 98 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 99 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **211 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TableBase` connect `TableBase` to `typing`, `CompanySourceValueAdapter`, `tables/base/table.py`, `RequestScreenshotAdapter`, `adapters/devops/agent/run/run.py`, `adapters/devops/copy/masked/record/value.py`, `MaskedCopyHeader`, `adapters/devops/copy/masked/event/value.py`, `DocumentAdapter`, `Statements`, `.to_model`, `PostgresOutboxStore`, `adapters/outbox/value.py`, `adapters/devops/agent/right.py`, `TranslationAdapter`, `adapters/devops/github/vulnerability/notice.py`, `RequestCommentAdapter`, `RequestNoticeAdapter`, `UserTicketHistoryAdapter`, `UserTicketAdapter`, `RequestVoteHistoryAdapter`, `RequestBudgetAdapter`, `adapters/devops/platform/audit_entry.py`, `adapters/devops/github/vulnerability/case/case.py`, `adapters/devops/request/submission/request.py`, `OutboxEventAdapter`, `.to_rows`, `BudgetNoticeAdapter`, `AgentRunRequestAdapter`, `CopyReadAdapter`, `VulnerabilityCaseHistoryAdapter`, `RequestOfferChoiceAdapter`, `RequestRatingAdapter`, `RequestBudgetHistoryAdapter`?**
  _High betweenness centrality (0.259) - this node is a cross-community bridge._
- **Are the 43 inferred relationships involving `TableBase` (e.g. with `DocumentAdapter` and `TableAdapter`) actually correct?**
  _`TableBase` has 43 INFERRED edges - model-reasoned connections that need verification._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.09890710382513661 - nodes in this community are weakly interconnected._
- **Why does `PostgresOutboxStore` connect `PostgresOutboxStore` to `Publisher`, `TableBase`, `OutboxRelay`, `OutboxStore`, `Database`, `postgres_outbox.py`, `adapters/outbox/value.py`, `.__init__`, `OutboxEventAdapter`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Should `MeteringServerRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.055218855218855216 - nodes in this community are weakly interconnected._
- **Why does `MeteringServerRepository` connect `MeteringServerRepository` to `metering_server.py`, `LogContext`, `metering_client.py`, `BaseRepository`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Should `CompanySourceValueAdapter` be split into smaller, more focused modules?**
  _Cohesion score 0.047872340425531915 - nodes in this community are weakly interconnected._