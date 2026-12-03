# Graph Report - shared

## Corpus Check
- 107 files · ~17,224 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 884 nodes · 1297 edges · 128 communities (11 shown, 117 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 69 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- EnvironmentOverrides
- country_rules.py
- user_builder.py
- LogCapture
- BaseService
- BaseRepository
- StandInHandler
- LogContext
- MeteringServerRepository
- SqliteOutboxStore
- LoggingSetup
- PostgresBinaries
- OutboxStore
- testing_plugin.py
- CompanyBuilder
- OutboxRelay
- company_context_middleware.py
- CompanyContextService
- stand_in_server.py
- logger.yaml
- MeteringClient
- Publisher
- StandInServer
- ProblemResponse
- RightsService
- UsageEventWriter
- erp_models_exceptions_errors
- json_lines_formatter.py
- SyntheticCompanyContext
- entries
- AsyncRunnable
- Runnable
- file
- file
- json
- UserBuilder
- runnable.py
- typing
- HelperFactory
- CompanyContextMiddleware
- runnable_factory.py
- log_colors
- console
- console
- synthetic.yaml

## God Nodes (most connected - your core abstractions)
1. `CompanyContextService` - 22 edges
2. `PostgresTestServer` - 20 edges
3. `StandInServer` - 20 edges
4. `TestingPlugin` - 18 edges
5. `StandInHandler` - 17 edges
6. `OutboxStore` - 15 edges
7. `Runnable` - 14 edges
8. `OutboxRelay` - 14 edges
9. `LogCapture` - 14 edges
10. `ProblemResponse` - 12 edges

## Surprising Connections (you probably didn't know these)
- `SyntheticCompanyContext` --uses--> `CompanyContextService`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/service/company_contexts/company_context.py
- `SyntheticCompanyContext` --uses--> `RequestContextStore`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/storage/request_contexts/request_context.py
- `HelperFactory` --uses--> `AsyncRunnable`  [INFERRED]
  testing/src/erp_testing/factories/helper_factory.py → lifecycle/src/erp_lifecycle/runnables/async_runnable.py
- `HelperFactory` --uses--> `Runnable`  [INFERRED]
  testing/src/erp_testing/factories/helper_factory.py → lifecycle/src/erp_lifecycle/runnables/runnable.py
- `UsageEventWriter` --uses--> `OutboxStore`  [INFERRED]
  metering/src/erp_metering/storage/usage_events/usage_event_writer.py → outbox/src/erp_outbox/storage/outbox.py

## Import Cycles
- None detected.

## Communities (128 total, 117 thin omitted)

### Community 13 - "testing_plugin.py"
Cohesion: 0.20
Nodes (3): PostgresTestServerFactory, TestingPlugin, PostgresTestServer

### Community 16 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): RelayFactory, SqliteRelayFactory, OutboxRelay

### Community 22 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 37 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 41 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 42 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 43 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 52 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 53 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 54 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 55 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **117 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CompanyContextService` connect `CompanyContextService` to `.bind`, `SyntheticCompanyContext`, `typing`, `company_context_middleware.py`, `CompanyContextMiddleware`, `.__call__`, `ProblemResponse`, `RightsService`, `erp_models_exceptions_errors`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `EnvironmentOverrides` be split into smaller, more focused modules?**
  _Cohesion score 0.06765327695560254 - nodes in this community are weakly interconnected._
- **Why does `PostgresTestServer` connect `testing_plugin.py` to `postgres_test_server.py`, `.connection`, `.data_dir`, `Runnable`, `PostgresBinaries`, `.__init__`, `._execute`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `PostgresTestServer` (e.g. with `PostgresTestServerFactory` and `TestingPlugin`) actually correct?**
  _`PostgresTestServer` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `country_rules.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07394957983193277 - nodes in this community are weakly interconnected._
- **Why does `StandInServer` connect `StandInServer` to `.answer`, `.__init__`, `StandInHandler`, `Runnable`, `testing_plugin.py`, `.__init__`, `CompanyBuilder`, `HelperFactory`, `stand_in_server.py`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._