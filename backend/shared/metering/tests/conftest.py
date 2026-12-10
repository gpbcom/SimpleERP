from __future__ import annotations

# Standard library imports
from decimal import Decimal
from pathlib import Path
from typing import AsyncIterator, Callable, Iterator, List

# Third-party imports
import httpx
import pytest
import pytest_asyncio

# First-party imports
from backend.shared.metering.tests.stand_in.stand_in_metering_server import StandInMeteringServer
from erp_logging.context.log_context import LogContext
from erp_models.events.envelope import EventEnvelope
from erp_models.ids.company_id import CompanyId
from erp_models.ids.user_id import UserId
from erp_models.money.money import Money
from erp_models.schema.metering.paid_call import PaidCall
from erp_outbox.storage.sqlite.sqlite_outbox import SqliteOutboxStore


@pytest.fixture(autouse=True)
def clean_log_context() -> Iterator[None]:
    LogContext.clear()
    yield
    LogContext.clear()


@pytest.fixture
def metering_server() -> Iterator[StandInMeteringServer]:
    server = StandInMeteringServer()
    server.serve()
    yield server
    server.close()


@pytest_asyncio.fixture
async def metering_http(metering_server: StandInMeteringServer) -> AsyncIterator[httpx.AsyncClient]:
    client = httpx.AsyncClient(base_url=metering_server.url)
    yield client
    await client.aclose()


@pytest.fixture
def outbox_writer(tmp_path: Path) -> SqliteOutboxStore:
    store = SqliteOutboxStore(tmp_path / "metering.db")
    connection = store.connect()
    store.create_table(connection)
    connection.close()
    return store


@pytest.fixture
def outbox_events(outbox_writer: SqliteOutboxStore) -> Iterator[Callable[[], List[EventEnvelope]]]:
    connection = outbox_writer.connect()
    yield lambda: (lambda events: (connection.rollback(), events)[1])(outbox_writer.pending(connection))
    connection.close()


@pytest.fixture
def paid_call_factory() -> Callable[..., PaidCall]:
    return lambda amount=Decimal("10.00"), legal_duty=False, user_id=None: PaidCall(
        company_id=CompanyId(value="C-TEST-1"),
        module="sales",
        feature="quotes",
        estimated_cost=Money(amount=amount, currency="EUR"),
        user_id=UserId(value=user_id) if user_id else None,
        legal_duty=legal_duty,
    )
