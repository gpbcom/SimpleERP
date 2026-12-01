# Graph Report - shared

## Corpus Check
- 102 files · ~17,114 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 872 nodes · 1278 edges · 103 communities (13 shown, 90 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 69 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- metering_client.py
- EnvironmentOverrides
- CompanyContextMiddleware
- Runnable
- country_rules.py
- PostgresBinaries
- user_builder.py
- LogCapture
- BaseService
- BaseRepository
- erp_models_exceptions_errors
- StandInHandler
- rights_service.py
- LogContext
- OutboxStore
- TestingPlugin
- SqliteOutboxStore
- ProblemResponse
- StandInServer
- LoggingSetup
- SyntheticCompanyContext
- UsageEventWriter
- OutboxRelay
- logger.yaml
- testing_plugin.py
- PostgresTestServer
- CompanyContextService
- json_lines_formatter.py
- Publisher
- entries
- file
- file
- json
- UserBuilder
- StandInHttpServer
- RecordingPublisher
- company_context_service.py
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
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/service/context/company_context_service.py
- `SyntheticCompanyContext` --uses--> `RequestContextStore`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/storage/context/request_context_store.py
- `HelperFactory` --uses--> `AsyncRunnable`  [INFERRED]
  testing/src/erp_testing/factories/helper_factory.py → lifecycle/src/erp_lifecycle/runnables/async_runnable.py
- `HelperFactory` --uses--> `Runnable`  [INFERRED]
  testing/src/erp_testing/factories/helper_factory.py → lifecycle/src/erp_lifecycle/runnables/runnable.py
- `UsageEventWriter` --uses--> `OutboxStore`  [INFERRED]
  metering/src/erp_metering/storage/events/usage_event_writer.py → outbox/src/erp_outbox/storage/outbox_store.py

## Import Cycles
- None detected.

## Communities (103 total, 90 thin omitted)

### Community 3 - "Runnable"
Cohesion: 0.06
Nodes (3): RunnableFactory, AsyncRunnable, Runnable

### Community 12 - "rights_service.py"
Cohesion: 0.15
Nodes (3): RightsGuard, Policy, RightsService

### Community 22 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): RelayFactory, SqliteRelayFactory, OutboxRelay

### Community 23 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 25 - "testing_plugin.py"
Cohesion: 0.29
Nodes (3): HelperFactory, PostgresTestServerFactory, StandInServerFactory

### Community 33 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 34 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 35 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 36 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 41 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 42 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 43 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 44 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **90 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CompanyContextService` connect `CompanyContextService` to `CompanyContextMiddleware`, `company_context_service.py`, `erp_models_exceptions_errors`, `rights_service.py`, `SyntheticCompanyContext`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `metering_client.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05731523378582202 - nodes in this community are weakly interconnected._
- **Why does `PostgresTestServer` connect `PostgresTestServer` to `Runnable`, `PostgresBinaries`, `TestingPlugin`, `testing_plugin.py`, `postgres_test_server.py`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `PostgresTestServer` (e.g. with `PostgresTestServerFactory` and `TestingPlugin`) actually correct?**
  _`PostgresTestServer` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `EnvironmentOverrides` be split into smaller, more focused modules?**
  _Cohesion score 0.06565656565656566 - nodes in this community are weakly interconnected._
- **Why does `StandInServer` connect `StandInServer` to `Runnable`, `StandInHttpServer`, `StandInHandler`, `TestingPlugin`, `testing_plugin.py`, `typing`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._