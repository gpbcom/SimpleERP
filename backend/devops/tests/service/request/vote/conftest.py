from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import pytest

from erp_devops.service.request.status import RequestStatusService
from erp_devops.service.request.vote import RequestVoteService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.status import RequestStatusConfig
from tests.service.request.vote.support.decliner import Decliner
from tests.support.postgres.ticket_filer import TicketFiler
from tests.support.triage.fixed_clock import FixedClock

OWNER_COMPANY = "Acme SARL"
OWNER_REPORTER = "Jean Dupont"
TITLE = "Export the invoices to a spreadsheet"
REASON = "It does not fit the product for now."
THRESHOLD = 25
NOW = datetime(2026, 6, 1, 12, 0, tzinfo=UTC)
DECLINED_AT = datetime(2026, 5, 1, 9, 0, tzinfo=UTC)
CATALOG_TEXT = """\
texts:
  received: We have received your request.
  studied: We are looking at your request.
  planned: Your request is planned for release {release}.
  shipped: Your request ships in release {release}.
  declined: We will not do your request. {reason}
  studied-again: Enough companies asked for it, so we look at it again.
  factory-offer: This need is specific to your company, so we offer you the feature factory.
  factory-offer-reason: The need is specific to one company.
ai_disclosure: This message was written by the DevOps agents of SimpleERP, an AI.
"""


@pytest.fixture
def config(tmp_path: Path) -> RequestStatusConfig:
    """Write the test notice catalogue in a file and build the status configuration with the vote threshold.

    Args:
        tmp_path (Path): The temporary folder of the test.

    Returns:
        RequestStatusConfig: The configuration of the status service.
    """
    catalog = tmp_path / "request-notices.yaml"
    catalog.write_text(CATALOG_TEXT, encoding="utf-8")
    return RequestStatusConfig(vote_threshold=THRESHOLD, notice_catalog_path=str(catalog))


@pytest.fixture
def intake() -> IntakeConfig:
    """Build the default intake configuration.

    Returns:
        IntakeConfig: The intake configuration.
    """
    return IntakeConfig()


@pytest.fixture
def clock() -> FixedClock:
    """Build a clock fixed at the current time of the test.

    Returns:
        FixedClock: The clock the services read.
    """
    return FixedClock(NOW)


@pytest.fixture
def statuses(
    config: RequestStatusConfig, intake: IntakeConfig, database: Database, clock: FixedClock
) -> RequestStatusService:
    """Build the status service on the database and the clock of the test.

    Args:
        config (RequestStatusConfig): The configuration of the status service.
        intake (IntakeConfig): The intake configuration.
        database (Database): The open database of the test.
        clock (FixedClock): The clock the service reads.

    Returns:
        RequestStatusService: The status service.
    """
    return RequestStatusService(config, intake, database, clock=clock.now)


@pytest.fixture
def service(
    config: RequestStatusConfig,
    intake: IntakeConfig,
    database: Database,
    statuses: RequestStatusService,
    clock: FixedClock,
) -> RequestVoteService:
    """Build the vote service on the status service and the clock of the test.

    Args:
        config (RequestStatusConfig): The configuration of the status service.
        intake (IntakeConfig): The intake configuration.
        database (Database): The open database of the test.
        statuses (RequestStatusService): The status service.
        clock (FixedClock): The clock the service reads.

    Returns:
        RequestVoteService: The vote service under test.
    """
    return RequestVoteService(config, intake, database, statuses=statuses, clock=clock.now)


@pytest.fixture
def notices(database: Database) -> RequestStatusRepository:
    """Build the status repository that reads the notices.

    Args:
        database (Database): The open database of the test.

    Returns:
        RequestStatusRepository: The repository of the statuses and their notices.
    """
    return RequestStatusRepository(database)


@pytest.fixture
def decline(tickets: TicketFiler, statuses: RequestStatusService) -> Decliner:
    """Build the filer that reports a request and declines it.

    Args:
        tickets (TicketFiler): The filer of the tickets of the test.
        statuses (RequestStatusService): The status service.

    Returns:
        Decliner: The filer of declined requests.
    """
    return Decliner(tickets, statuses, OWNER_COMPANY, OWNER_REPORTER, TITLE, REASON, DECLINED_AT)
