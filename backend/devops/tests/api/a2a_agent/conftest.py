from __future__ import annotations

from typing import Iterator

import pytest
from fastapi import FastAPI
from starlette.testclient import TestClient

from erp_devops.api.app import AppFactory
from erp_models.configuration.platform.devops import DevOpsConfig
from tests.api.v1.request.status.seeder import RequestStatusSeeder
from tests.api.v1.ticket_filing import TicketFiling


@pytest.fixture
def application(devops_config: DevOpsConfig) -> FastAPI:
    """Build the back-end application of the test configuration.

    Args:
        devops_config (DevOpsConfig): The configuration of the test service.

    Returns:
        The application built by ``AppFactory``.
    """
    return AppFactory(devops_config).build()


@pytest.fixture
def backend(application: FastAPI) -> Iterator[TestClient]:
    """Serve the application to a test client for the length of one test.

    Args:
        application (FastAPI): The application to serve.

    Yields:
        The test client of the application.
    """
    with TestClient(application) as test_client:
        yield test_client


@pytest.fixture
def client(backend: TestClient) -> TestClient:
    """Give the test client of the back end under the name the agent tests use.

    Args:
        backend (TestClient): The test client of the back end.

    Returns:
        The same test client.
    """
    return backend


@pytest.fixture
def seed(tickets: TicketFiling) -> RequestStatusSeeder:
    """Build the seeder that files the tickets of the request statuses.

    Args:
        tickets (TicketFiling): The ticket filing of the test database.

    Returns:
        The seeder of request statuses.
    """
    return RequestStatusSeeder(tickets)
