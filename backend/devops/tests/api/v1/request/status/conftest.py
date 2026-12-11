from __future__ import annotations

from typing import Iterator

import pytest
from fastapi.testclient import TestClient

from erp_devops.api.app import AppFactory
from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.v1.request.status.seeder import RequestStatusSeeder
from tests.api.v1.ticket_filing import TicketFiling


@pytest.fixture
def client(devops_config: DevOpsConfig) -> Iterator[TestClient]:
    """Serve a test client of the application for the duration of a test.

    Args:
        devops_config (DevOpsConfig): The configuration of the DevOps service.

    Yields:
        TestClient: The test client, inside its lifespan.
    """
    with TestClient(AppFactory(devops_config).build()) as test_client:
        yield test_client


@pytest.fixture
def seed(tickets: TicketFiling) -> RequestStatusSeeder:
    """Build the seeder that files the submissions the requests come from.

    Args:
        tickets (TicketFiling): The fake filing of tickets.

    Returns:
        RequestStatusSeeder: The seeder.
    """
    return RequestStatusSeeder(tickets)
