# T1.54: The event outbox and the metering in PostgreSQL, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md#choice)
- [the outbox in every schema](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema)
- [📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)
- [📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)
- [📜 D409](../../specs/06-decisions/technical/d409-storage-choices.md)
- [🏗️ Storage](../../technical/data/storage.md#target-design-specified-in-gh-2-not-built-yet)
- [⚡ Performance](../../specs/05-non-functional/performance.md#measures)
<!-- /ticket:specs -->

## Summary

T1.54 replaces the SQLite outbox of erp_outbox with a PostgreSQL store on SQLAlchemy, and moves the usage event writer of erp_metering onto it. There are 10 tasks in 5 waves.

Wave 1 holds five test-writer tasks:
- a real PostgreSQL server for the tests
- the table against the data model page
- the store
- the relay and its factory
- the metering writer, with a check that no sqlite3 import is left in backend/

Then come the table (K06), the store with the relay and its factory, which removes SQLite (K07), the metering writer (K08), and the two README tasks (K09 beside K08, then K10).

K07 keeps the store, the relay and the factory in one task because all three depend on the abstract store whose signatures change. Split, the package would not type-check between two waves.

The tests work the same way on a laptop and in the CI: K01 starts the PostgreSQL image pinned in the Compose file with Docker, everywhere, and the tests fail instead of skipping when it cannot start.

The ticket starts after T1.50 is merged, because T1.50 holds files of both libraries. It shares no file with the areas of T1.53.

## Assumptions

- The relayed user request (Plan T1.53 and T1.54 in parallel) was addressed to the coordinator; nothing more was done for it (TKT-19).
- The roadmap row names no business rule or use case, so the acceptance criteria cite D593, D596 and the data model.
- Criterion 5 is a test of the code's outbox_event table against the data model page, as that page says T1.54's tests do.
- The 7-day deletion delay is the data model's value; whether it is configurable is not stated, so it is a default.
- The sqlalchemy and psycopg dependencies are added by T1.50, as its roadmap row states; this ticket adds none.
- The outbox_event table is created by the store's own code, since the roadmap row names no migration for the libraries.
- PROGRESS.md was written without the specs section that ticket_refs.py sync copies; the workflow syncs it.
- tests-evidences/ holds a .gitkeep so the folder exists.
- The relayed user request ('Plan T1.53 and T1.54 in parallel') was addressed to the coordinator. This plan covers T1.54 only and changes nothing else for it (TKT-19).
- T1.54 starts once T1.50 is merged, as the roadmap states. T1.50 holds files of both libraries, and the plan was written on its uncommitted code in the main checkout, since the facts give no interface for it.
- The tests need a real PostgreSQL server. The person decided on 2026-12-10 that they always start the image pinned in infra/compose/compose.yaml with Docker, on a laptop as in the CI, and fail when it cannot start.
- The path that used local PostgreSQL programs is therefore removed from erp_testing and erp_models.testing, outside the two libraries of the roadmap row, with the person's approval.
- One pass of the relay handles one batch, which is how criterion 4 ('a pass over a batch makes the same number of statements') is read. Today a pass publishes everything that waits. A service now schedules another pass when the batch was full.
- The specifications give no batch size. The default is 1,000 events, the largest batch that criterion 4 names, and the constructor can change it.
- The relay deletes the old published events at the end of its pass, because no specification names another job for it. The 7 days of the data model are the default, and the constructor can change them.
- A relay that finds the lock taken returns at once without publishing. It takes over at its next scheduled pass, since the relay never waits or loops.
- When a relay fails in the middle of a batch, every event of that batch that had already left may be published again. The data model allows it ('no event leaves twice unless a relay fails').
- The store creates its table when it is missing, but never the schema, which belongs to the service. No Alembic migration is written, as TICKET.md assumes.
- The outbox stays synchronous, as D593 assumes. An asynchronous service adds its event with run_sync on its own connection, so the event is in the same transaction as the change.
- The row that links an event to its sequence is a NamedTuple of erp_outbox, not a model of erp_models, because T1.53 owns backend/models and the row never leaves the library.
- The names of the constraints and indexes are chosen here, since the data model names none.
- One file outside the two libraries' folders must change: backend/shared/lifecycle/README.md links to the SQLite factory that is removed. backend/shared/README.md is changed only if it is no longer true. backend/README.md names no store and is left alone. docs/technical/data/storage.md is left to T1.53, whose ticket updates it.
- alembic stays in the dependencies of erp_outbox although this ticket does not use it: T1.50 added it, and tests/layout/dependencies/test_database_packages.py requires it.
- No Compose change: the ticket changes two shared libraries, no Dockerfile and no chart, and no service of infra/compose/compose.yaml runs the outbox yet. The tests only read the PostgreSQL image pinned in that file.
- PostgreSQL in Docker for the tests is one class of the open code, PostgresContainer of erp_testing, written by K01. The convention tests of T1.53 use it, so T1.54 is merged before T1.53. The DevOps service keeps its own, because closed code may not use erp_testing (D388).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05) | 5 of 5 |
| 2 | [K06](#k06) | 1 of 1 |
| 3 | [K07](#k07) | 1 of 1 |
| 4 | [K08](#k08), [K09](#k09) | 2 of 2 |
| 5 | [K10](#k10) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: a real PostgreSQL server for the outbox tests | 🧪 test-writer | none | [K06](#k06), [K07](#k07) |
| 1 | [K02](#k02) Tests: the table outbox_event against the data model page | 🧪 test-writer | none | [K06](#k06) |
| 1 | [K03](#k03) Tests: the PostgreSQL outbox store | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K04](#k04) Tests: the outbox relay and its PostgreSQL factory | 🧪 test-writer | none | [K07](#k07) |
| 1 | [K05](#k05) Tests: the usage event writer on PostgreSQL, and no sqlite3 left in backend/ | 🧪 test-writer | none | [K08](#k08) |
| 2 | [K06](#k06) The SQLAlchemy table outbox_event | 🐍 implementer | [K01](#k01), [K02](#k02) | [K07](#k07) |
| 3 | [K07](#k07) The PostgreSQL outbox store, its relay and its factory, in the place of SQLite | 🐍 implementer | [K01](#k01), [K03](#k03), [K04](#k04), [K06](#k06) | [K08](#k08), [K09](#k09) |
| 4 | [K08](#k08) The usage event writer of erp_metering on the PostgreSQL outbox | 🐍 implementer | [K05](#k05), [K07](#k07) | [K10](#k10) |
| 4 | [K09](#k09) README and graph of erp_outbox, and the pages that point to its factory | 📝 doc-writer | [K07](#k07) | none |
| 5 | [K10](#k10) README and graph of erp_metering | 📝 doc-writer | [K08](#k08) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: a real PostgreSQL server for the outbox tests"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: the table outbox_event against the data model page"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: the PostgreSQL outbox store"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: the outbox relay and its PostgreSQL factory"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: the usage event writer on PostgreSQL, and no sqlite3 left in backend/"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K06["K06 · 🐍 implementer<br/>The SQLAlchemy table outbox_event"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K07["K07 · 🐍 implementer<br/>The PostgreSQL outbox store, its relay and its factory, in the place of SQLite"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K08["K08 · 🐍 implementer<br/>The usage event writer of erp_metering on the PostgreSQL outbox"]:::implementer
    K09["K09 · 📝 doc-writer<br/>README and graph of erp_outbox, and the pages that point to its factory"]:::doc_writer
  end
  subgraph W5["Wave 5"]
    direction TB
    K10["K10 · 📝 doc-writer<br/>README and graph of erp_metering"]:::doc_writer
  end
  K01 --> K06
  K02 --> K06
  K01 --> K07
  K03 --> K07
  K04 --> K07
  K06 --> K07
  K05 --> K08
  K07 --> K08
  K07 --> K09
  K08 --> K10
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: a real PostgreSQL server for the outbox tests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06), [K07](#k07) |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/tests/conftest.py`
- `backend/shared/outbox/tests/outbox_database/outbox_database.py`
- `backend/shared/outbox/tests/outbox_database/test_outbox_database.py`
- `backend/shared/outbox/tests/statement_recorder/statement_recorder.py`
- `backend/shared/testing/src/erp_testing/factories/postgres/postgres_container.py`
- `backend/shared/testing/src/erp_testing/plugin/testing_plugin.py`
- `backend/shared/testing/src/erp_testing/postgres/postgres_container.py`
- `backend/shared/testing/tests/factories/postgres/test_postgres_container.py`
- `backend/shared/testing/tests/plugin/test_postgres_session_fixture.py`
- `backend/shared/testing/tests/plugin/test_testing_plugin.py`
- `backend/shared/testing/tests/postgres/test_postgres_container.py`

**Done when:** `uv run --all-packages pytest backend/shared/outbox/tests/outbox_database -n 2` and `uv run --all-packages pytest backend/shared/testing/tests/postgres -n 2` pass, with no test of PostgresContainer or OutboxDatabase skipped, `docker ps -a` lists no container of these tests afterwards, and `uv run ruff check backend/shared/outbox/tests/outbox_database backend/shared/outbox/tests/statement_recorder backend/shared/outbox/tests/conftest.py` passes.

**Brief:**

Write the test support that gives the tests of erp_outbox and erp_metering a REAL PostgreSQL server. Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the outbox section of the data model (docs/specs/03-technical/data-model/README.md), D595 (docs/specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md). Code rules: AGENT.md (Tests, Typing, File shape: one class per file, no nested function, no Any or object, no union written with a bar).

Why: the tests must work the same way on a laptop and in the CI (the person's decision of 2026-12-10). One path starts PostgreSQL everywhere, the image that infra/compose/compose.yaml pins, in Docker, and a test fails when it cannot start: it is never skipped. The path that used local PostgreSQL programs is removed from erp_testing and from erp_models.testing.postgres (the field search_dirs and its two exceptions), and the fixture postgres_server gives a PostgresContainer.

0. PostgresContainer (backend/shared/testing/src/erp_testing/postgres/postgres_container.py) is a Runnable of the library erp_testing, with its docstrings and logs as AGENT.md asks: the ONE class of the open code that starts PostgreSQL with Docker, which T1.53's convention tests use too. initialize() runs docker with the options --rm, -d, a unique name, --memory 512m, -p 127.0.0.1::5432, POSTGRES_HOST_AUTH_METHOD=trust, POSTGRES_USER and POSTGRES_DB, the POSTGRES_INITDB_ARGS given, and the data folder /var/lib/postgresql on a tmpfs. It reads the port with docker port, and waits with docker exec pg_isready -h 127.0.0.1 (the first-start server of the image listens on its socket only, so without -h it would look ready too early), start_timeout_s at most. Without a working Docker it raises SEPostgresTestServerStartFailedError. close() removes the container with docker rm -f, and is safe before initialize(), after a failed one and twice. test_postgres_container.py checks this on a real container.

1. PostgresContainerFactory (backend/shared/testing/src/erp_testing/factories/postgres/postgres_container.py) builds the container, with the image read from services.postgres.image of infra/compose/compose.yaml, never copied into the code. OutboxDatabase is a Runnable, whose initialize() starts a container of that factory. Without a working Docker it raises SEPostgresTestServerStartFailedError: never skip.
2. close() removes the container (docker rm -f). It is safe before initialize(), after a failed one and when called twice (TKT-27: nothing is left behind).
3. create_schema() creates and commits a schema with a unique lower-case name; drop_schema() drops it with CASCADE, with a lock_timeout of 5 s so that a leaked connection fails the test and never hangs it.
4. StatementRecorder listens to before_cursor_execute of an Engine and keeps every statement with its parameters, so that a test counts statements and asks for the query plan of one of them.
5. conftest.py holds only the fixtures outbox_database (session scope) and schema (function scope). It imports NO module of erp_outbox, so that these tests run before the store is written.
6. test_outbox_database.py checks: the server answers select 1 through SQLAlchemy on url, two schemas have two names, a dropped schema is gone, close() twice is safe, and the recorder keeps the statements of an engine and stops after detach().

The packages sqlalchemy and psycopg are already dependencies. Add no dependency and change no pyproject.toml and no uv.lock.

Interface (the tests and the code meet on it): TEST SUPPORT

backend/shared/testing/src/erp_testing/postgres/postgres_container.py:

class PostgresContainer(Runnable):  # erp_lifecycle.runnables.runnable.Runnable
    def __init__(self, config: PostgresServerConfig, image: str, initdb_args: str = "", logger: Optional[Logger] = None) -> None
    connection: PostgresConnection  # a property, SEPostgresTestServerNotStartedError until initialize()
    def initialize(self) -> None  # raises SEPostgresTestServerStartFailedError
    def run(self) -> None  # blocks until close()
    def close(self) -> None

backend/shared/testing/src/erp_testing/factories/postgres/postgres_container.py:

class PostgresContainerFactory(HelperFactory[PostgresContainer]):
    def __init__(self, config: PostgresServerConfig, logger: Optional[Logger] = None) -> None
    def create(self) -> PostgresContainer  # the image of the Compose file

backend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:

class OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable
    url: str  # "" until initialize(), then postgresql+psycopg://erp_test@127.0.0.1:&lt;port>/erp_test
    def __init__(self, logger: Optional[Logger] = None) -> None
    def initialize(self) -> None  # raises SEPostgresTestServerStartFailedError of erp_models.testing.postgres.exceptions
    def run(self) -> None  # blocks until close()
    def close(self) -> None
    def create_schema(self) -> str  # a new empty schema, committed
    def drop_schema(self, schema: str) -> None  # with CASCADE

backend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:

class StatementRecorder:
    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them
    def __init__(self) -> None
    def attach(self, engine: sqlalchemy.Engine) -> None
    def detach(self) -> None
    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters

Fixtures of backend/shared/outbox/tests/conftest.py:
    outbox_database -> Iterator[OutboxDatabase]  # session scope, started and closed once
    schema -> Iterator[str]  # function scope, a new schema dropped after the test

### <a id="k02"></a>K02: Tests: the table outbox_event against the data model page

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K06](#k06) |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/tests/storage/outbox_event/helpers.py`
- `backend/shared/outbox/tests/storage/outbox_event/outbox_event_page.py`
- `backend/shared/outbox/tests/storage/outbox_event/test_outbox_event_table.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/outbox/tests/storage/outbox_event` reports no error but the import of modules the interface names and no task has written yet, and `uv run ruff check backend/shared/outbox/tests/storage/outbox_event` passes.

**Brief:**

Write the tests that hold the SQLAlchemy table outbox_event to the specification (acceptance criterion 5). Specifications: the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md, D596 (docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md). Code rules: AGENT.md (Tests, Typing, File shape).

1. outbox_event_page.py holds one class, OutboxEventPage, that reads the two Markdown tables of that section from the page itself: the columns (name, type, whether it may be empty, rule) and the keys and indexes (kind, with its where condition, and columns). Never copy their content into the test: a change of the page must fail the test. The reader fails loudly when the section or one of its tables is not found.
2. test_outbox_event_table.py creates the table in a real PostgreSQL server, with OutboxEventTable(schema).metadata.create_all on an engine on outbox_database.url, then reads the DATABASE (pg_catalog, or sqlalchemy.inspect) and compares it with the page: the same columns in the same order, the same types (bigint, text, timestamptz, jsonb), the same nullability, the primary key, the unique constraint, and the two partial indexes with their columns and where conditions. Nothing more and nothing less: an index or a column the page does not name fails too.
3. Check the rules by writing rows: the database gives sequence and refuses one given by the caller, an empty event_type is refused, a payload that is a JSON array or a JSON text is refused, an object is accepted, and the same event_id twice is refused.
4. Check that two schemas of one database each hold their own outbox_event.

K01 writes the test support in parallel (fixtures outbox_database and schema). Its modules and those of erp_outbox.storage.outbox_event do not exist yet: an import error on them is the only one expected at collection.

Interface (the tests and the code meet on it): TEST SUPPORT

backend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:

class OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable
    url: str  # postgresql+psycopg://erp_test@127.0.0.1:&lt;port>/erp_test once initialised
    def create_schema(self) -> str  # a new empty schema, committed
    def drop_schema(self, schema: str) -> None  # with CASCADE

Fixtures of backend/shared/outbox/tests/conftest.py:
    outbox_database -> Iterator[OutboxDatabase]  # session scope
    schema -> Iterator[str]  # function scope, a new schema dropped after the test

TABLE

backend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event.py, imported as erp_outbox.storage.outbox_event.outbox_event:

class OutboxEvent(NamedTuple):
    sequence: int  # the key of the row, the order of writing
    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope

backend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event_table.py, imported as erp_outbox.storage.outbox_event.outbox_event_table:

class OutboxEventTable:
    NAME: ClassVar[str] = "outbox_event"
    schema: str
    metadata: sqlalchemy.MetaData  # holds this table only
    table: sqlalchemy.Table  # &lt;schema>.outbox_event
    def __init__(self, schema: str) -> None

Columns of table, in order:
    sequence BIGINT, GENERATED ALWAYS AS IDENTITY, primary key
    event_id TEXT NOT NULL
    event_type TEXT NOT NULL
    company_id TEXT NOT NULL
    occurred_at TIMESTAMP WITH TIME ZONE NOT NULL
    payload JSONB NOT NULL
    published_at TIMESTAMP WITH TIME ZONE NULL
Names of its keys, constraints and indexes:
    outbox_event_pkey (sequence)
    outbox_event_event_id_key, unique (event_id)
    ck_outbox_event_event_type, 1 character or more
    ck_outbox_event_payload, a JSON object
    ix_outbox_event_waiting (sequence) where published_at is null
    ix_outbox_event_published_at (published_at) where published_at is not null
The class creates no schema: the schema belongs to its service.

### <a id="k03"></a>K03: Tests: the PostgreSQL outbox store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/tests/storage/postgres/conftest.py`
- `backend/shared/outbox/tests/storage/postgres/helpers.py`
- `backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_transactions.py`
- `backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_batches.py`
- `backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_deletion.py`
- `backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_plans.py`
- `backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_failures.py`
- `backend/shared/outbox/tests/storage/sqlite/conftest.py`
- `backend/shared/outbox/tests/storage/sqlite/helpers.py`
- `backend/shared/outbox/tests/storage/sqlite/test_sqlite_outbox.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/outbox/tests/storage/postgres` reports no error but the import of modules the interface names and no task has written yet, `uv run ruff check backend/shared/outbox/tests/storage/postgres` passes, and the three SQLite test files are deleted.

**Brief:**

Write the tests of PostgresOutboxStore against a real PostgreSQL server, and delete the three SQLite test files you own (backend/shared/outbox/tests/storage/sqlite/), after carrying over the behaviours that still apply. Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md, D596 (docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md). Code rules: AGENT.md (Tests, Typing, File shape: one Test class per file, five files in a folder, no nested function, no mock library).

conftest.py gives the fixtures store (on outbox_database.url and schema, closed after the test) and connection (opened by the store, with the outbox table and a synthetic customers table in the schema, released after the test). helpers.py builds envelopes and writes the synthetic change.

- Transactions (criteria 1 and 2): a change and its event rolled back leave neither; committed, they leave the change and exactly one event; an event is invisible to another connection until the commit; add never commits; an event added through an ASYNCHRONOUS SQLAlchemy connection, with await connection.run_sync(store.add, envelope) on create_async_engine(outbox_database.url), is in the transaction of that connection, in both the commit and the rollback case; create_table twice is harmless, and so is create_table from two threads at once on an empty schema; a waiting event is still there for a new store. The envelope read back equals the one written: ids, occurred_at to the microsecond, nested payload.
- Batches: pending returns the waiting events in write order and never more than limit; mark_published marks exactly the sequences given, in ONE statement whatever their number (StatementRecorder), and leaves a waiting event with a LOWER sequence untouched (a transaction can commit after a later one was published, so a range would lose its event); an unknown or already published sequence raises; mark_published does not commit; lock is True for one connection and False for a second one until the first commits or is released; two schemas have two separate locks.
- Deletion (criterion 6): with published_at and occurred_at set 8 days back by SQL, the published event is deleted and the waiting one of the same age stays; one published 6 days ago stays with retention_days=7; the number deleted is returned.
- Plans: on a table of 20,000 published rows (insert from generate_series) and 10 waiting ones, after ANALYZE, the plan of pending uses ix_outbox_event_waiting, the plan of mark_published uses outbox_event_pkey, and the plan of delete_published for a few old rows uses ix_outbox_event_published_at (StatementRecorder.explain).
- Failures: SEOutboxStoreError for an unreachable server (a closed local port), a malformed URL, a schema that does not exist and a duplicate event_id; no log record and no text of the raised error or of its cause holds the payload or the password of the URL.

K01 writes the test support in parallel, and the modules of erp_outbox named below are not written yet: an import error on them is the only one expected at collection.

Interface (the tests and the code meet on it): TEST SUPPORT

backend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:

class OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable
    url: str  # postgresql+psycopg://erp_test@127.0.0.1:&lt;port>/erp_test once initialised
    def create_schema(self) -> str  # a new empty schema, committed
    def drop_schema(self, schema: str) -> None  # with CASCADE

backend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:

class StatementRecorder:
    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them
    def __init__(self) -> None
    def attach(self, engine: sqlalchemy.Engine) -> None
    def detach(self) -> None
    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters

Fixtures of backend/shared/outbox/tests/conftest.py:
    outbox_database -> Iterator[OutboxDatabase]  # session scope
    schema -> Iterator[str]  # function scope, a new schema dropped after the test

TABLE

erp_outbox.storage.outbox_event.outbox_event:
class OutboxEvent(NamedTuple):
    sequence: int
    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope

erp_outbox.storage.outbox_event.outbox_event_table:
class OutboxEventTable:
    NAME: ClassVar[str] = "outbox_event"
    schema: str
    metadata: sqlalchemy.MetaData
    table: sqlalchemy.Table  # columns sequence, event_id, event_type, company_id, occurred_at, payload, published_at
    def __init__(self, schema: str) -> None
Indexes: outbox_event_pkey (sequence), outbox_event_event_id_key (event_id), ix_outbox_event_waiting (sequence, where published_at is null), ix_outbox_event_published_at (published_at, where published_at is not null).

STORE

erp_outbox.storage.outbox:
class OutboxStore[ConnectionT](ABC):  # every method is abstract
    def connect(self) -> ConnectionT
    def disconnect(self, connection: ConnectionT) -> None
    def create_table(self, connection: ConnectionT) -> None
    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None
    def lock(self, connection: ConnectionT) -> bool
    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]
    def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None
    def delete_published(self, connection: ConnectionT, retention_days: int) -> int
    def commit(self, connection: ConnectionT) -> None
    def close(self) -> None

erp_outbox.storage.postgres.postgres_outbox:
class PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):
    engine: sqlalchemy.Engine  # pooled, lazy: no connection is opened before connect()
    schema: str
    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None
        # takes postgresql:// and postgresql+psycopg://, always runs on psycopg 3
Behaviour:
    connect: a pooled connection whose transactions the caller commits
    disconnect: drops what was not committed and gives the connection back to the pool; never raises
    create_table: creates the table and its indexes when missing, and commits; safe from two connections at once; creates no schema
    add: one insert in the caller's open transaction; never commits or rolls back
    lock: takes the relay lock of this schema until the end of the transaction, without waiting; False when another connection holds it
    pending: at most limit waiting events, by sequence
    mark_published: one UPDATE of exactly these sequences, published_at from the clock of the database; does not commit; raises when one of them is unknown or already published
    delete_published: one DELETE of the events published more than retention_days ago; returns their number; does not commit
    commit: commits the transaction of the connection
    close: releases the pool
Every method but disconnect and close, and the constructor for a malformed URL, raises SEOutboxStoreError (erp_models.exceptions.errors) when the database refuses.

RELAY

erp_outbox.service.outbox_relay.outbox_relay:
class OutboxRelay[ConnectionT](Runnable):
    BATCH_SIZE: ClassVar[int] = 1000
    RETENTION_DAYS: ClassVar[int] = 7
    store: OutboxStore[ConnectionT]
    publisher: Publisher  # erp_outbox.storage.publisher.publisher.Publisher, unchanged
    batch_size: int
    retention_days: int
    connection: Optional[ConnectionT]  # None until initialize() and after close()
    published_count: int  # events published, marked and committed by run()
    deleted_count: int  # old published events deleted by run()
    def __init__(self, store: OutboxStore[ConnectionT], publisher: Publisher, batch_size: int = BATCH_SIZE, retention_days: int = RETENTION_DAYS, logger: Optional[Logger] = None) -> None
    def initialize(self) -> None  # connect, then create_table; raises SEOutboxStoreError
    def run(self) -> None  # one batch; raises SEOutboxStoreError
    def close(self) -> None  # disconnects; does not close the store

erp_outbox.service.factories.relay:
class RelayFactory(RunnableFactory[OutboxRelay])  # abstract, unchanged

erp_outbox.service.factories.postgres.postgres_relay:
class PostgresRelayFactory(RelayFactory):
    store: PostgresOutboxStore  # one for every relay of the factory, so that its pool is shared
    publisher: Publisher
    batch_size: int
    retention_days: int
    def __init__(self, database_url: str, schema: str, publisher: Publisher, batch_size: int = OutboxRelay.BATCH_SIZE, retention_days: int = OutboxRelay.RETENTION_DAYS, logger: Optional[Logger] = None) -> None
    def create(self) -> OutboxRelay  # a new relay, not yet initialised

### <a id="k04"></a>K04: Tests: the outbox relay and its PostgreSQL factory

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/tests/service/outbox_relay/conftest.py`
- `backend/shared/outbox/tests/service/outbox_relay/helpers.py`
- `backend/shared/outbox/tests/service/outbox_relay/outbox_relay_write_then_stop.py`
- `backend/shared/outbox/tests/service/outbox_relay/test_outbox_relay.py`
- `backend/shared/outbox/tests/service/outbox_relay/test_outbox_relay_batches.py`
- `backend/shared/outbox/tests/service/outbox_relay/test_outbox_relay_together.py`
- `backend/shared/outbox/tests/service/refusing_publisher/refusing_publisher.py`
- `backend/shared/outbox/tests/service/unmarkable/unmarkable.py`
- `backend/shared/outbox/tests/service/waiting_publisher/waiting_publisher.py`
- `backend/shared/outbox/tests/service/factories/postgres/test_postgres_relay.py`
- `backend/shared/outbox/tests/service/factories/sqlite/test_sqlite_relay.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/outbox/tests/service` reports no error but the import of modules the interface names and no task has written yet, `uv run ruff check backend/shared/outbox/tests/service` passes, and no file of that folder imports sqlite3.

**Brief:**

Move the tests of the relay and of its factory from SQLite to a real PostgreSQL server, and add the batch, the lock and the deletion. Specifications: the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md (one relay publishes at a time, the order, the 7 days), D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the performance measures (docs/specs/05-non-functional/performance.md). Code rules: AGENT.md (Tests, Typing, File shape: one class per file, five files in a folder, no nested function, no mock library).

- test_outbox_relay.py keeps each behaviour it has today, on PostgresOutboxStore: every event once and in write order, a second execute publishes nothing new, an event written before a stop of the process is published after the restart (outbox_relay_write_then_stop.py now takes the URL and the schema as its two arguments, and keeps loading helpers.py by path), a rolled back change publishes nothing, a refused publish stops the pass and stays waiting, a stop between the publish and the mark publishes the event again later (UnmarkableStore now extends PostgresOutboxStore and takes sequences), an unreachable server raises SEOutboxStoreError and closes safely. Add: when the SECOND of three events is refused, the first one is marked and committed, and the two others leave in order at the next pass. For that test, RefusingPublisher of backend/shared/outbox/tests/service/refusing_publisher/refusing_publisher.py takes an optional first_accepted: int = 0, before its logger argument: it accepts its first first_accepted calls, refuses the next refusals ones, then accepts every call. With the default, it behaves as today.
- test_outbox_relay_batches.py (criteria 4 and 6): with batch_size=1000, a pass over 10 events and a pass over 1,000 events run the same number of statements (StatementRecorder on store.engine); a pass publishes at most batch_size events and the next pass takes the rest in order; the defaults are 1000 events and 7 days; a pass deletes an event published 8 days ago, never a waiting one of the same age, and counts it in deleted_count.
- test_outbox_relay_together.py (criterion 3): WaitingPublisher records like RecordingPublisher but waits on a threading.Event before it returns from its first publish, with a timeout so that a failing test never hangs. While a first relay waits inside its batch in a thread, a second relay runs, publishes nothing and returns without waiting; once the first one is released, every event was published exactly once. Also: two threads that each run passes until nothing waits, over 200 events in small batches, publish each event exactly once; and a second relay takes over when the first one stops before its commit.
- test_postgres_relay.py: create() gives an OutboxRelay not yet initialised, two calls give two relays that share one store, the relay publishes what waits in that schema and nothing of another schema, the batch size and the delay reach the relay, the abstract RelayFactory cannot be built, and no log record holds the password of the URL. Delete backend/shared/outbox/tests/service/factories/sqlite/test_sqlite_relay.py.

K01 writes the test support in parallel, and the modules of erp_outbox named below are not written yet: an import error on them is the only one expected at collection.

Interface (the tests and the code meet on it): TEST SUPPORT

backend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:

class OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable
    url: str  # postgresql+psycopg://erp_test@127.0.0.1:&lt;port>/erp_test once initialised
    def create_schema(self) -> str  # a new empty schema, committed
    def drop_schema(self, schema: str) -> None  # with CASCADE

backend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:

class StatementRecorder:
    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them
    def __init__(self) -> None
    def attach(self, engine: sqlalchemy.Engine) -> None
    def detach(self) -> None
    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters

Fixtures of backend/shared/outbox/tests/conftest.py:
    outbox_database -> Iterator[OutboxDatabase]  # session scope
    schema -> Iterator[str]  # function scope, a new schema dropped after the test

TABLE

erp_outbox.storage.outbox_event.outbox_event:
class OutboxEvent(NamedTuple):
    sequence: int
    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope

erp_outbox.storage.outbox_event.outbox_event_table:
class OutboxEventTable:
    NAME: ClassVar[str] = "outbox_event"
    schema: str
    metadata: sqlalchemy.MetaData
    table: sqlalchemy.Table  # columns sequence, event_id, event_type, company_id, occurred_at, payload, published_at
    def __init__(self, schema: str) -> None
Indexes: outbox_event_pkey (sequence), outbox_event_event_id_key (event_id), ix_outbox_event_waiting (sequence, where published_at is null), ix_outbox_event_published_at (published_at, where published_at is not null).

STORE

erp_outbox.storage.outbox:
class OutboxStore[ConnectionT](ABC):  # every method is abstract
    def connect(self) -> ConnectionT
    def disconnect(self, connection: ConnectionT) -> None
    def create_table(self, connection: ConnectionT) -> None
    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None
    def lock(self, connection: ConnectionT) -> bool
    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]
    def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None
    def delete_published(self, connection: ConnectionT, retention_days: int) -> int
    def commit(self, connection: ConnectionT) -> None
    def close(self) -> None

erp_outbox.storage.postgres.postgres_outbox:
class PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):
    engine: sqlalchemy.Engine  # pooled, lazy: no connection is opened before connect()
    schema: str
    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None
        # takes postgresql:// and postgresql+psycopg://, always runs on psycopg 3
Behaviour:
    connect: a pooled connection whose transactions the caller commits
    disconnect: drops what was not committed and gives the connection back to the pool; never raises
    create_table: creates the table and its indexes when missing, and commits; safe from two connections at once; creates no schema
    add: one insert in the caller's open transaction; never commits or rolls back
    lock: takes the relay lock of this schema until the end of the transaction, without waiting; False when another connection holds it
    pending: at most limit waiting events, by sequence
    mark_published: one UPDATE of exactly these sequences, published_at from the clock of the database; does not commit; raises when one of them is unknown or already published
    delete_published: one DELETE of the events published more than retention_days ago; returns their number; does not commit
    commit: commits the transaction of the connection
    close: releases the pool
Every method but disconnect and close, and the constructor for a malformed URL, raises SEOutboxStoreError (erp_models.exceptions.errors) when the database refuses.

RELAY

erp_outbox.service.outbox_relay.outbox_relay:
class OutboxRelay[ConnectionT](Runnable):
    BATCH_SIZE: ClassVar[int] = 1000
    RETENTION_DAYS: ClassVar[int] = 7
    store: OutboxStore[ConnectionT]
    publisher: Publisher  # erp_outbox.storage.publisher.publisher.Publisher, unchanged
    batch_size: int
    retention_days: int
    connection: Optional[ConnectionT]  # None until initialize() and after close()
    published_count: int  # events published, marked and committed by run()
    deleted_count: int  # old published events deleted by run()
    def __init__(self, store: OutboxStore[ConnectionT], publisher: Publisher, batch_size: int = BATCH_SIZE, retention_days: int = RETENTION_DAYS, logger: Optional[Logger] = None) -> None
    def initialize(self) -> None  # connect, then create_table; raises SEOutboxStoreError
    def run(self) -> None  # one batch; raises SEOutboxStoreError
    def close(self) -> None  # disconnects; does not close the store

erp_outbox.service.factories.relay:
class RelayFactory(RunnableFactory[OutboxRelay])  # abstract, unchanged

erp_outbox.service.factories.postgres.postgres_relay:
class PostgresRelayFactory(RelayFactory):
    store: PostgresOutboxStore  # one for every relay of the factory, so that its pool is shared
    publisher: Publisher
    batch_size: int
    retention_days: int
    def __init__(self, database_url: str, schema: str, publisher: Publisher, batch_size: int = OutboxRelay.BATCH_SIZE, retention_days: int = OutboxRelay.RETENTION_DAYS, logger: Optional[Logger] = None) -> None
    def create(self) -> OutboxRelay  # a new relay, not yet initialised

### <a id="k05"></a>K05: Tests: the usage event writer on PostgreSQL, and no sqlite3 left in backend/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/tests/conftest.py`
- `backend/shared/metering/tests/storage/usage_event/test_usage_event_writer.py`
- `backend/shared/metering/tests/storage/usage_event/usage_event_thread_outbox.py`
- `backend/shared/metering/tests/boundary/test_no_sqlite.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/shared/metering/tests` reports no error but the import of modules the interface names and no task has written yet, `uv run ruff check backend/shared/metering/tests` passes, and no test file of erp_metering imports sqlite3.

**Brief:**

Move the tests of erp_metering from SQLite to the PostgreSQL outbox (acceptance criterion 7), and write the test that no sqlite3 import is left (criterion 8). Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md. Code rules: AGENT.md (Tests, Typing, File shape: one class per file, no nested function, no mock library).

- conftest.py: keep every fixture name, since the tests of backend/shared/metering/tests/service/metering/metering_client use them and do not change. Add outbox_database (session scope, an OutboxDatabase started and closed once) and schema (function scope). outbox_writer is now a PostgresOutboxStore on outbox_database.url and schema, with its table created, closed after the test. outbox_events still gives a callable that returns the waiting envelopes: [event.envelope for event in store.pending(connection, 1000)], ending its transaction after each read so that the next call sees what was written since, and releasing its connection before the schema is dropped.
- test_usage_event_writer.py: keep the three behaviours it has (one envelope of type metering.usage, the payload read back as an equal UsageEvent, two writes with two ids) on PostgresOutboxStore. Add: the row is in the table outbox_event of the schema; an unreachable server raises SEMeteringUsageEventNotWrittenError, whose cause is an SEOutboxStoreError; a failed write leaves no event and holds no connection of the pool (engine.pool.checkedout() is 0); no log record holds the cost; the database work runs outside the thread of the event loop, so that a slow database never blocks the service.
- usage_event_thread_outbox.py holds the one helper class of that last test: ThreadRecordingOutbox(PostgresOutboxStore), whose add keeps threading.get_ident() in thread_ids, then calls the real add.
- test_no_sqlite.py reads with ast every .py file under backend/ (installed or generated folders left out: .venv, __pycache__, build, dist) and fails on an import of sqlite3 or of a module below it, in src/ and in tests/. It also fails when a class named SqliteOutboxStore or SqliteRelayFactory is defined there. Check on a file written in tmp_path that the reader finds a breach, for both import forms.

The modules of the interface below are written by other tasks: an import error on them is the only one expected at collection.

Interface (the tests and the code meet on it): TEST SUPPORT

backend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:

class OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable
    url: str  # "" until initialize(), then postgresql+psycopg://erp_test@127.0.0.1:&lt;port>/erp_test
    def __init__(self, logger: Optional[Logger] = None) -> None
    def initialize(self) -> None
    def close(self) -> None
    def create_schema(self) -> str  # a new empty schema, committed
    def drop_schema(self, schema: str) -> None  # with CASCADE

STORE, as the writer and its tests use it

erp_outbox.storage.outbox_event.outbox_event:
class OutboxEvent(NamedTuple):
    sequence: int
    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope

erp_outbox.storage.outbox:
class OutboxStore[ConnectionT](ABC):
    def connect(self) -> ConnectionT  # raises SEOutboxStoreError
    def disconnect(self, connection: ConnectionT) -> None  # drops what was not committed, never raises
    def create_table(self, connection: ConnectionT) -> None  # commits
    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None  # never commits; raises SEOutboxStoreError
    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]
    def commit(self, connection: ConnectionT) -> None  # raises SEOutboxStoreError
    def close(self) -> None  # releases the pool
    # also lock, mark_published and delete_published, which the writer does not call

erp_outbox.storage.postgres.postgres_outbox:
class PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):
    engine: sqlalchemy.Engine
    schema: str
    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None

WRITER

backend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py, imported as erp_metering.storage.usage_event.usage_event_writer:

class UsageEventWriter:
    outbox: OutboxStore[sqlalchemy.Connection]
    def __init__(self, outbox: OutboxStore[sqlalchemy.Connection], logger: Optional[Logger] = None) -> None
    async def write(self, event: UsageEvent) -> None
        # one EventEnvelope of type UsageEvent.EVENT_TYPE, in its own committed transaction, its database work run in a worker thread
        # raises SEMeteringUsageEventNotWrittenError (erp_models.exceptions.errors) from the SEOutboxStoreError

### <a id="k06"></a>K06: The SQLAlchemy table outbox_event

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01), [K02](#k02) | [K07](#k07) |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/src/erp_outbox/storage/outbox_event/__init__.py`
- `backend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event.py`
- `backend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event_table.py`

**Done when:** `uv run --all-packages pytest backend/shared/outbox/tests/storage/outbox_event backend/shared/outbox/tests/outbox_database -n 2` passes with no test skipped, and `uv run --all-packages mypy backend/shared/outbox/src`, `uv run ruff check backend/shared/outbox/src` and `uv run pytest tests/conventions -n 2` pass.

**Brief:**

Write the SQLAlchemy table outbox_event of erp_outbox, exactly as the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md gives it, and the data holder of one waiting event. Decisions: D596 (docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), D409 (docs/specs/06-decisions/technical/d409-storage-choices.md). Code rules: AGENT.md.

- Each service has this table in its own schema, so OutboxEventTable takes the schema and builds its MetaData and its Table in the constructor. Nothing sits at module level.
- Use the columns, types, keys, checks, partial indexes and names of the interface, and no other index or column. sequence is Identity(always=True) on BigInteger, the moments are DateTime(timezone=True), the payload is the JSONB of the postgresql dialect.
- The class creates no schema: a service owns its schema.
- OutboxEvent is a NamedTuple, not a Pydantic model: the models of erp_models belong to T1.53 during this ticket, and this row never leaves the library. Its sequence is the primary key with which the store marks a batch.
- Google docstrings with every attribute listed, import group comments, Optional and List of typing, no Any and no object.

Add no dependency: sqlalchemy is already in backend/shared/outbox/pyproject.toml.

Interface (the tests and the code meet on it): TEST SUPPORT

backend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:

class OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable
    url: str  # postgresql+psycopg://erp_test@127.0.0.1:&lt;port>/erp_test once initialised
    def create_schema(self) -> str  # a new empty schema, committed
    def drop_schema(self, schema: str) -> None  # with CASCADE

Fixtures of backend/shared/outbox/tests/conftest.py:
    outbox_database -> Iterator[OutboxDatabase]  # session scope
    schema -> Iterator[str]  # function scope, a new schema dropped after the test

TABLE

backend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event.py, imported as erp_outbox.storage.outbox_event.outbox_event:

class OutboxEvent(NamedTuple):
    sequence: int  # the key of the row, the order of writing
    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope

backend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event_table.py, imported as erp_outbox.storage.outbox_event.outbox_event_table:

class OutboxEventTable:
    NAME: ClassVar[str] = "outbox_event"
    schema: str
    metadata: sqlalchemy.MetaData  # holds this table only
    table: sqlalchemy.Table  # &lt;schema>.outbox_event
    def __init__(self, schema: str) -> None

Columns of table, in order:
    sequence BIGINT, GENERATED ALWAYS AS IDENTITY, primary key
    event_id TEXT NOT NULL
    event_type TEXT NOT NULL
    company_id TEXT NOT NULL
    occurred_at TIMESTAMP WITH TIME ZONE NOT NULL
    payload JSONB NOT NULL
    published_at TIMESTAMP WITH TIME ZONE NULL
Names of its keys, constraints and indexes:
    outbox_event_pkey (sequence)
    outbox_event_event_id_key, unique (event_id)
    ck_outbox_event_event_type, 1 character or more
    ck_outbox_event_payload, a JSON object
    ix_outbox_event_waiting (sequence) where published_at is null
    ix_outbox_event_published_at (published_at) where published_at is not null
The class creates no schema: the schema belongs to its service.

### <a id="k07"></a>K07: The PostgreSQL outbox store, its relay and its factory, in the place of SQLite

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K01](#k01), [K03](#k03), [K04](#k04), [K06](#k06) | [K08](#k08), [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/src/erp_outbox/storage/outbox.py`
- `backend/shared/outbox/src/erp_outbox/storage/postgres/__init__.py`
- `backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py`
- `backend/shared/outbox/src/erp_outbox/storage/sqlite/__init__.py`
- `backend/shared/outbox/src/erp_outbox/storage/sqlite/sqlite_outbox.py`
- `backend/shared/outbox/src/erp_outbox/service/outbox_relay/outbox_relay.py`
- `backend/shared/outbox/src/erp_outbox/service/factories/postgres/__init__.py`
- `backend/shared/outbox/src/erp_outbox/service/factories/postgres/postgres_relay.py`
- `backend/shared/outbox/src/erp_outbox/service/factories/sqlite/__init__.py`
- `backend/shared/outbox/src/erp_outbox/service/factories/sqlite/sqlite_relay.py`

**Done when:** `uv run --all-packages pytest backend/shared/outbox/tests -n 2` passes with no test skipped, `uv run --all-packages mypy backend/shared/outbox/src backend/shared/metering/src`, `uv run ruff check backend/shared/outbox` and `uv run pytest tests/conventions -n 2` pass, and no file of backend/shared/outbox/src names sqlite.

**Brief:**

Replace the SQLite outbox of erp_outbox with a PostgreSQL store on SQLAlchemy, its relay and its factory, and delete the two sqlite folders of src (SqliteOutboxStore and SqliteRelayFactory are removed, with no alias left). It is one task because the abstract store changes and the relay and the factory follow it. Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md: the same transaction as the change, SQLAlchemy, optimised queries, no SQLAlchemy class outside the storage layer), the sections 'The outbox, in every schema' and 'Speed and scale' of docs/specs/03-technical/data-model/README.md, D596 (docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), the performance measures (docs/specs/05-non-functional/performance.md). Code rules: AGENT.md, and the exception-and-log-messages skill for each raise and log.

Store:
- The engine is built in the constructor with create_engine, its driver set to postgresql+psycopg, pool_pre_ping=True, hide_parameters=True (without it the text of a SQLAlchemy error quotes the payload), isolation_level READ COMMITTED (the batch must be read in a snapshot taken AFTER the lock) and connect_args prepare_threshold None (a pooler in transaction mode stands before PostgreSQL). Do not keep the URL in an attribute, and never log it: it may hold a password.
- Write the statements with SQLAlchemy expressions on OutboxEventTable(schema).table, never as SQL text.
- lock uses pg_try_advisory_xact_lock through func, so the lock ends with the transaction, as the data model asks. Its key is a signed 64-bit number computed from a SHA-256 of the schema and the table name, so that each service has its own; never use Python's hash(), which changes with each process.
- create_table takes a waiting advisory lock of the transaction with another key, then metadata.create_all with checkfirst, then commits: two relays may start at once, and a limited database user whose table already exists only reads the catalogue.
- mark_published updates exactly the sequences given that are still waiting, in one statement with one array parameter, and raises when the number of rows differs. NEVER mark a range up to the last sequence: a transaction with a lower sequence may commit later, and its event would be lost.
- published_at and the age of the deletion come from the clock of the database (now()).
- pending rebuilds each EventEnvelope from its columns.
- add works on any synchronous SQLAlchemy connection, so that an asynchronous service calls await connection.run_sync(store.add, envelope). Say so in its Notes, and that after a refused add PostgreSQL only accepts a rollback.
- Catch SQLAlchemyError, log type(error).__name__ at ERROR, raise SEOutboxStoreError from it. disconnect logs a WARNING and never raises.

Relay, one batch per run(): lock; when another relay has it, end the transaction, log it at INFO and return, with nothing read or deleted; read at most batch_size events; publish them in order and stop at the first SEOutboxPublishError with the WARNING there is today; mark what was published, in one statement; commit; only then add to published_count. Then, in a transaction of its own so that a failed deletion never undoes the marks, delete the events published more than retention_days ago and commit. The relay does not loop, retry or wait: the service schedules the passes, and runs another one when published_count reached batch_size. Update the Notes of the class: one relay at a time, the order kept, and at least once when a relay fails, when the events of its whole batch may leave again. The relay and the factory import nothing of SQLAlchemy.

Factory: one PostgresOutboxStore for all its relays, built in its constructor. Do not pass the logger to the classes it builds: each makes its own.

Add no dependency, and change neither backend/models nor backend/devops (T1.53 owns them).

Interface (the tests and the code meet on it): TEST SUPPORT

backend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:

class OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable
    url: str  # postgresql+psycopg://erp_test@127.0.0.1:&lt;port>/erp_test once initialised
    def create_schema(self) -> str  # a new empty schema, committed
    def drop_schema(self, schema: str) -> None  # with CASCADE

backend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:

class StatementRecorder:
    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them
    def __init__(self) -> None
    def attach(self, engine: sqlalchemy.Engine) -> None
    def detach(self) -> None
    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters

Fixtures of backend/shared/outbox/tests/conftest.py:
    outbox_database -> Iterator[OutboxDatabase]  # session scope
    schema -> Iterator[str]  # function scope, a new schema dropped after the test

TABLE

erp_outbox.storage.outbox_event.outbox_event:
class OutboxEvent(NamedTuple):
    sequence: int
    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope

erp_outbox.storage.outbox_event.outbox_event_table:
class OutboxEventTable:
    NAME: ClassVar[str] = "outbox_event"
    schema: str
    metadata: sqlalchemy.MetaData
    table: sqlalchemy.Table  # columns sequence, event_id, event_type, company_id, occurred_at, payload, published_at
    def __init__(self, schema: str) -> None
Indexes: outbox_event_pkey (sequence), outbox_event_event_id_key (event_id), ix_outbox_event_waiting (sequence, where published_at is null), ix_outbox_event_published_at (published_at, where published_at is not null).

STORE

erp_outbox.storage.outbox:
class OutboxStore[ConnectionT](ABC):  # every method is abstract
    def connect(self) -> ConnectionT
    def disconnect(self, connection: ConnectionT) -> None
    def create_table(self, connection: ConnectionT) -> None
    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None
    def lock(self, connection: ConnectionT) -> bool
    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]
    def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None
    def delete_published(self, connection: ConnectionT, retention_days: int) -> int
    def commit(self, connection: ConnectionT) -> None
    def close(self) -> None

erp_outbox.storage.postgres.postgres_outbox:
class PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):
    engine: sqlalchemy.Engine  # pooled, lazy: no connection is opened before connect()
    schema: str
    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None
        # takes postgresql:// and postgresql+psycopg://, always runs on psycopg 3
Behaviour:
    connect: a pooled connection whose transactions the caller commits
    disconnect: drops what was not committed and gives the connection back to the pool; never raises
    create_table: creates the table and its indexes when missing, and commits; safe from two connections at once; creates no schema
    add: one insert in the caller's open transaction; never commits or rolls back
    lock: takes the relay lock of this schema until the end of the transaction, without waiting; False when another connection holds it
    pending: at most limit waiting events, by sequence
    mark_published: one UPDATE of exactly these sequences, published_at from the clock of the database; does not commit; raises when one of them is unknown or already published
    delete_published: one DELETE of the events published more than retention_days ago; returns their number; does not commit
    commit: commits the transaction of the connection
    close: releases the pool
Every method but disconnect and close, and the constructor for a malformed URL, raises SEOutboxStoreError (erp_models.exceptions.errors) when the database refuses.

RELAY

erp_outbox.service.outbox_relay.outbox_relay:
class OutboxRelay[ConnectionT](Runnable):
    BATCH_SIZE: ClassVar[int] = 1000
    RETENTION_DAYS: ClassVar[int] = 7
    store: OutboxStore[ConnectionT]
    publisher: Publisher  # erp_outbox.storage.publisher.publisher.Publisher, unchanged
    batch_size: int
    retention_days: int
    connection: Optional[ConnectionT]  # None until initialize() and after close()
    published_count: int  # events published, marked and committed by run()
    deleted_count: int  # old published events deleted by run()
    def __init__(self, store: OutboxStore[ConnectionT], publisher: Publisher, batch_size: int = BATCH_SIZE, retention_days: int = RETENTION_DAYS, logger: Optional[Logger] = None) -> None
    def initialize(self) -> None  # connect, then create_table; raises SEOutboxStoreError
    def run(self) -> None  # one batch; raises SEOutboxStoreError
    def close(self) -> None  # disconnects; does not close the store

erp_outbox.service.factories.relay:
class RelayFactory(RunnableFactory[OutboxRelay])  # abstract, unchanged

erp_outbox.service.factories.postgres.postgres_relay:
class PostgresRelayFactory(RelayFactory):
    store: PostgresOutboxStore  # one for every relay of the factory, so that its pool is shared
    publisher: Publisher
    batch_size: int
    retention_days: int
    def __init__(self, database_url: str, schema: str, publisher: Publisher, batch_size: int = OutboxRelay.BATCH_SIZE, retention_days: int = OutboxRelay.RETENTION_DAYS, logger: Optional[Logger] = None) -> None
    def create(self) -> OutboxRelay  # a new relay, not yet initialised

### <a id="k08"></a>K08: The usage event writer of erp_metering on the PostgreSQL outbox

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K07](#k07) | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py`

**Done when:** `uv run --all-packages pytest backend/shared/metering/tests backend/shared/outbox/tests -n 2` passes with no test skipped (test_no_sqlite.py included), and `uv run --all-packages mypy backend/shared/metering/src`, `uv run ruff check backend/shared/metering` and `uv run pytest tests/conventions tests/layout -n 2` pass.

**Brief:**

Move UsageEventWriter of erp_metering from sqlite3 to the PostgreSQL outbox store. Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md. Code rules: AGENT.md, and the exception-and-log-messages skill for each raise and log.

- The outbox is typed OutboxStore[Connection], with Connection of sqlalchemy, which backend/shared/metering/pyproject.toml already lists. Remove the sqlite3 import.
- The private helper that stores one envelope opens a connection with outbox.connect(), adds the event, commits with outbox.commit(connection) and always releases with outbox.disconnect(connection), which drops what was not committed. The store raises only SEOutboxStoreError, so nothing else is caught.
- write runs that helper with asyncio.to_thread: the store is synchronous and now talks to a server over the network, so calling it directly would block the event loop of the service.
- Keep the rest: SEMeteringUsageEventNotWrittenError raised from the cause, the logs with the ids only and never the cost, the class and method docstrings brought up to date.

Change nothing else: MeteringClient only receives the writer. Add no dependency.

Interface (the tests and the code meet on it): TEST SUPPORT

backend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:

class OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable
    url: str  # "" until initialize(), then postgresql+psycopg://erp_test@127.0.0.1:&lt;port>/erp_test
    def __init__(self, logger: Optional[Logger] = None) -> None
    def initialize(self) -> None
    def close(self) -> None
    def create_schema(self) -> str  # a new empty schema, committed
    def drop_schema(self, schema: str) -> None  # with CASCADE

STORE, as the writer and its tests use it

erp_outbox.storage.outbox_event.outbox_event:
class OutboxEvent(NamedTuple):
    sequence: int
    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope

erp_outbox.storage.outbox:
class OutboxStore[ConnectionT](ABC):
    def connect(self) -> ConnectionT  # raises SEOutboxStoreError
    def disconnect(self, connection: ConnectionT) -> None  # drops what was not committed, never raises
    def create_table(self, connection: ConnectionT) -> None  # commits
    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None  # never commits; raises SEOutboxStoreError
    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]
    def commit(self, connection: ConnectionT) -> None  # raises SEOutboxStoreError
    def close(self) -> None  # releases the pool
    # also lock, mark_published and delete_published, which the writer does not call

erp_outbox.storage.postgres.postgres_outbox:
class PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):
    engine: sqlalchemy.Engine
    schema: str
    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None

WRITER

backend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py, imported as erp_metering.storage.usage_event.usage_event_writer:

class UsageEventWriter:
    outbox: OutboxStore[sqlalchemy.Connection]
    def __init__(self, outbox: OutboxStore[sqlalchemy.Connection], logger: Optional[Logger] = None) -> None
    async def write(self, event: UsageEvent) -> None
        # one EventEnvelope of type UsageEvent.EVENT_TYPE, in its own committed transaction, its database work run in a worker thread
        # raises SEMeteringUsageEventNotWrittenError (erp_models.exceptions.errors) from the SEOutboxStoreError

### <a id="k09"></a>K09: README and graph of erp_outbox, and the pages that point to its factory

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K07](#k07) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/outbox/README.md`
- `backend/shared/outbox/.graphify/**`
- `backend/shared/lifecycle/README.md`
- `backend/shared/README.md`
- `backend/shared/testing/README.md`
- `backend/shared/testing/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/outbox` has run, `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/outbox` and `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/lifecycle` print nothing, and neither README names a SQLite class or links to a removed file.

**Brief:**

Bring the README of erp_outbox up to date with the PostgreSQL store, redraw its graph, and repair the pages that name the SQLite classes. Use the readme skill (TKT-29, docs/harness/rules/tkt-29.md). Sources: the code of backend/shared/outbox/src, D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), D596 (docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md. Write in plain British English, without em dashes, and state nothing the code or these pages do not show.

backend/shared/outbox/README.md:
- The badge, the status note (built by T0.10, moved to PostgreSQL by T1.54), the Mermaid diagram, the structure, the usage example, the list of what is not built yet and the testing section no longer speak of SQLite.
- How it works: the table outbox_event in the schema of each service, created by the store when it is missing, while the schema itself belongs to the service; add in the transaction of the change, and for an asynchronous service await connection.run_sync(store.add, envelope); one relay at a time through a lock held for the transaction of each batch; one batch of at most 1,000 events per pass, marked in one statement; the events published more than 7 days ago deleted after the batch; another pass to schedule when the batch was full; at least once when a relay fails.
- The database URL may hold a password: it is never logged, and neither is a payload.
- Testing: the command is uv run --all-packages pytest backend/shared/outbox/tests -n 2. The tests start a real PostgreSQL server from the image pinned in infra/compose/compose.yaml with Docker, and fail when it cannot start.
- The text under the graph names the most connected nodes of the NEW graph report.

backend/shared/lifecycle/README.md: its example of a factory links to the SQLite factory, which is removed. Link to PostgresRelayFactory in backend/shared/outbox/src/erp_outbox/service/factories/postgres/postgres_relay.py. Change nothing else there.

backend/shared/README.md: change only what is no longer true of erp_outbox, if anything. The graphs of backend and backend/shared belong to no task: the integration redraws them.

Also update backend/shared/testing/README.md and its graph for the new class PostgresContainer, which starts PostgreSQL with Docker.

### <a id="k10"></a>K10: README and graph of erp_metering

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K08](#k08) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/README.md`
- `backend/shared/metering/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/metering` has run and `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/metering` prints nothing.

**Brief:**

Bring the README of erp_metering up to date with the PostgreSQL outbox and redraw its graph. Use the readme skill (TKT-29, docs/harness/rules/tkt-29.md). Sources: backend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py, D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md. Write in plain British English, without em dashes, and state nothing the code or these pages do not show.

- Status note: T1.54 moves the usage events to the PostgreSQL outbox.
- Step 'Emit' of How it works: the event is written to the table outbox_event of the service's schema, in a transaction of its own, from a worker thread so that the event loop is never blocked; an event that cannot be written raises SEMeteringUsageEventNotWrittenError.
- Testing: the command is uv run --all-packages pytest backend/shared/metering/tests -n 2. The outbox of the tests is a real PostgreSQL server, started by the test support of backend/shared/outbox/tests/outbox_database with Docker.
- The text under the graph names the most connected nodes of the NEW graph report.
- Change nothing of the sections on the budget, the reservation and the legal duty, which the ticket does not touch.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: a real PostgreSQL server for the outbox tests",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/outbox/tests/conftest.py",
      "backend/shared/outbox/tests/outbox_database/outbox_database.py",
      "backend/shared/outbox/tests/outbox_database/test_outbox_database.py",
      "backend/shared/outbox/tests/statement_recorder/statement_recorder.py",
      "backend/shared/testing/src/erp_testing/factories/postgres/postgres_container.py",
      "backend/shared/testing/src/erp_testing/plugin/testing_plugin.py",
      "backend/shared/testing/src/erp_testing/postgres/postgres_container.py",
      "backend/shared/testing/tests/factories/postgres/test_postgres_container.py",
      "backend/shared/testing/tests/plugin/test_postgres_session_fixture.py",
      "backend/shared/testing/tests/plugin/test_testing_plugin.py",
      "backend/shared/testing/tests/postgres/test_postgres_container.py"
    ],
    "brief": "Write the test support that gives the tests of erp_outbox and erp_metering a REAL PostgreSQL server. Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the outbox section of the data model (docs/specs/03-technical/data-model/README.md), D595 (docs/specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md). Code rules: AGENT.md (Tests, Typing, File shape: one class per file, no nested function, no Any or object, no union written with a bar).\n\nWhy: the tests must work the same way on a laptop and in the CI (the person's decision of 2026-12-10). One path starts PostgreSQL everywhere, the image that infra/compose/compose.yaml pins, in Docker, and a test fails when it cannot start: it is never skipped. The path that used local PostgreSQL programs is removed from erp_testing and from erp_models.testing.postgres (the field search_dirs and its two exceptions), and the fixture postgres_server gives a PostgresContainer.\n\n0. PostgresContainer (backend/shared/testing/src/erp_testing/postgres/postgres_container.py) is a Runnable of the library erp_testing, with its docstrings and logs as AGENT.md asks: the ONE class of the open code that starts PostgreSQL with Docker, which T1.53's convention tests use too. initialize() runs docker with the options --rm, -d, a unique name, --memory 512m, -p 127.0.0.1::5432, POSTGRES_HOST_AUTH_METHOD=trust, POSTGRES_USER and POSTGRES_DB, the POSTGRES_INITDB_ARGS given, and the data folder /var/lib/postgresql on a tmpfs. It reads the port with docker port, and waits with docker exec pg_isready -h 127.0.0.1 (the first-start server of the image listens on its socket only, so without -h it would look ready too early), start_timeout_s at most. Without a working Docker it raises SEPostgresTestServerStartFailedError. close() removes the container with docker rm -f, and is safe before initialize(), after a failed one and twice. test_postgres_container.py checks this on a real container.\n\n1. PostgresContainerFactory (backend/shared/testing/src/erp_testing/factories/postgres/postgres_container.py) builds the container, with the image read from services.postgres.image of infra/compose/compose.yaml, never copied into the code. OutboxDatabase is a Runnable, whose initialize() starts a container of that factory. Without a working Docker it raises SEPostgresTestServerStartFailedError: never skip.\n2. close() removes the container (docker rm -f). It is safe before initialize(), after a failed one and when called twice (TKT-27: nothing is left behind).\n3. create_schema() creates and commits a schema with a unique lower-case name; drop_schema() drops it with CASCADE, with a lock_timeout of 5 s so that a leaked connection fails the test and never hangs it.\n4. StatementRecorder listens to before_cursor_execute of an Engine and keeps every statement with its parameters, so that a test counts statements and asks for the query plan of one of them.\n5. conftest.py holds only the fixtures outbox_database (session scope) and schema (function scope). It imports NO module of erp_outbox, so that these tests run before the store is written.\n6. test_outbox_database.py checks: the server answers select 1 through SQLAlchemy on url, two schemas have two names, a dropped schema is gone, close() twice is safe, and the recorder keeps the statements of an engine and stops after detach().\n\nThe packages sqlalchemy and psycopg are already dependencies. Add no dependency and change no pyproject.toml and no uv.lock.\n\nInterface (the tests and the code meet on it): TEST SUPPORT\n\nbackend/shared/testing/src/erp_testing/postgres/postgres_container.py:\n\nclass PostgresContainer(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    def __init__(self, config: PostgresServerConfig, image: str, initdb_args: str = \"\", logger: Optional[Logger] = None) -> None\n    connection: PostgresConnection  # a property, SEPostgresTestServerNotStartedError until initialize()\n    def initialize(self) -> None  # raises SEPostgresTestServerStartFailedError\n    def run(self) -> None  # blocks until close()\n    def close(self) -> None\n\nbackend/shared/testing/src/erp_testing/factories/postgres/postgres_container.py:\n\nclass PostgresContainerFactory(HelperFactory[PostgresContainer]):\n    def __init__(self, config: PostgresServerConfig, logger: Optional[Logger] = None) -> None\n    def create(self) -> PostgresContainer  # the image of the Compose file\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # \"\" until initialize(), then postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None  # raises SEPostgresTestServerStartFailedError of erp_models.testing.postgres.exceptions\n    def run(self) -> None  # blocks until close()\n    def close(self) -> None\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nbackend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:\n\nclass StatementRecorder:\n    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them\n    def __init__(self) -> None\n    def attach(self, engine: sqlalchemy.Engine) -> None\n    def detach(self) -> None\n    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope, started and closed once\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test",
    "done_when": "`uv run --all-packages pytest backend/shared/outbox/tests/outbox_database -n 2` and `uv run --all-packages pytest backend/shared/testing/tests/postgres -n 2` pass, with no test of PostgresContainer or OutboxDatabase skipped, `docker ps -a` lists no container of these tests afterwards, and `uv run ruff check backend/shared/outbox/tests/outbox_database backend/shared/outbox/tests/statement_recorder backend/shared/outbox/tests/conftest.py` passes.",
    "interface": "TEST SUPPORT\n\nbackend/shared/testing/src/erp_testing/postgres/postgres_container.py:\n\nclass PostgresContainer(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    def __init__(self, config: PostgresServerConfig, image: str, initdb_args: str = \"\", logger: Optional[Logger] = None) -> None\n    connection: PostgresConnection  # a property, SEPostgresTestServerNotStartedError until initialize()\n    def initialize(self) -> None  # raises SEPostgresTestServerStartFailedError\n    def run(self) -> None  # blocks until close()\n    def close(self) -> None\n\nbackend/shared/testing/src/erp_testing/factories/postgres/postgres_container.py:\n\nclass PostgresContainerFactory(HelperFactory[PostgresContainer]):\n    def __init__(self, config: PostgresServerConfig, logger: Optional[Logger] = None) -> None\n    def create(self) -> PostgresContainer  # the image of the Compose file\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # \"\" until initialize(), then postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None  # raises SEPostgresTestServerStartFailedError of erp_models.testing.postgres.exceptions\n    def run(self) -> None  # blocks until close()\n    def close(self) -> None\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nbackend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:\n\nclass StatementRecorder:\n    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them\n    def __init__(self) -> None\n    def attach(self, engine: sqlalchemy.Engine) -> None\n    def detach(self) -> None\n    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope, started and closed once\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: the table outbox_event against the data model page",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/outbox/tests/storage/outbox_event/helpers.py",
      "backend/shared/outbox/tests/storage/outbox_event/outbox_event_page.py",
      "backend/shared/outbox/tests/storage/outbox_event/test_outbox_event_table.py"
    ],
    "brief": "Write the tests that hold the SQLAlchemy table outbox_event to the specification (acceptance criterion 5). Specifications: the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md, D596 (docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md). Code rules: AGENT.md (Tests, Typing, File shape).\n\n1. outbox_event_page.py holds one class, OutboxEventPage, that reads the two Markdown tables of that section from the page itself: the columns (name, type, whether it may be empty, rule) and the keys and indexes (kind, with its where condition, and columns). Never copy their content into the test: a change of the page must fail the test. The reader fails loudly when the section or one of its tables is not found.\n2. test_outbox_event_table.py creates the table in a real PostgreSQL server, with OutboxEventTable(schema).metadata.create_all on an engine on outbox_database.url, then reads the DATABASE (pg_catalog, or sqlalchemy.inspect) and compares it with the page: the same columns in the same order, the same types (bigint, text, timestamptz, jsonb), the same nullability, the primary key, the unique constraint, and the two partial indexes with their columns and where conditions. Nothing more and nothing less: an index or a column the page does not name fails too.\n3. Check the rules by writing rows: the database gives sequence and refuses one given by the caller, an empty event_type is refused, a payload that is a JSON array or a JSON text is refused, an object is accepted, and the same event_id twice is refused.\n4. Check that two schemas of one database each hold their own outbox_event.\n\nK01 writes the test support in parallel (fixtures outbox_database and schema). Its modules and those of erp_outbox.storage.outbox_event do not exist yet: an import error on them is the only one expected at collection.\n\nInterface (the tests and the code meet on it): TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test once initialised\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test\n\nTABLE\n\nbackend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event.py, imported as erp_outbox.storage.outbox_event.outbox_event:\n\nclass OutboxEvent(NamedTuple):\n    sequence: int  # the key of the row, the order of writing\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nbackend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event_table.py, imported as erp_outbox.storage.outbox_event.outbox_event_table:\n\nclass OutboxEventTable:\n    NAME: ClassVar[str] = \"outbox_event\"\n    schema: str\n    metadata: sqlalchemy.MetaData  # holds this table only\n    table: sqlalchemy.Table  # <schema>.outbox_event\n    def __init__(self, schema: str) -> None\n\nColumns of table, in order:\n    sequence BIGINT, GENERATED ALWAYS AS IDENTITY, primary key\n    event_id TEXT NOT NULL\n    event_type TEXT NOT NULL\n    company_id TEXT NOT NULL\n    occurred_at TIMESTAMP WITH TIME ZONE NOT NULL\n    payload JSONB NOT NULL\n    published_at TIMESTAMP WITH TIME ZONE NULL\nNames of its keys, constraints and indexes:\n    outbox_event_pkey (sequence)\n    outbox_event_event_id_key, unique (event_id)\n    ck_outbox_event_event_type, 1 character or more\n    ck_outbox_event_payload, a JSON object\n    ix_outbox_event_waiting (sequence) where published_at is null\n    ix_outbox_event_published_at (published_at) where published_at is not null\nThe class creates no schema: the schema belongs to its service.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/outbox/tests/storage/outbox_event` reports no error but the import of modules the interface names and no task has written yet, and `uv run ruff check backend/shared/outbox/tests/storage/outbox_event` passes.",
    "interface": "TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test once initialised\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test\n\nTABLE\n\nbackend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event.py, imported as erp_outbox.storage.outbox_event.outbox_event:\n\nclass OutboxEvent(NamedTuple):\n    sequence: int  # the key of the row, the order of writing\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nbackend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event_table.py, imported as erp_outbox.storage.outbox_event.outbox_event_table:\n\nclass OutboxEventTable:\n    NAME: ClassVar[str] = \"outbox_event\"\n    schema: str\n    metadata: sqlalchemy.MetaData  # holds this table only\n    table: sqlalchemy.Table  # <schema>.outbox_event\n    def __init__(self, schema: str) -> None\n\nColumns of table, in order:\n    sequence BIGINT, GENERATED ALWAYS AS IDENTITY, primary key\n    event_id TEXT NOT NULL\n    event_type TEXT NOT NULL\n    company_id TEXT NOT NULL\n    occurred_at TIMESTAMP WITH TIME ZONE NOT NULL\n    payload JSONB NOT NULL\n    published_at TIMESTAMP WITH TIME ZONE NULL\nNames of its keys, constraints and indexes:\n    outbox_event_pkey (sequence)\n    outbox_event_event_id_key, unique (event_id)\n    ck_outbox_event_event_type, 1 character or more\n    ck_outbox_event_payload, a JSON object\n    ix_outbox_event_waiting (sequence) where published_at is null\n    ix_outbox_event_published_at (published_at) where published_at is not null\nThe class creates no schema: the schema belongs to its service.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: the PostgreSQL outbox store",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/outbox/tests/storage/postgres/conftest.py",
      "backend/shared/outbox/tests/storage/postgres/helpers.py",
      "backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_transactions.py",
      "backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_batches.py",
      "backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_deletion.py",
      "backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_plans.py",
      "backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_failures.py",
      "backend/shared/outbox/tests/storage/sqlite/conftest.py",
      "backend/shared/outbox/tests/storage/sqlite/helpers.py",
      "backend/shared/outbox/tests/storage/sqlite/test_sqlite_outbox.py"
    ],
    "brief": "Write the tests of PostgresOutboxStore against a real PostgreSQL server, and delete the three SQLite test files you own (backend/shared/outbox/tests/storage/sqlite/), after carrying over the behaviours that still apply. Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md, D596 (docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md). Code rules: AGENT.md (Tests, Typing, File shape: one Test class per file, five files in a folder, no nested function, no mock library).\n\nconftest.py gives the fixtures store (on outbox_database.url and schema, closed after the test) and connection (opened by the store, with the outbox table and a synthetic customers table in the schema, released after the test). helpers.py builds envelopes and writes the synthetic change.\n\n- Transactions (criteria 1 and 2): a change and its event rolled back leave neither; committed, they leave the change and exactly one event; an event is invisible to another connection until the commit; add never commits; an event added through an ASYNCHRONOUS SQLAlchemy connection, with await connection.run_sync(store.add, envelope) on create_async_engine(outbox_database.url), is in the transaction of that connection, in both the commit and the rollback case; create_table twice is harmless, and so is create_table from two threads at once on an empty schema; a waiting event is still there for a new store. The envelope read back equals the one written: ids, occurred_at to the microsecond, nested payload.\n- Batches: pending returns the waiting events in write order and never more than limit; mark_published marks exactly the sequences given, in ONE statement whatever their number (StatementRecorder), and leaves a waiting event with a LOWER sequence untouched (a transaction can commit after a later one was published, so a range would lose its event); an unknown or already published sequence raises; mark_published does not commit; lock is True for one connection and False for a second one until the first commits or is released; two schemas have two separate locks.\n- Deletion (criterion 6): with published_at and occurred_at set 8 days back by SQL, the published event is deleted and the waiting one of the same age stays; one published 6 days ago stays with retention_days=7; the number deleted is returned.\n- Plans: on a table of 20,000 published rows (insert from generate_series) and 10 waiting ones, after ANALYZE, the plan of pending uses ix_outbox_event_waiting, the plan of mark_published uses outbox_event_pkey, and the plan of delete_published for a few old rows uses ix_outbox_event_published_at (StatementRecorder.explain).\n- Failures: SEOutboxStoreError for an unreachable server (a closed local port), a malformed URL, a schema that does not exist and a duplicate event_id; no log record and no text of the raised error or of its cause holds the payload or the password of the URL.\n\nK01 writes the test support in parallel, and the modules of erp_outbox named below are not written yet: an import error on them is the only one expected at collection.\n\nInterface (the tests and the code meet on it): TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test once initialised\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nbackend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:\n\nclass StatementRecorder:\n    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them\n    def __init__(self) -> None\n    def attach(self, engine: sqlalchemy.Engine) -> None\n    def detach(self) -> None\n    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test\n\nTABLE\n\nerp_outbox.storage.outbox_event.outbox_event:\nclass OutboxEvent(NamedTuple):\n    sequence: int\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nerp_outbox.storage.outbox_event.outbox_event_table:\nclass OutboxEventTable:\n    NAME: ClassVar[str] = \"outbox_event\"\n    schema: str\n    metadata: sqlalchemy.MetaData\n    table: sqlalchemy.Table  # columns sequence, event_id, event_type, company_id, occurred_at, payload, published_at\n    def __init__(self, schema: str) -> None\nIndexes: outbox_event_pkey (sequence), outbox_event_event_id_key (event_id), ix_outbox_event_waiting (sequence, where published_at is null), ix_outbox_event_published_at (published_at, where published_at is not null).\n\nSTORE\n\nerp_outbox.storage.outbox:\nclass OutboxStore[ConnectionT](ABC):  # every method is abstract\n    def connect(self) -> ConnectionT\n    def disconnect(self, connection: ConnectionT) -> None\n    def create_table(self, connection: ConnectionT) -> None\n    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None\n    def lock(self, connection: ConnectionT) -> bool\n    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]\n    def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None\n    def delete_published(self, connection: ConnectionT, retention_days: int) -> int\n    def commit(self, connection: ConnectionT) -> None\n    def close(self) -> None\n\nerp_outbox.storage.postgres.postgres_outbox:\nclass PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):\n    engine: sqlalchemy.Engine  # pooled, lazy: no connection is opened before connect()\n    schema: str\n    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None\n        # takes postgresql:// and postgresql+psycopg://, always runs on psycopg 3\nBehaviour:\n    connect: a pooled connection whose transactions the caller commits\n    disconnect: drops what was not committed and gives the connection back to the pool; never raises\n    create_table: creates the table and its indexes when missing, and commits; safe from two connections at once; creates no schema\n    add: one insert in the caller's open transaction; never commits or rolls back\n    lock: takes the relay lock of this schema until the end of the transaction, without waiting; False when another connection holds it\n    pending: at most limit waiting events, by sequence\n    mark_published: one UPDATE of exactly these sequences, published_at from the clock of the database; does not commit; raises when one of them is unknown or already published\n    delete_published: one DELETE of the events published more than retention_days ago; returns their number; does not commit\n    commit: commits the transaction of the connection\n    close: releases the pool\nEvery method but disconnect and close, and the constructor for a malformed URL, raises SEOutboxStoreError (erp_models.exceptions.errors) when the database refuses.\n\nRELAY\n\nerp_outbox.service.outbox_relay.outbox_relay:\nclass OutboxRelay[ConnectionT](Runnable):\n    BATCH_SIZE: ClassVar[int] = 1000\n    RETENTION_DAYS: ClassVar[int] = 7\n    store: OutboxStore[ConnectionT]\n    publisher: Publisher  # erp_outbox.storage.publisher.publisher.Publisher, unchanged\n    batch_size: int\n    retention_days: int\n    connection: Optional[ConnectionT]  # None until initialize() and after close()\n    published_count: int  # events published, marked and committed by run()\n    deleted_count: int  # old published events deleted by run()\n    def __init__(self, store: OutboxStore[ConnectionT], publisher: Publisher, batch_size: int = BATCH_SIZE, retention_days: int = RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None  # connect, then create_table; raises SEOutboxStoreError\n    def run(self) -> None  # one batch; raises SEOutboxStoreError\n    def close(self) -> None  # disconnects; does not close the store\n\nerp_outbox.service.factories.relay:\nclass RelayFactory(RunnableFactory[OutboxRelay])  # abstract, unchanged\n\nerp_outbox.service.factories.postgres.postgres_relay:\nclass PostgresRelayFactory(RelayFactory):\n    store: PostgresOutboxStore  # one for every relay of the factory, so that its pool is shared\n    publisher: Publisher\n    batch_size: int\n    retention_days: int\n    def __init__(self, database_url: str, schema: str, publisher: Publisher, batch_size: int = OutboxRelay.BATCH_SIZE, retention_days: int = OutboxRelay.RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def create(self) -> OutboxRelay  # a new relay, not yet initialised",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/outbox/tests/storage/postgres` reports no error but the import of modules the interface names and no task has written yet, `uv run ruff check backend/shared/outbox/tests/storage/postgres` passes, and the three SQLite test files are deleted.",
    "interface": "TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test once initialised\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nbackend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:\n\nclass StatementRecorder:\n    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them\n    def __init__(self) -> None\n    def attach(self, engine: sqlalchemy.Engine) -> None\n    def detach(self) -> None\n    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test\n\nTABLE\n\nerp_outbox.storage.outbox_event.outbox_event:\nclass OutboxEvent(NamedTuple):\n    sequence: int\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nerp_outbox.storage.outbox_event.outbox_event_table:\nclass OutboxEventTable:\n    NAME: ClassVar[str] = \"outbox_event\"\n    schema: str\n    metadata: sqlalchemy.MetaData\n    table: sqlalchemy.Table  # columns sequence, event_id, event_type, company_id, occurred_at, payload, published_at\n    def __init__(self, schema: str) -> None\nIndexes: outbox_event_pkey (sequence), outbox_event_event_id_key (event_id), ix_outbox_event_waiting (sequence, where published_at is null), ix_outbox_event_published_at (published_at, where published_at is not null).\n\nSTORE\n\nerp_outbox.storage.outbox:\nclass OutboxStore[ConnectionT](ABC):  # every method is abstract\n    def connect(self) -> ConnectionT\n    def disconnect(self, connection: ConnectionT) -> None\n    def create_table(self, connection: ConnectionT) -> None\n    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None\n    def lock(self, connection: ConnectionT) -> bool\n    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]\n    def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None\n    def delete_published(self, connection: ConnectionT, retention_days: int) -> int\n    def commit(self, connection: ConnectionT) -> None\n    def close(self) -> None\n\nerp_outbox.storage.postgres.postgres_outbox:\nclass PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):\n    engine: sqlalchemy.Engine  # pooled, lazy: no connection is opened before connect()\n    schema: str\n    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None\n        # takes postgresql:// and postgresql+psycopg://, always runs on psycopg 3\nBehaviour:\n    connect: a pooled connection whose transactions the caller commits\n    disconnect: drops what was not committed and gives the connection back to the pool; never raises\n    create_table: creates the table and its indexes when missing, and commits; safe from two connections at once; creates no schema\n    add: one insert in the caller's open transaction; never commits or rolls back\n    lock: takes the relay lock of this schema until the end of the transaction, without waiting; False when another connection holds it\n    pending: at most limit waiting events, by sequence\n    mark_published: one UPDATE of exactly these sequences, published_at from the clock of the database; does not commit; raises when one of them is unknown or already published\n    delete_published: one DELETE of the events published more than retention_days ago; returns their number; does not commit\n    commit: commits the transaction of the connection\n    close: releases the pool\nEvery method but disconnect and close, and the constructor for a malformed URL, raises SEOutboxStoreError (erp_models.exceptions.errors) when the database refuses.\n\nRELAY\n\nerp_outbox.service.outbox_relay.outbox_relay:\nclass OutboxRelay[ConnectionT](Runnable):\n    BATCH_SIZE: ClassVar[int] = 1000\n    RETENTION_DAYS: ClassVar[int] = 7\n    store: OutboxStore[ConnectionT]\n    publisher: Publisher  # erp_outbox.storage.publisher.publisher.Publisher, unchanged\n    batch_size: int\n    retention_days: int\n    connection: Optional[ConnectionT]  # None until initialize() and after close()\n    published_count: int  # events published, marked and committed by run()\n    deleted_count: int  # old published events deleted by run()\n    def __init__(self, store: OutboxStore[ConnectionT], publisher: Publisher, batch_size: int = BATCH_SIZE, retention_days: int = RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None  # connect, then create_table; raises SEOutboxStoreError\n    def run(self) -> None  # one batch; raises SEOutboxStoreError\n    def close(self) -> None  # disconnects; does not close the store\n\nerp_outbox.service.factories.relay:\nclass RelayFactory(RunnableFactory[OutboxRelay])  # abstract, unchanged\n\nerp_outbox.service.factories.postgres.postgres_relay:\nclass PostgresRelayFactory(RelayFactory):\n    store: PostgresOutboxStore  # one for every relay of the factory, so that its pool is shared\n    publisher: Publisher\n    batch_size: int\n    retention_days: int\n    def __init__(self, database_url: str, schema: str, publisher: Publisher, batch_size: int = OutboxRelay.BATCH_SIZE, retention_days: int = OutboxRelay.RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def create(self) -> OutboxRelay  # a new relay, not yet initialised",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: the outbox relay and its PostgreSQL factory",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/outbox/tests/service/outbox_relay/conftest.py",
      "backend/shared/outbox/tests/service/outbox_relay/helpers.py",
      "backend/shared/outbox/tests/service/outbox_relay/outbox_relay_write_then_stop.py",
      "backend/shared/outbox/tests/service/outbox_relay/test_outbox_relay.py",
      "backend/shared/outbox/tests/service/outbox_relay/test_outbox_relay_batches.py",
      "backend/shared/outbox/tests/service/outbox_relay/test_outbox_relay_together.py",
      "backend/shared/outbox/tests/service/refusing_publisher/refusing_publisher.py",
      "backend/shared/outbox/tests/service/unmarkable/unmarkable.py",
      "backend/shared/outbox/tests/service/waiting_publisher/waiting_publisher.py",
      "backend/shared/outbox/tests/service/factories/postgres/test_postgres_relay.py",
      "backend/shared/outbox/tests/service/factories/sqlite/test_sqlite_relay.py"
    ],
    "brief": "Move the tests of the relay and of its factory from SQLite to a real PostgreSQL server, and add the batch, the lock and the deletion. Specifications: the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md (one relay publishes at a time, the order, the 7 days), D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the performance measures (docs/specs/05-non-functional/performance.md). Code rules: AGENT.md (Tests, Typing, File shape: one class per file, five files in a folder, no nested function, no mock library).\n\n- test_outbox_relay.py keeps each behaviour it has today, on PostgresOutboxStore: every event once and in write order, a second execute publishes nothing new, an event written before a stop of the process is published after the restart (outbox_relay_write_then_stop.py now takes the URL and the schema as its two arguments, and keeps loading helpers.py by path), a rolled back change publishes nothing, a refused publish stops the pass and stays waiting, a stop between the publish and the mark publishes the event again later (UnmarkableStore now extends PostgresOutboxStore and takes sequences), an unreachable server raises SEOutboxStoreError and closes safely. Add: when the SECOND of three events is refused, the first one is marked and committed, and the two others leave in order at the next pass. For that test, RefusingPublisher of backend/shared/outbox/tests/service/refusing_publisher/refusing_publisher.py takes an optional first_accepted: int = 0, before its logger argument: it accepts its first first_accepted calls, refuses the next refusals ones, then accepts every call. With the default, it behaves as today.\n- test_outbox_relay_batches.py (criteria 4 and 6): with batch_size=1000, a pass over 10 events and a pass over 1,000 events run the same number of statements (StatementRecorder on store.engine); a pass publishes at most batch_size events and the next pass takes the rest in order; the defaults are 1000 events and 7 days; a pass deletes an event published 8 days ago, never a waiting one of the same age, and counts it in deleted_count.\n- test_outbox_relay_together.py (criterion 3): WaitingPublisher records like RecordingPublisher but waits on a threading.Event before it returns from its first publish, with a timeout so that a failing test never hangs. While a first relay waits inside its batch in a thread, a second relay runs, publishes nothing and returns without waiting; once the first one is released, every event was published exactly once. Also: two threads that each run passes until nothing waits, over 200 events in small batches, publish each event exactly once; and a second relay takes over when the first one stops before its commit.\n- test_postgres_relay.py: create() gives an OutboxRelay not yet initialised, two calls give two relays that share one store, the relay publishes what waits in that schema and nothing of another schema, the batch size and the delay reach the relay, the abstract RelayFactory cannot be built, and no log record holds the password of the URL. Delete backend/shared/outbox/tests/service/factories/sqlite/test_sqlite_relay.py.\n\nK01 writes the test support in parallel, and the modules of erp_outbox named below are not written yet: an import error on them is the only one expected at collection.\n\nInterface (the tests and the code meet on it): TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test once initialised\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nbackend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:\n\nclass StatementRecorder:\n    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them\n    def __init__(self) -> None\n    def attach(self, engine: sqlalchemy.Engine) -> None\n    def detach(self) -> None\n    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test\n\nTABLE\n\nerp_outbox.storage.outbox_event.outbox_event:\nclass OutboxEvent(NamedTuple):\n    sequence: int\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nerp_outbox.storage.outbox_event.outbox_event_table:\nclass OutboxEventTable:\n    NAME: ClassVar[str] = \"outbox_event\"\n    schema: str\n    metadata: sqlalchemy.MetaData\n    table: sqlalchemy.Table  # columns sequence, event_id, event_type, company_id, occurred_at, payload, published_at\n    def __init__(self, schema: str) -> None\nIndexes: outbox_event_pkey (sequence), outbox_event_event_id_key (event_id), ix_outbox_event_waiting (sequence, where published_at is null), ix_outbox_event_published_at (published_at, where published_at is not null).\n\nSTORE\n\nerp_outbox.storage.outbox:\nclass OutboxStore[ConnectionT](ABC):  # every method is abstract\n    def connect(self) -> ConnectionT\n    def disconnect(self, connection: ConnectionT) -> None\n    def create_table(self, connection: ConnectionT) -> None\n    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None\n    def lock(self, connection: ConnectionT) -> bool\n    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]\n    def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None\n    def delete_published(self, connection: ConnectionT, retention_days: int) -> int\n    def commit(self, connection: ConnectionT) -> None\n    def close(self) -> None\n\nerp_outbox.storage.postgres.postgres_outbox:\nclass PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):\n    engine: sqlalchemy.Engine  # pooled, lazy: no connection is opened before connect()\n    schema: str\n    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None\n        # takes postgresql:// and postgresql+psycopg://, always runs on psycopg 3\nBehaviour:\n    connect: a pooled connection whose transactions the caller commits\n    disconnect: drops what was not committed and gives the connection back to the pool; never raises\n    create_table: creates the table and its indexes when missing, and commits; safe from two connections at once; creates no schema\n    add: one insert in the caller's open transaction; never commits or rolls back\n    lock: takes the relay lock of this schema until the end of the transaction, without waiting; False when another connection holds it\n    pending: at most limit waiting events, by sequence\n    mark_published: one UPDATE of exactly these sequences, published_at from the clock of the database; does not commit; raises when one of them is unknown or already published\n    delete_published: one DELETE of the events published more than retention_days ago; returns their number; does not commit\n    commit: commits the transaction of the connection\n    close: releases the pool\nEvery method but disconnect and close, and the constructor for a malformed URL, raises SEOutboxStoreError (erp_models.exceptions.errors) when the database refuses.\n\nRELAY\n\nerp_outbox.service.outbox_relay.outbox_relay:\nclass OutboxRelay[ConnectionT](Runnable):\n    BATCH_SIZE: ClassVar[int] = 1000\n    RETENTION_DAYS: ClassVar[int] = 7\n    store: OutboxStore[ConnectionT]\n    publisher: Publisher  # erp_outbox.storage.publisher.publisher.Publisher, unchanged\n    batch_size: int\n    retention_days: int\n    connection: Optional[ConnectionT]  # None until initialize() and after close()\n    published_count: int  # events published, marked and committed by run()\n    deleted_count: int  # old published events deleted by run()\n    def __init__(self, store: OutboxStore[ConnectionT], publisher: Publisher, batch_size: int = BATCH_SIZE, retention_days: int = RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None  # connect, then create_table; raises SEOutboxStoreError\n    def run(self) -> None  # one batch; raises SEOutboxStoreError\n    def close(self) -> None  # disconnects; does not close the store\n\nerp_outbox.service.factories.relay:\nclass RelayFactory(RunnableFactory[OutboxRelay])  # abstract, unchanged\n\nerp_outbox.service.factories.postgres.postgres_relay:\nclass PostgresRelayFactory(RelayFactory):\n    store: PostgresOutboxStore  # one for every relay of the factory, so that its pool is shared\n    publisher: Publisher\n    batch_size: int\n    retention_days: int\n    def __init__(self, database_url: str, schema: str, publisher: Publisher, batch_size: int = OutboxRelay.BATCH_SIZE, retention_days: int = OutboxRelay.RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def create(self) -> OutboxRelay  # a new relay, not yet initialised",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/outbox/tests/service` reports no error but the import of modules the interface names and no task has written yet, `uv run ruff check backend/shared/outbox/tests/service` passes, and no file of that folder imports sqlite3.",
    "interface": "TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test once initialised\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nbackend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:\n\nclass StatementRecorder:\n    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them\n    def __init__(self) -> None\n    def attach(self, engine: sqlalchemy.Engine) -> None\n    def detach(self) -> None\n    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test\n\nTABLE\n\nerp_outbox.storage.outbox_event.outbox_event:\nclass OutboxEvent(NamedTuple):\n    sequence: int\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nerp_outbox.storage.outbox_event.outbox_event_table:\nclass OutboxEventTable:\n    NAME: ClassVar[str] = \"outbox_event\"\n    schema: str\n    metadata: sqlalchemy.MetaData\n    table: sqlalchemy.Table  # columns sequence, event_id, event_type, company_id, occurred_at, payload, published_at\n    def __init__(self, schema: str) -> None\nIndexes: outbox_event_pkey (sequence), outbox_event_event_id_key (event_id), ix_outbox_event_waiting (sequence, where published_at is null), ix_outbox_event_published_at (published_at, where published_at is not null).\n\nSTORE\n\nerp_outbox.storage.outbox:\nclass OutboxStore[ConnectionT](ABC):  # every method is abstract\n    def connect(self) -> ConnectionT\n    def disconnect(self, connection: ConnectionT) -> None\n    def create_table(self, connection: ConnectionT) -> None\n    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None\n    def lock(self, connection: ConnectionT) -> bool\n    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]\n    def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None\n    def delete_published(self, connection: ConnectionT, retention_days: int) -> int\n    def commit(self, connection: ConnectionT) -> None\n    def close(self) -> None\n\nerp_outbox.storage.postgres.postgres_outbox:\nclass PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):\n    engine: sqlalchemy.Engine  # pooled, lazy: no connection is opened before connect()\n    schema: str\n    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None\n        # takes postgresql:// and postgresql+psycopg://, always runs on psycopg 3\nBehaviour:\n    connect: a pooled connection whose transactions the caller commits\n    disconnect: drops what was not committed and gives the connection back to the pool; never raises\n    create_table: creates the table and its indexes when missing, and commits; safe from two connections at once; creates no schema\n    add: one insert in the caller's open transaction; never commits or rolls back\n    lock: takes the relay lock of this schema until the end of the transaction, without waiting; False when another connection holds it\n    pending: at most limit waiting events, by sequence\n    mark_published: one UPDATE of exactly these sequences, published_at from the clock of the database; does not commit; raises when one of them is unknown or already published\n    delete_published: one DELETE of the events published more than retention_days ago; returns their number; does not commit\n    commit: commits the transaction of the connection\n    close: releases the pool\nEvery method but disconnect and close, and the constructor for a malformed URL, raises SEOutboxStoreError (erp_models.exceptions.errors) when the database refuses.\n\nRELAY\n\nerp_outbox.service.outbox_relay.outbox_relay:\nclass OutboxRelay[ConnectionT](Runnable):\n    BATCH_SIZE: ClassVar[int] = 1000\n    RETENTION_DAYS: ClassVar[int] = 7\n    store: OutboxStore[ConnectionT]\n    publisher: Publisher  # erp_outbox.storage.publisher.publisher.Publisher, unchanged\n    batch_size: int\n    retention_days: int\n    connection: Optional[ConnectionT]  # None until initialize() and after close()\n    published_count: int  # events published, marked and committed by run()\n    deleted_count: int  # old published events deleted by run()\n    def __init__(self, store: OutboxStore[ConnectionT], publisher: Publisher, batch_size: int = BATCH_SIZE, retention_days: int = RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None  # connect, then create_table; raises SEOutboxStoreError\n    def run(self) -> None  # one batch; raises SEOutboxStoreError\n    def close(self) -> None  # disconnects; does not close the store\n\nerp_outbox.service.factories.relay:\nclass RelayFactory(RunnableFactory[OutboxRelay])  # abstract, unchanged\n\nerp_outbox.service.factories.postgres.postgres_relay:\nclass PostgresRelayFactory(RelayFactory):\n    store: PostgresOutboxStore  # one for every relay of the factory, so that its pool is shared\n    publisher: Publisher\n    batch_size: int\n    retention_days: int\n    def __init__(self, database_url: str, schema: str, publisher: Publisher, batch_size: int = OutboxRelay.BATCH_SIZE, retention_days: int = OutboxRelay.RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def create(self) -> OutboxRelay  # a new relay, not yet initialised",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: the usage event writer on PostgreSQL, and no sqlite3 left in backend/",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/metering/tests/conftest.py",
      "backend/shared/metering/tests/storage/usage_event/test_usage_event_writer.py",
      "backend/shared/metering/tests/storage/usage_event/usage_event_thread_outbox.py",
      "backend/shared/metering/tests/boundary/test_no_sqlite.py"
    ],
    "brief": "Move the tests of erp_metering from SQLite to the PostgreSQL outbox (acceptance criterion 7), and write the test that no sqlite3 import is left (criterion 8). Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md. Code rules: AGENT.md (Tests, Typing, File shape: one class per file, no nested function, no mock library).\n\n- conftest.py: keep every fixture name, since the tests of backend/shared/metering/tests/service/metering/metering_client use them and do not change. Add outbox_database (session scope, an OutboxDatabase started and closed once) and schema (function scope). outbox_writer is now a PostgresOutboxStore on outbox_database.url and schema, with its table created, closed after the test. outbox_events still gives a callable that returns the waiting envelopes: [event.envelope for event in store.pending(connection, 1000)], ending its transaction after each read so that the next call sees what was written since, and releasing its connection before the schema is dropped.\n- test_usage_event_writer.py: keep the three behaviours it has (one envelope of type metering.usage, the payload read back as an equal UsageEvent, two writes with two ids) on PostgresOutboxStore. Add: the row is in the table outbox_event of the schema; an unreachable server raises SEMeteringUsageEventNotWrittenError, whose cause is an SEOutboxStoreError; a failed write leaves no event and holds no connection of the pool (engine.pool.checkedout() is 0); no log record holds the cost; the database work runs outside the thread of the event loop, so that a slow database never blocks the service.\n- usage_event_thread_outbox.py holds the one helper class of that last test: ThreadRecordingOutbox(PostgresOutboxStore), whose add keeps threading.get_ident() in thread_ids, then calls the real add.\n- test_no_sqlite.py reads with ast every .py file under backend/ (installed or generated folders left out: .venv, __pycache__, build, dist) and fails on an import of sqlite3 or of a module below it, in src/ and in tests/. It also fails when a class named SqliteOutboxStore or SqliteRelayFactory is defined there. Check on a file written in tmp_path that the reader finds a breach, for both import forms.\n\nThe modules of the interface below are written by other tasks: an import error on them is the only one expected at collection.\n\nInterface (the tests and the code meet on it): TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # \"\" until initialize(), then postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None\n    def close(self) -> None\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nSTORE, as the writer and its tests use it\n\nerp_outbox.storage.outbox_event.outbox_event:\nclass OutboxEvent(NamedTuple):\n    sequence: int\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nerp_outbox.storage.outbox:\nclass OutboxStore[ConnectionT](ABC):\n    def connect(self) -> ConnectionT  # raises SEOutboxStoreError\n    def disconnect(self, connection: ConnectionT) -> None  # drops what was not committed, never raises\n    def create_table(self, connection: ConnectionT) -> None  # commits\n    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None  # never commits; raises SEOutboxStoreError\n    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]\n    def commit(self, connection: ConnectionT) -> None  # raises SEOutboxStoreError\n    def close(self) -> None  # releases the pool\n    # also lock, mark_published and delete_published, which the writer does not call\n\nerp_outbox.storage.postgres.postgres_outbox:\nclass PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):\n    engine: sqlalchemy.Engine\n    schema: str\n    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None\n\nWRITER\n\nbackend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py, imported as erp_metering.storage.usage_event.usage_event_writer:\n\nclass UsageEventWriter:\n    outbox: OutboxStore[sqlalchemy.Connection]\n    def __init__(self, outbox: OutboxStore[sqlalchemy.Connection], logger: Optional[Logger] = None) -> None\n    async def write(self, event: UsageEvent) -> None\n        # one EventEnvelope of type UsageEvent.EVENT_TYPE, in its own committed transaction, its database work run in a worker thread\n        # raises SEMeteringUsageEventNotWrittenError (erp_models.exceptions.errors) from the SEOutboxStoreError",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/shared/metering/tests` reports no error but the import of modules the interface names and no task has written yet, `uv run ruff check backend/shared/metering/tests` passes, and no test file of erp_metering imports sqlite3.",
    "interface": "TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # \"\" until initialize(), then postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None\n    def close(self) -> None\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nSTORE, as the writer and its tests use it\n\nerp_outbox.storage.outbox_event.outbox_event:\nclass OutboxEvent(NamedTuple):\n    sequence: int\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nerp_outbox.storage.outbox:\nclass OutboxStore[ConnectionT](ABC):\n    def connect(self) -> ConnectionT  # raises SEOutboxStoreError\n    def disconnect(self, connection: ConnectionT) -> None  # drops what was not committed, never raises\n    def create_table(self, connection: ConnectionT) -> None  # commits\n    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None  # never commits; raises SEOutboxStoreError\n    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]\n    def commit(self, connection: ConnectionT) -> None  # raises SEOutboxStoreError\n    def close(self) -> None  # releases the pool\n    # also lock, mark_published and delete_published, which the writer does not call\n\nerp_outbox.storage.postgres.postgres_outbox:\nclass PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):\n    engine: sqlalchemy.Engine\n    schema: str\n    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None\n\nWRITER\n\nbackend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py, imported as erp_metering.storage.usage_event.usage_event_writer:\n\nclass UsageEventWriter:\n    outbox: OutboxStore[sqlalchemy.Connection]\n    def __init__(self, outbox: OutboxStore[sqlalchemy.Connection], logger: Optional[Logger] = None) -> None\n    async def write(self, event: UsageEvent) -> None\n        # one EventEnvelope of type UsageEvent.EVENT_TYPE, in its own committed transaction, its database work run in a worker thread\n        # raises SEMeteringUsageEventNotWrittenError (erp_models.exceptions.errors) from the SEOutboxStoreError",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "The SQLAlchemy table outbox_event",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K02"
    ],
    "files": [
      "backend/shared/outbox/src/erp_outbox/storage/outbox_event/__init__.py",
      "backend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event.py",
      "backend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event_table.py"
    ],
    "brief": "Write the SQLAlchemy table outbox_event of erp_outbox, exactly as the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md gives it, and the data holder of one waiting event. Decisions: D596 (docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), D409 (docs/specs/06-decisions/technical/d409-storage-choices.md). Code rules: AGENT.md.\n\n- Each service has this table in its own schema, so OutboxEventTable takes the schema and builds its MetaData and its Table in the constructor. Nothing sits at module level.\n- Use the columns, types, keys, checks, partial indexes and names of the interface, and no other index or column. sequence is Identity(always=True) on BigInteger, the moments are DateTime(timezone=True), the payload is the JSONB of the postgresql dialect.\n- The class creates no schema: a service owns its schema.\n- OutboxEvent is a NamedTuple, not a Pydantic model: the models of erp_models belong to T1.53 during this ticket, and this row never leaves the library. Its sequence is the primary key with which the store marks a batch.\n- Google docstrings with every attribute listed, import group comments, Optional and List of typing, no Any and no object.\n\nAdd no dependency: sqlalchemy is already in backend/shared/outbox/pyproject.toml.\n\nInterface (the tests and the code meet on it): TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test once initialised\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test\n\nTABLE\n\nbackend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event.py, imported as erp_outbox.storage.outbox_event.outbox_event:\n\nclass OutboxEvent(NamedTuple):\n    sequence: int  # the key of the row, the order of writing\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nbackend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event_table.py, imported as erp_outbox.storage.outbox_event.outbox_event_table:\n\nclass OutboxEventTable:\n    NAME: ClassVar[str] = \"outbox_event\"\n    schema: str\n    metadata: sqlalchemy.MetaData  # holds this table only\n    table: sqlalchemy.Table  # <schema>.outbox_event\n    def __init__(self, schema: str) -> None\n\nColumns of table, in order:\n    sequence BIGINT, GENERATED ALWAYS AS IDENTITY, primary key\n    event_id TEXT NOT NULL\n    event_type TEXT NOT NULL\n    company_id TEXT NOT NULL\n    occurred_at TIMESTAMP WITH TIME ZONE NOT NULL\n    payload JSONB NOT NULL\n    published_at TIMESTAMP WITH TIME ZONE NULL\nNames of its keys, constraints and indexes:\n    outbox_event_pkey (sequence)\n    outbox_event_event_id_key, unique (event_id)\n    ck_outbox_event_event_type, 1 character or more\n    ck_outbox_event_payload, a JSON object\n    ix_outbox_event_waiting (sequence) where published_at is null\n    ix_outbox_event_published_at (published_at) where published_at is not null\nThe class creates no schema: the schema belongs to its service.",
    "done_when": "`uv run --all-packages pytest backend/shared/outbox/tests/storage/outbox_event backend/shared/outbox/tests/outbox_database -n 2` passes with no test skipped, and `uv run --all-packages mypy backend/shared/outbox/src`, `uv run ruff check backend/shared/outbox/src` and `uv run pytest tests/conventions -n 2` pass.",
    "interface": "TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test once initialised\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test\n\nTABLE\n\nbackend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event.py, imported as erp_outbox.storage.outbox_event.outbox_event:\n\nclass OutboxEvent(NamedTuple):\n    sequence: int  # the key of the row, the order of writing\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nbackend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event_table.py, imported as erp_outbox.storage.outbox_event.outbox_event_table:\n\nclass OutboxEventTable:\n    NAME: ClassVar[str] = \"outbox_event\"\n    schema: str\n    metadata: sqlalchemy.MetaData  # holds this table only\n    table: sqlalchemy.Table  # <schema>.outbox_event\n    def __init__(self, schema: str) -> None\n\nColumns of table, in order:\n    sequence BIGINT, GENERATED ALWAYS AS IDENTITY, primary key\n    event_id TEXT NOT NULL\n    event_type TEXT NOT NULL\n    company_id TEXT NOT NULL\n    occurred_at TIMESTAMP WITH TIME ZONE NOT NULL\n    payload JSONB NOT NULL\n    published_at TIMESTAMP WITH TIME ZONE NULL\nNames of its keys, constraints and indexes:\n    outbox_event_pkey (sequence)\n    outbox_event_event_id_key, unique (event_id)\n    ck_outbox_event_event_type, 1 character or more\n    ck_outbox_event_payload, a JSON object\n    ix_outbox_event_waiting (sequence) where published_at is null\n    ix_outbox_event_published_at (published_at) where published_at is not null\nThe class creates no schema: the schema belongs to its service.",
    "wave": 2
  },
  {
    "id": "K07",
    "title": "The PostgreSQL outbox store, its relay and its factory, in the place of SQLite",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K03",
      "K04",
      "K06"
    ],
    "files": [
      "backend/shared/outbox/src/erp_outbox/storage/outbox.py",
      "backend/shared/outbox/src/erp_outbox/storage/postgres/__init__.py",
      "backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py",
      "backend/shared/outbox/src/erp_outbox/storage/sqlite/__init__.py",
      "backend/shared/outbox/src/erp_outbox/storage/sqlite/sqlite_outbox.py",
      "backend/shared/outbox/src/erp_outbox/service/outbox_relay/outbox_relay.py",
      "backend/shared/outbox/src/erp_outbox/service/factories/postgres/__init__.py",
      "backend/shared/outbox/src/erp_outbox/service/factories/postgres/postgres_relay.py",
      "backend/shared/outbox/src/erp_outbox/service/factories/sqlite/__init__.py",
      "backend/shared/outbox/src/erp_outbox/service/factories/sqlite/sqlite_relay.py"
    ],
    "brief": "Replace the SQLite outbox of erp_outbox with a PostgreSQL store on SQLAlchemy, its relay and its factory, and delete the two sqlite folders of src (SqliteOutboxStore and SqliteRelayFactory are removed, with no alias left). It is one task because the abstract store changes and the relay and the factory follow it. Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md: the same transaction as the change, SQLAlchemy, optimised queries, no SQLAlchemy class outside the storage layer), the sections 'The outbox, in every schema' and 'Speed and scale' of docs/specs/03-technical/data-model/README.md, D596 (docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), the performance measures (docs/specs/05-non-functional/performance.md). Code rules: AGENT.md, and the exception-and-log-messages skill for each raise and log.\n\nStore:\n- The engine is built in the constructor with create_engine, its driver set to postgresql+psycopg, pool_pre_ping=True, hide_parameters=True (without it the text of a SQLAlchemy error quotes the payload), isolation_level READ COMMITTED (the batch must be read in a snapshot taken AFTER the lock) and connect_args prepare_threshold None (a pooler in transaction mode stands before PostgreSQL). Do not keep the URL in an attribute, and never log it: it may hold a password.\n- Write the statements with SQLAlchemy expressions on OutboxEventTable(schema).table, never as SQL text.\n- lock uses pg_try_advisory_xact_lock through func, so the lock ends with the transaction, as the data model asks. Its key is a signed 64-bit number computed from a SHA-256 of the schema and the table name, so that each service has its own; never use Python's hash(), which changes with each process.\n- create_table takes a waiting advisory lock of the transaction with another key, then metadata.create_all with checkfirst, then commits: two relays may start at once, and a limited database user whose table already exists only reads the catalogue.\n- mark_published updates exactly the sequences given that are still waiting, in one statement with one array parameter, and raises when the number of rows differs. NEVER mark a range up to the last sequence: a transaction with a lower sequence may commit later, and its event would be lost.\n- published_at and the age of the deletion come from the clock of the database (now()).\n- pending rebuilds each EventEnvelope from its columns.\n- add works on any synchronous SQLAlchemy connection, so that an asynchronous service calls await connection.run_sync(store.add, envelope). Say so in its Notes, and that after a refused add PostgreSQL only accepts a rollback.\n- Catch SQLAlchemyError, log type(error).__name__ at ERROR, raise SEOutboxStoreError from it. disconnect logs a WARNING and never raises.\n\nRelay, one batch per run(): lock; when another relay has it, end the transaction, log it at INFO and return, with nothing read or deleted; read at most batch_size events; publish them in order and stop at the first SEOutboxPublishError with the WARNING there is today; mark what was published, in one statement; commit; only then add to published_count. Then, in a transaction of its own so that a failed deletion never undoes the marks, delete the events published more than retention_days ago and commit. The relay does not loop, retry or wait: the service schedules the passes, and runs another one when published_count reached batch_size. Update the Notes of the class: one relay at a time, the order kept, and at least once when a relay fails, when the events of its whole batch may leave again. The relay and the factory import nothing of SQLAlchemy.\n\nFactory: one PostgresOutboxStore for all its relays, built in its constructor. Do not pass the logger to the classes it builds: each makes its own.\n\nAdd no dependency, and change neither backend/models nor backend/devops (T1.53 owns them).\n\nInterface (the tests and the code meet on it): TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test once initialised\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nbackend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:\n\nclass StatementRecorder:\n    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them\n    def __init__(self) -> None\n    def attach(self, engine: sqlalchemy.Engine) -> None\n    def detach(self) -> None\n    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test\n\nTABLE\n\nerp_outbox.storage.outbox_event.outbox_event:\nclass OutboxEvent(NamedTuple):\n    sequence: int\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nerp_outbox.storage.outbox_event.outbox_event_table:\nclass OutboxEventTable:\n    NAME: ClassVar[str] = \"outbox_event\"\n    schema: str\n    metadata: sqlalchemy.MetaData\n    table: sqlalchemy.Table  # columns sequence, event_id, event_type, company_id, occurred_at, payload, published_at\n    def __init__(self, schema: str) -> None\nIndexes: outbox_event_pkey (sequence), outbox_event_event_id_key (event_id), ix_outbox_event_waiting (sequence, where published_at is null), ix_outbox_event_published_at (published_at, where published_at is not null).\n\nSTORE\n\nerp_outbox.storage.outbox:\nclass OutboxStore[ConnectionT](ABC):  # every method is abstract\n    def connect(self) -> ConnectionT\n    def disconnect(self, connection: ConnectionT) -> None\n    def create_table(self, connection: ConnectionT) -> None\n    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None\n    def lock(self, connection: ConnectionT) -> bool\n    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]\n    def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None\n    def delete_published(self, connection: ConnectionT, retention_days: int) -> int\n    def commit(self, connection: ConnectionT) -> None\n    def close(self) -> None\n\nerp_outbox.storage.postgres.postgres_outbox:\nclass PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):\n    engine: sqlalchemy.Engine  # pooled, lazy: no connection is opened before connect()\n    schema: str\n    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None\n        # takes postgresql:// and postgresql+psycopg://, always runs on psycopg 3\nBehaviour:\n    connect: a pooled connection whose transactions the caller commits\n    disconnect: drops what was not committed and gives the connection back to the pool; never raises\n    create_table: creates the table and its indexes when missing, and commits; safe from two connections at once; creates no schema\n    add: one insert in the caller's open transaction; never commits or rolls back\n    lock: takes the relay lock of this schema until the end of the transaction, without waiting; False when another connection holds it\n    pending: at most limit waiting events, by sequence\n    mark_published: one UPDATE of exactly these sequences, published_at from the clock of the database; does not commit; raises when one of them is unknown or already published\n    delete_published: one DELETE of the events published more than retention_days ago; returns their number; does not commit\n    commit: commits the transaction of the connection\n    close: releases the pool\nEvery method but disconnect and close, and the constructor for a malformed URL, raises SEOutboxStoreError (erp_models.exceptions.errors) when the database refuses.\n\nRELAY\n\nerp_outbox.service.outbox_relay.outbox_relay:\nclass OutboxRelay[ConnectionT](Runnable):\n    BATCH_SIZE: ClassVar[int] = 1000\n    RETENTION_DAYS: ClassVar[int] = 7\n    store: OutboxStore[ConnectionT]\n    publisher: Publisher  # erp_outbox.storage.publisher.publisher.Publisher, unchanged\n    batch_size: int\n    retention_days: int\n    connection: Optional[ConnectionT]  # None until initialize() and after close()\n    published_count: int  # events published, marked and committed by run()\n    deleted_count: int  # old published events deleted by run()\n    def __init__(self, store: OutboxStore[ConnectionT], publisher: Publisher, batch_size: int = BATCH_SIZE, retention_days: int = RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None  # connect, then create_table; raises SEOutboxStoreError\n    def run(self) -> None  # one batch; raises SEOutboxStoreError\n    def close(self) -> None  # disconnects; does not close the store\n\nerp_outbox.service.factories.relay:\nclass RelayFactory(RunnableFactory[OutboxRelay])  # abstract, unchanged\n\nerp_outbox.service.factories.postgres.postgres_relay:\nclass PostgresRelayFactory(RelayFactory):\n    store: PostgresOutboxStore  # one for every relay of the factory, so that its pool is shared\n    publisher: Publisher\n    batch_size: int\n    retention_days: int\n    def __init__(self, database_url: str, schema: str, publisher: Publisher, batch_size: int = OutboxRelay.BATCH_SIZE, retention_days: int = OutboxRelay.RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def create(self) -> OutboxRelay  # a new relay, not yet initialised",
    "done_when": "`uv run --all-packages pytest backend/shared/outbox/tests -n 2` passes with no test skipped, `uv run --all-packages mypy backend/shared/outbox/src backend/shared/metering/src`, `uv run ruff check backend/shared/outbox` and `uv run pytest tests/conventions -n 2` pass, and no file of backend/shared/outbox/src names sqlite.",
    "interface": "TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test once initialised\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nbackend/shared/outbox/tests/statement_recorder/statement_recorder.py, imported as backend.shared.outbox.tests.statement_recorder.statement_recorder:\n\nclass StatementRecorder:\n    statements: List[str]  # every statement run since attach(), in order; BEGIN and COMMIT are not among them\n    def __init__(self) -> None\n    def attach(self, engine: sqlalchemy.Engine) -> None\n    def detach(self) -> None\n    def explain(self, connection: sqlalchemy.Connection, position: int = -1) -> str  # the text of EXPLAIN of one recorded statement with its own parameters\n\nFixtures of backend/shared/outbox/tests/conftest.py:\n    outbox_database -> Iterator[OutboxDatabase]  # session scope\n    schema -> Iterator[str]  # function scope, a new schema dropped after the test\n\nTABLE\n\nerp_outbox.storage.outbox_event.outbox_event:\nclass OutboxEvent(NamedTuple):\n    sequence: int\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nerp_outbox.storage.outbox_event.outbox_event_table:\nclass OutboxEventTable:\n    NAME: ClassVar[str] = \"outbox_event\"\n    schema: str\n    metadata: sqlalchemy.MetaData\n    table: sqlalchemy.Table  # columns sequence, event_id, event_type, company_id, occurred_at, payload, published_at\n    def __init__(self, schema: str) -> None\nIndexes: outbox_event_pkey (sequence), outbox_event_event_id_key (event_id), ix_outbox_event_waiting (sequence, where published_at is null), ix_outbox_event_published_at (published_at, where published_at is not null).\n\nSTORE\n\nerp_outbox.storage.outbox:\nclass OutboxStore[ConnectionT](ABC):  # every method is abstract\n    def connect(self) -> ConnectionT\n    def disconnect(self, connection: ConnectionT) -> None\n    def create_table(self, connection: ConnectionT) -> None\n    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None\n    def lock(self, connection: ConnectionT) -> bool\n    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]\n    def mark_published(self, connection: ConnectionT, sequences: List[int]) -> None\n    def delete_published(self, connection: ConnectionT, retention_days: int) -> int\n    def commit(self, connection: ConnectionT) -> None\n    def close(self) -> None\n\nerp_outbox.storage.postgres.postgres_outbox:\nclass PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):\n    engine: sqlalchemy.Engine  # pooled, lazy: no connection is opened before connect()\n    schema: str\n    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None\n        # takes postgresql:// and postgresql+psycopg://, always runs on psycopg 3\nBehaviour:\n    connect: a pooled connection whose transactions the caller commits\n    disconnect: drops what was not committed and gives the connection back to the pool; never raises\n    create_table: creates the table and its indexes when missing, and commits; safe from two connections at once; creates no schema\n    add: one insert in the caller's open transaction; never commits or rolls back\n    lock: takes the relay lock of this schema until the end of the transaction, without waiting; False when another connection holds it\n    pending: at most limit waiting events, by sequence\n    mark_published: one UPDATE of exactly these sequences, published_at from the clock of the database; does not commit; raises when one of them is unknown or already published\n    delete_published: one DELETE of the events published more than retention_days ago; returns their number; does not commit\n    commit: commits the transaction of the connection\n    close: releases the pool\nEvery method but disconnect and close, and the constructor for a malformed URL, raises SEOutboxStoreError (erp_models.exceptions.errors) when the database refuses.\n\nRELAY\n\nerp_outbox.service.outbox_relay.outbox_relay:\nclass OutboxRelay[ConnectionT](Runnable):\n    BATCH_SIZE: ClassVar[int] = 1000\n    RETENTION_DAYS: ClassVar[int] = 7\n    store: OutboxStore[ConnectionT]\n    publisher: Publisher  # erp_outbox.storage.publisher.publisher.Publisher, unchanged\n    batch_size: int\n    retention_days: int\n    connection: Optional[ConnectionT]  # None until initialize() and after close()\n    published_count: int  # events published, marked and committed by run()\n    deleted_count: int  # old published events deleted by run()\n    def __init__(self, store: OutboxStore[ConnectionT], publisher: Publisher, batch_size: int = BATCH_SIZE, retention_days: int = RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None  # connect, then create_table; raises SEOutboxStoreError\n    def run(self) -> None  # one batch; raises SEOutboxStoreError\n    def close(self) -> None  # disconnects; does not close the store\n\nerp_outbox.service.factories.relay:\nclass RelayFactory(RunnableFactory[OutboxRelay])  # abstract, unchanged\n\nerp_outbox.service.factories.postgres.postgres_relay:\nclass PostgresRelayFactory(RelayFactory):\n    store: PostgresOutboxStore  # one for every relay of the factory, so that its pool is shared\n    publisher: Publisher\n    batch_size: int\n    retention_days: int\n    def __init__(self, database_url: str, schema: str, publisher: Publisher, batch_size: int = OutboxRelay.BATCH_SIZE, retention_days: int = OutboxRelay.RETENTION_DAYS, logger: Optional[Logger] = None) -> None\n    def create(self) -> OutboxRelay  # a new relay, not yet initialised",
    "wave": 3
  },
  {
    "id": "K08",
    "title": "The usage event writer of erp_metering on the PostgreSQL outbox",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K07"
    ],
    "files": [
      "backend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py"
    ],
    "brief": "Move UsageEventWriter of erp_metering from sqlite3 to the PostgreSQL outbox store. Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md. Code rules: AGENT.md, and the exception-and-log-messages skill for each raise and log.\n\n- The outbox is typed OutboxStore[Connection], with Connection of sqlalchemy, which backend/shared/metering/pyproject.toml already lists. Remove the sqlite3 import.\n- The private helper that stores one envelope opens a connection with outbox.connect(), adds the event, commits with outbox.commit(connection) and always releases with outbox.disconnect(connection), which drops what was not committed. The store raises only SEOutboxStoreError, so nothing else is caught.\n- write runs that helper with asyncio.to_thread: the store is synchronous and now talks to a server over the network, so calling it directly would block the event loop of the service.\n- Keep the rest: SEMeteringUsageEventNotWrittenError raised from the cause, the logs with the ids only and never the cost, the class and method docstrings brought up to date.\n\nChange nothing else: MeteringClient only receives the writer. Add no dependency.\n\nInterface (the tests and the code meet on it): TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # \"\" until initialize(), then postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None\n    def close(self) -> None\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nSTORE, as the writer and its tests use it\n\nerp_outbox.storage.outbox_event.outbox_event:\nclass OutboxEvent(NamedTuple):\n    sequence: int\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nerp_outbox.storage.outbox:\nclass OutboxStore[ConnectionT](ABC):\n    def connect(self) -> ConnectionT  # raises SEOutboxStoreError\n    def disconnect(self, connection: ConnectionT) -> None  # drops what was not committed, never raises\n    def create_table(self, connection: ConnectionT) -> None  # commits\n    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None  # never commits; raises SEOutboxStoreError\n    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]\n    def commit(self, connection: ConnectionT) -> None  # raises SEOutboxStoreError\n    def close(self) -> None  # releases the pool\n    # also lock, mark_published and delete_published, which the writer does not call\n\nerp_outbox.storage.postgres.postgres_outbox:\nclass PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):\n    engine: sqlalchemy.Engine\n    schema: str\n    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None\n\nWRITER\n\nbackend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py, imported as erp_metering.storage.usage_event.usage_event_writer:\n\nclass UsageEventWriter:\n    outbox: OutboxStore[sqlalchemy.Connection]\n    def __init__(self, outbox: OutboxStore[sqlalchemy.Connection], logger: Optional[Logger] = None) -> None\n    async def write(self, event: UsageEvent) -> None\n        # one EventEnvelope of type UsageEvent.EVENT_TYPE, in its own committed transaction, its database work run in a worker thread\n        # raises SEMeteringUsageEventNotWrittenError (erp_models.exceptions.errors) from the SEOutboxStoreError",
    "done_when": "`uv run --all-packages pytest backend/shared/metering/tests backend/shared/outbox/tests -n 2` passes with no test skipped (test_no_sqlite.py included), and `uv run --all-packages mypy backend/shared/metering/src`, `uv run ruff check backend/shared/metering` and `uv run pytest tests/conventions tests/layout -n 2` pass.",
    "interface": "TEST SUPPORT\n\nbackend/shared/outbox/tests/outbox_database/outbox_database.py, imported as backend.shared.outbox.tests.outbox_database.outbox_database:\n\nclass OutboxDatabase(Runnable):  # erp_lifecycle.runnables.runnable.Runnable\n    url: str  # \"\" until initialize(), then postgresql+psycopg://erp_test@127.0.0.1:<port>/erp_test\n    def __init__(self, logger: Optional[Logger] = None) -> None\n    def initialize(self) -> None\n    def close(self) -> None\n    def create_schema(self) -> str  # a new empty schema, committed\n    def drop_schema(self, schema: str) -> None  # with CASCADE\n\nSTORE, as the writer and its tests use it\n\nerp_outbox.storage.outbox_event.outbox_event:\nclass OutboxEvent(NamedTuple):\n    sequence: int\n    envelope: EventEnvelope  # erp_models.events.envelope.EventEnvelope\n\nerp_outbox.storage.outbox:\nclass OutboxStore[ConnectionT](ABC):\n    def connect(self) -> ConnectionT  # raises SEOutboxStoreError\n    def disconnect(self, connection: ConnectionT) -> None  # drops what was not committed, never raises\n    def create_table(self, connection: ConnectionT) -> None  # commits\n    def add(self, connection: ConnectionT, envelope: EventEnvelope) -> None  # never commits; raises SEOutboxStoreError\n    def pending(self, connection: ConnectionT, limit: int) -> List[OutboxEvent]\n    def commit(self, connection: ConnectionT) -> None  # raises SEOutboxStoreError\n    def close(self) -> None  # releases the pool\n    # also lock, mark_published and delete_published, which the writer does not call\n\nerp_outbox.storage.postgres.postgres_outbox:\nclass PostgresOutboxStore(OutboxStore[sqlalchemy.Connection]):\n    engine: sqlalchemy.Engine\n    schema: str\n    def __init__(self, database_url: str, schema: str, logger: Optional[Logger] = None) -> None\n\nWRITER\n\nbackend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py, imported as erp_metering.storage.usage_event.usage_event_writer:\n\nclass UsageEventWriter:\n    outbox: OutboxStore[sqlalchemy.Connection]\n    def __init__(self, outbox: OutboxStore[sqlalchemy.Connection], logger: Optional[Logger] = None) -> None\n    async def write(self, event: UsageEvent) -> None\n        # one EventEnvelope of type UsageEvent.EVENT_TYPE, in its own committed transaction, its database work run in a worker thread\n        # raises SEMeteringUsageEventNotWrittenError (erp_models.exceptions.errors) from the SEOutboxStoreError",
    "wave": 4
  },
  {
    "id": "K09",
    "title": "README and graph of erp_outbox, and the pages that point to its factory",
    "agent": "doc-writer",
    "depends_on": [
      "K07"
    ],
    "files": [
      "backend/shared/outbox/README.md",
      "backend/shared/outbox/.graphify/**",
      "backend/shared/lifecycle/README.md",
      "backend/shared/README.md",
      "backend/shared/testing/README.md",
      "backend/shared/testing/.graphify/**"
    ],
    "brief": "Bring the README of erp_outbox up to date with the PostgreSQL store, redraw its graph, and repair the pages that name the SQLite classes. Use the readme skill (TKT-29, docs/harness/rules/tkt-29.md). Sources: the code of backend/shared/outbox/src, D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), D596 (docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md. Write in plain British English, without em dashes, and state nothing the code or these pages do not show.\n\nbackend/shared/outbox/README.md:\n- The badge, the status note (built by T0.10, moved to PostgreSQL by T1.54), the Mermaid diagram, the structure, the usage example, the list of what is not built yet and the testing section no longer speak of SQLite.\n- How it works: the table outbox_event in the schema of each service, created by the store when it is missing, while the schema itself belongs to the service; add in the transaction of the change, and for an asynchronous service await connection.run_sync(store.add, envelope); one relay at a time through a lock held for the transaction of each batch; one batch of at most 1,000 events per pass, marked in one statement; the events published more than 7 days ago deleted after the batch; another pass to schedule when the batch was full; at least once when a relay fails.\n- The database URL may hold a password: it is never logged, and neither is a payload.\n- Testing: the command is uv run --all-packages pytest backend/shared/outbox/tests -n 2. The tests start a real PostgreSQL server from the image pinned in infra/compose/compose.yaml with Docker, and fail when it cannot start.\n- The text under the graph names the most connected nodes of the NEW graph report.\n\nbackend/shared/lifecycle/README.md: its example of a factory links to the SQLite factory, which is removed. Link to PostgresRelayFactory in backend/shared/outbox/src/erp_outbox/service/factories/postgres/postgres_relay.py. Change nothing else there.\n\nbackend/shared/README.md: change only what is no longer true of erp_outbox, if anything. The graphs of backend and backend/shared belong to no task: the integration redraws them.\n\nAlso update backend/shared/testing/README.md and its graph for the new class PostgresContainer, which starts PostgreSQL with Docker.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/outbox` has run, `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/outbox` and `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/lifecycle` print nothing, and neither README names a SQLite class or links to a removed file.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K10",
    "title": "README and graph of erp_metering",
    "agent": "doc-writer",
    "depends_on": [
      "K08"
    ],
    "files": [
      "backend/shared/metering/README.md",
      "backend/shared/metering/.graphify/**"
    ],
    "brief": "Bring the README of erp_metering up to date with the PostgreSQL outbox and redraw its graph. Use the readme skill (TKT-29, docs/harness/rules/tkt-29.md). Sources: backend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py, D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), the section 'The outbox, in every schema' of docs/specs/03-technical/data-model/README.md. Write in plain British English, without em dashes, and state nothing the code or these pages do not show.\n\n- Status note: T1.54 moves the usage events to the PostgreSQL outbox.\n- Step 'Emit' of How it works: the event is written to the table outbox_event of the service's schema, in a transaction of its own, from a worker thread so that the event loop is never blocked; an event that cannot be written raises SEMeteringUsageEventNotWrittenError.\n- Testing: the command is uv run --all-packages pytest backend/shared/metering/tests -n 2. The outbox of the tests is a real PostgreSQL server, started by the test support of backend/shared/outbox/tests/outbox_database with Docker.\n- The text under the graph names the most connected nodes of the NEW graph report.\n- Change nothing of the sections on the budget, the reservation and the legal duty, which the ticket does not touch.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/metering` has run and `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/metering` prints nothing.",
    "interface": "",
    "wave": 5
  }
]
```

</details>
