from __future__ import annotations

import logging

import pytest

from erp_devops.service.platform.health import HealthService
from erp_models.schema.responses.platform.health.enums import HealthState
from erp_models.schema.responses.platform.health.status import HealthStatus


class TestHealthService:
    async def test_the_get_answers_ok(self) -> None:
        health = await HealthService().get(None)

        assert isinstance(health, HealthStatus)
        assert health.status == HealthState.OK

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

    async def test_the_first_record_of_the_get_is_an_info_start_line(self, caplog: pytest.LogCaptureFixture) -> None:
        with caplog.at_level(logging.DEBUG):
            await HealthService().get(None)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
