from __future__ import annotations

from typing import Awaitable, Callable

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.request.status.opener import RequestOpener
from tests.api.v1.request.status.seeder import RequestStatusSeeder


@pytest.fixture
def opener(client: TestClient, seed: RequestStatusSeeder) -> RequestOpener:
    """Build the opener of requests of the test client.

    Args:
        client (TestClient): The test client of the application.
        seed (RequestStatusSeeder): The seeder of the submissions.

    Returns:
        RequestOpener: The opener.
    """
    return RequestOpener(client, seed)


@pytest.fixture
def open_request(opener: RequestOpener) -> Callable[[int], Awaitable[None]]:
    """Give the function that opens one request.

    Args:
        opener (RequestOpener): The opener of requests.

    Returns:
        Callable[[int], Awaitable[None]]: The function that seeds and opens the request of a number.
    """
    return opener.open


@pytest.fixture
def ship_request(opener: RequestOpener) -> Callable[[int], Awaitable[None]]:
    """Give the function that opens and ships one request.

    Args:
        opener (RequestOpener): The opener of requests.

    Returns:
        Callable[[int], Awaitable[None]]: The function that seeds, opens and ships the request of a number.
    """
    return opener.ship
