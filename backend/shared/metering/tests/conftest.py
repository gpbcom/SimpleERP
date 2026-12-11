from __future__ import annotations

# Standard library imports
from decimal import Decimal
from typing import AsyncIterator, Callable, Iterator, List

# Third-party imports
import httpx
import pytest
import pytest_asyncio

# First-party imports
from backend.shared.metering.tests.stand_in.stand_in_metering_server import StandInMeteringServer
from backend.shared.outbox.tests.outbox_database.outbox_database import OutboxDatabase
from erp_logging.context.log_context import LogContext
from erp_models.events.envelope import EventEnvelope
from erp_models.ids.company_id import CompanyId
from erp_models.ids.user_id import UserId
from erp_models.money.money import Money
from erp_models.schema.metering.paid_call import PaidCall
from erp_outbox.storage.postgres.postgres_outbox import PostgresOutboxStore


@pytest.fixture(autouse=True)
def clean_log_context() -> Iterator[None]:
    """Clear the log context before and after each test, so that one test's context never leaks into another.

    Yields:
        None: Nothing, the test runs between the two clears.
    """
    LogContext.clear()
    yield
    LogContext.clear()


@pytest.fixture
def metering_server() -> Iterator[StandInMeteringServer]:
    """Serve a stand-in metering server for one test, and close it afterwards.

    Yields:
        StandInMeteringServer: The running stand-in server.
    """
    server = StandInMeteringServer()
    server.serve()
    yield server
    server.close()


@pytest_asyncio.fixture
async def metering_http(metering_server: StandInMeteringServer) -> AsyncIterator[httpx.AsyncClient]:
    """Open an HTTP client on the stand-in metering server, and close it afterwards.

    Args:
        metering_server (StandInMeteringServer): The running stand-in server.

    Yields:
        httpx.AsyncClient: The client, whose base URL is the server's.
    """
    client = httpx.AsyncClient(base_url=metering_server.url)
    yield client
    await client.aclose()


@pytest.fixture(scope="session")
def outbox_database() -> Iterator[OutboxDatabase]:
    """Start one PostgreSQL server for the whole session, and close it at its end.

    Yields:
        OutboxDatabase: The running database.
    """
    database = OutboxDatabase()
    database.initialize()
    yield database
    database.close()


@pytest.fixture
def schema(outbox_database: OutboxDatabase) -> Iterator[str]:
    """Create one schema of the database for a test, and drop it afterwards.

    Args:
        outbox_database (OutboxDatabase): The running database.

    Yields:
        str: The name of the schema.
    """
    name = outbox_database.create_schema()
    yield name
    outbox_database.drop_schema(name)


@pytest.fixture
def outbox_writer(outbox_database: OutboxDatabase, schema: str) -> Iterator[PostgresOutboxStore]:
    """Build an outbox store with its table in the test's schema, and close it afterwards.

    Args:
        outbox_database (OutboxDatabase): The running database.
        schema (str): The schema of the test.

    Yields:
        PostgresOutboxStore: The store whose table exists.
    """
    store = PostgresOutboxStore(outbox_database.url, schema)
    connection = store.connect()
    store.create_table(connection)
    store.disconnect(connection)
    yield store
    store.close()


@pytest.fixture
def outbox_events(outbox_writer: PostgresOutboxStore) -> Iterator[Callable[[], List[EventEnvelope]]]:
    """Give a reader of the envelopes the outbox holds, still pending, and release its connection afterwards.

    Args:
        outbox_writer (PostgresOutboxStore): The store to read.

    Yields:
        Callable[[], List[EventEnvelope]]: A function that returns the pending envelopes, up to 1000.
    """
    connection = outbox_writer.connect()
    yield lambda: (lambda events: (connection.rollback(), events)[1])(
        [event.envelope for event in outbox_writer.pending(connection, 1000)]
    )
    outbox_writer.disconnect(connection)


@pytest.fixture
def paid_call_factory() -> Callable[..., PaidCall]:
    """Give a function that builds a paid call of the ``C-TEST-1`` company, with an amount in euros.

    Returns:
        Callable[..., PaidCall]: The builder, which takes ``amount``, ``legal_duty`` and ``user_id``.
    """
    return lambda amount=Decimal("10.00"), legal_duty=False, user_id=None: PaidCall(
        company_id=CompanyId(value="C-TEST-1"),
        module="sales",
        feature="quotes",
        estimated_cost=Money(amount=amount, currency="EUR"),
        user_id=UserId(value=user_id) if user_id else None,
        legal_duty=legal_duty,
    )
