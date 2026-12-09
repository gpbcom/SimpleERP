from __future__ import annotations

from typing import Callable

import pytest

from erp_devops.service.request.status import RequestStatusService
from erp_models.records.request.enums import RequestState

REQUEST = 101


@pytest.fixture
async def reported(seed: Callable) -> int:
    await seed("sub-0001", REQUEST)
    return REQUEST


@pytest.fixture
async def shipped(service: RequestStatusService, seed: Callable, change: Callable) -> int:
    await seed("sub-0001", REQUEST)
    await service.create(change(REQUEST, RequestState.PLANNED, release="1.2.0"))
    await service.create(change(REQUEST, RequestState.SHIPPED, release="1.2.0"))
    return REQUEST


@pytest.fixture
async def offered(service: RequestStatusService, seed: Callable) -> int:
    await seed("sub-0001", REQUEST)
    await service.offer_factory(REQUEST)
    return REQUEST
