from __future__ import annotations

from typing import Iterator

import pytest
from starlette.testclient import TestClient

from erp_devops.api.app import AppFactory
from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.v1.request.status.seeder import RequestStatusSeeder
from tests.api.v1.ticket_filing import TicketFiling


@pytest.fixture
def client(devops_config: DevOpsConfig) -> Iterator[TestClient]:
    """Serve the whole application in a test client, for the duration of one test.

    Args:
        devops_config (DevOpsConfig): The configuration of the application under test.

    Yields:
        TestClient: A client of the started application, closed when the test ends.
    """
    with TestClient(AppFactory(devops_config).build()) as test_client:
        yield test_client


@pytest.fixture
def seed(tickets: TicketFiling) -> RequestStatusSeeder:
    """Build the seeder that files a request and its owner company.

    Args:
        tickets (TicketFiling): The filing of the tickets of the test database.

    Returns:
        RequestStatusSeeder: The seeder, called with a subject, a request number and a company.
    """
    return RequestStatusSeeder(tickets)
