# Graph Report - shared

## Corpus Check
- 112 files · ~20,249 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 954 nodes · 1433 edges · 118 communities (16 shown, 102 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 75 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Runnable
- app_config_loader.py
- country_rules.py
- OutboxRelay
- StandInServer
- StandInHandler
- user_builder.py
- LogCapture
- .__call__
- BaseService
- BaseRepository
- testing_plugin.py
- PostgresOutboxStore
- MeteringServerRepository
- OutboxStore
- api/company_context/company_context.py
- RightsService
- LoggingSetup
- MeteringClient
- SyntheticCompanyContext
- CompanyContextService
- UsageEventWriter
- LogContext
- CompanyBuilder
- logger.yaml
- rights.py
- postgres_outbox.py
- entries
- outbox.py
- file
- file
- json
- UserBuilder
- typing
- log_colors
- OperationNotSupportedHandler
- ContextFilter
- console
- console
- synthetic.yaml

## God Nodes (most connected - your core abstractions)
1. `CompanyContextService` - 22 edges
2. `OutboxStore` - 21 edges
3. `PostgresOutboxStore` - 20 edges
4. `StandInServer` - 20 edges
5. `TestingPlugin` - 18 edges
6. `PostgresContainer` - 18 edges
7. `StandInHandler` - 18 edges
8. `LogContext` - 15 edges
9. `OutboxRelay` - 15 edges
10. `Runnable` - 14 edges

## Surprising Connections (you probably didn't know these)
- `SyntheticCompanyContext` --uses--> `CompanyContextService`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/service/company_context/company_context.py
- `SyntheticCompanyContext` --uses--> `RequestContextStore`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/storage/request_context/request_context.py
- `MeteringServerRepository` --uses--> `LogContext`  [INFERRED]
  metering/src/erp_metering/storage/metering_server/metering_server.py → logging/src/erp_logging/context/log_context.py
- `UsageEventWriter` --uses--> `OutboxStore`  [INFERRED]
  metering/src/erp_metering/storage/usage_event/usage_event_writer.py → outbox/src/erp_outbox/storage/outbox.py
- `RelayFactory` --inherits--> `RunnableFactory`  [EXTRACTED]
  outbox/src/erp_outbox/service/factories/relay.py → lifecycle/src/erp_lifecycle/factories/runnable.py

## Import Cycles
- None detected.

## Communities (118 total, 102 thin omitted)

### Community 0 - "Runnable"
Cohesion: 0.06
Nodes (5): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable, HelperFactory

### Community 2 - "country_rules.py"
Cohesion: 0.05
Nodes (3): CountryRules, CountryPackRepository, JsonLinesFormatter

### Community 3 - "OutboxRelay"
Cohesion: 0.07
Nodes (5): PostgresRelayFactory, RelayFactory, OutboxRelay, Publisher, RecordingPublisher

### Community 4 - "StandInServer"
Cohesion: 0.08
Nodes (3): StandInServerFactory, StandInHttpServer, StandInServer

### Community 11 - "testing_plugin.py"
Cohesion: 0.14
Nodes (3): PostgresContainerFactory, TestingPlugin, PostgresContainer

### Community 15 - "api/company_context/company_context.py"
Cohesion: 0.18
Nodes (3): CompanyContextMiddleware, ProblemBuilder, ProblemResponse

### Community 20 - "CompanyContextService"
Cohesion: 0.15
Nodes (3): RefusalHandler, RightsGuard, CompanyContextService

### Community 28 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 34 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 36 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 37 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 38 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 43 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 47 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 48 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 49 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **102 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CompanyContextService` connect `CompanyContextService` to `typing`, `OperationNotSupportedHandler`, `api/company_context/company_context.py`, `.__init__`, `SyntheticCompanyContext`, `.__call__`, `rights.py`, `.bind`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `Runnable` be split into smaller, more focused modules?**
  _Cohesion score 0.05731523378582202 - nodes in this community are weakly interconnected._
- **Why does `StandInServer` connect `StandInServer` to `Runnable`, `.answer`, `testing_plugin.py`, `StandInHandler`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `OutboxStore` (e.g. with `UsageEventWriter` and `OutboxRelay`) actually correct?**
  _`OutboxStore` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `app_config_loader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06290471785383904 - nodes in this community are weakly interconnected._
- **Why does `OutboxStore` connect `OutboxStore` to `outbox.py`, `OutboxRelay`, `PostgresOutboxStore`, `UsageEventWriter`, `postgres_outbox.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._