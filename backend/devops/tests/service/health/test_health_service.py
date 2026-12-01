from __future__ import annotations

import logging
from typing import Callable, Tuple

import pytest

from erp_devops.models.base.no_payload import NoPayload
from erp_devops.models.exceptions import SEOperationNotSupportedError
from erp_devops.models.health.enums import ServiceHealthState
from erp_devops.models.health.service_health import ServiceHealth
from erp_devops.service.health.health_service import HealthService


class TestHealthService:
    async def test_the_get_answers_ok(self) -> None:
        health = await HealthService().get(None)

        assert isinstance(health, ServiceHealth)
        assert health.status == ServiceHealthState.OK

    async def test_two_gets_give_equal_values(self) -> None:
        service = HealthService()

        assert await service.get(None) == await service.get(None)

    async def test_the_get_writes_a_log_line_through_the_given_logger(self, caplog: pytest.LogCaptureFixture) -> None:
        logger = logging.getLogger("tests.devops_health_service")

        with caplog.at_level(logging.DEBUG, logger="tests.devops_health_service"):
            await HealthService(logger).get(None)

        records = [record for record in caplog.records if record.name == "tests.devops_health_service"]
        assert records
        assert all(record.levelno in (logging.DEBUG, logging.INFO) for record in records)

    @pytest.mark.parametrize(
        ("name", "arguments"),
        [
            ("create", (NoPayload(),)),
            ("update", (None, NoPayload())),
            ("delete", (None,)),
            ("list", (NoPayload(),)),
        ],
    )
    async def test_an_unsupported_operation_is_refused(self, name: str, arguments: Tuple[object, ...]) -> None:
        operation: Callable[..., object] = getattr(HealthService(), name)

        with pytest.raises(SEOperationNotSupportedError):
            await operation(*arguments)  # type: ignore[misc]
