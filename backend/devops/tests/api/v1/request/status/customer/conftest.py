from __future__ import annotations

from typing import Callable

import pytest
from fastapi.testclient import TestClient

from tests.api.v1.request.status.opener import RequestOpener
from tests.api.v1.request.status.seeder import RequestStatusSeeder


@pytest.fixture
def opener(client: TestClient, seed: RequestStatusSeeder) -> RequestOpener:
    return RequestOpener(client, seed)


@pytest.fixture
def open_request(opener: RequestOpener) -> Callable[[int], None]:
    return opener.open


@pytest.fixture
def ship_request(opener: RequestOpener) -> Callable[[int], None]:
    return opener.ship
