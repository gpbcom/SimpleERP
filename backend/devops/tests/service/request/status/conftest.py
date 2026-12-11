from __future__ import annotations

from datetime import UTC, datetime
from functools import partial
from pathlib import Path
from typing import Awaitable, Callable

import pytest

from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.request import RequestRepository
from erp_devops.storage.request.status import RequestStatusRepository
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.catalogs.request.notice import RequestNoticeCatalog
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.status import RequestStatusConfig
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.vote.vote import RequestVote
from tests.service.request.status.seeding.seeding import cast_vote, make_change, seed_record
from tests.support.postgres.ticket_filer import TicketFiler
from tests.support.triage.fixed_clock import FixedClock

CATALOG_TEXT = """\
texts:
  received: We have received your request.
  studied: We have looked at your request.
  planned: Your request is planned for release {release}.
  shipped: Your request is delivered in release {release}.
  declined: "We will not do your request. The reason is: {reason}"
  studied-again: We are looking at your declined request again.
  factory-offer: This need is specific to your company. The feature factory can build it for you.
  factory-offer-reason: This need is useful to one company only.
ai_disclosure: This message was written by the DevOps agents of SimpleERP, an AI.
"""


@pytest.fixture
def now() -> datetime:
    """Give the current time of the test.

    Returns:
        datetime: The 1 December 2026 at noon.
    """
    return datetime(2026, 12, 1, 12, 0, tzinfo=UTC)


@pytest.fixture
def changed_at() -> datetime:
    """Give the time at which the seeded status changes are made.

    Returns:
        datetime: The 30 November 2026 at half past nine.
    """
    return datetime(2026, 11, 30, 9, 30, tzinfo=UTC)


@pytest.fixture
def clock(now: datetime) -> FixedClock:
    """Build a clock fixed at the current time of the test.

    Args:
        now (datetime): The current time of the test.

    Returns:
        FixedClock: The clock the service reads, which a test can move.
    """
    return FixedClock(now)


@pytest.fixture
def intake_config() -> IntakeConfig:
    """Build the default intake configuration.

    Returns:
        IntakeConfig: The intake configuration.
    """
    return IntakeConfig()


@pytest.fixture
def config(tmp_path: Path) -> RequestStatusConfig:
    """Write the test notice catalogue in a file and point the status configuration at it.

    Args:
        tmp_path (Path): The temporary folder of the test.

    Returns:
        RequestStatusConfig: The configuration of the status service.
    """
    catalog = tmp_path / "request-notices.yaml"
    catalog.write_text(CATALOG_TEXT, encoding="utf-8")
    return RequestStatusConfig(notice_catalog_path=str(catalog))


@pytest.fixture
def catalog(config: RequestStatusConfig) -> RequestNoticeCatalog:
    """Load the notice catalogue named by the configuration.

    Args:
        config (RequestStatusConfig): The configuration of the status service.

    Returns:
        RequestNoticeCatalog: The catalogue of the notice texts.
    """
    return RequestNoticeCatalog.load(Path(config.notice_catalog_path))


@pytest.fixture
def statuses(database: Database) -> RequestStatusRepository:
    """Build the status repository on the database of the test.

    Args:
        database (Database): The open database of the test.

    Returns:
        RequestStatusRepository: The repository of the statuses.
    """
    return RequestStatusRepository(database)


@pytest.fixture
def votes(database: Database) -> RequestVoteRepository:
    """Build the vote repository on the database of the test.

    Args:
        database (Database): The open database of the test.

    Returns:
        RequestVoteRepository: The repository of the votes.
    """
    return RequestVoteRepository(database)


@pytest.fixture
def requests(database: Database) -> RequestRepository:
    """Build the request repository on the database of the test.

    Args:
        database (Database): The open database of the test.

    Returns:
        RequestRepository: The repository of the requests.
    """
    return RequestRepository(database)


@pytest.fixture
def service(
    config: RequestStatusConfig,
    intake_config: IntakeConfig,
    database: Database,
    statuses: RequestStatusRepository,
    votes: RequestVoteRepository,
    requests: RequestRepository,
    catalog: RequestNoticeCatalog,
    clock: FixedClock,
) -> RequestStatusService:
    """Build the status service on the repositories, the catalogue and the clock of the test.

    Args:
        config (RequestStatusConfig): The configuration of the status service.
        intake_config (IntakeConfig): The intake configuration.
        database (Database): The open database of the test.
        statuses (RequestStatusRepository): The repository of the statuses.
        votes (RequestVoteRepository): The repository of the votes.
        requests (RequestRepository): The repository of the requests.
        catalog (RequestNoticeCatalog): The catalogue of the notice texts.
        clock (FixedClock): The clock the service reads.

    Returns:
        RequestStatusService: The service under test.
    """
    return RequestStatusService(
        config,
        intake_config,
        database,
        statuses=statuses,
        votes=votes,
        requests=requests,
        catalog=catalog,
        clock=clock.now,
    )


@pytest.fixture
def seed(tickets: TicketFiler) -> Callable[..., Awaitable[None]]:
    """Give the function that files one reported request on the ticket repository.

    Args:
        tickets (TicketFiler): The filer of the tickets of the test.

    Returns:
        Callable[..., Awaitable[None]]: ``seed_record`` bound to the filer.
    """
    return partial(seed_record, tickets)


@pytest.fixture
def vote(votes: RequestVoteRepository, now: datetime) -> Callable[..., Awaitable[RequestVote]]:
    """Give the function that casts one vote at the current time of the test.

    Args:
        votes (RequestVoteRepository): The repository of the votes.
        now (datetime): The current time of the test.

    Returns:
        Callable[..., Awaitable[RequestVote]]: ``cast_vote`` bound to the repository and the time.
    """
    return partial(cast_vote, votes, now)


@pytest.fixture
def change(changed_at: datetime) -> Callable[..., RequestStatus]:
    """Give the function that builds one status change at the change time of the test.

    Args:
        changed_at (datetime): The time of the changes.

    Returns:
        Callable[..., RequestStatus]: ``make_change`` bound to the time.
    """
    return partial(make_change, changed_at)
