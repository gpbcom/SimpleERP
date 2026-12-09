from __future__ import annotations

import logging
from inspect import iscoroutinefunction

import pytest

from erp_models.schema.responses.platform.health.enums import HealthState
from erp_models.schema.responses.platform.health.status import HealthStatus
from erp_platform.service.health.health import HealthService


class TestHealthService:
    def test_get_is_a_coroutine_function(self) -> None:
        assert iscoroutinefunction(HealthService.get)

    def test_a_given_logger_is_kept(self) -> None:
        logger = logging.getLogger("tests.health_service")

        assert HealthService(logger).logger is logger

    async def test_the_single_resource_answers_ok(self) -> None:
        assert await HealthService().get(None) == HealthStatus(status=HealthState.OK)

    async def test_two_answers_are_equal(self) -> None:
        service = HealthService()

        assert await service.get(None) == await service.get(None)

    async def test_the_answer_writes_a_log_line_through_the_given_logger(
        self, caplog: pytest.LogCaptureFixture
    ) -> None:
        logger = logging.getLogger("tests.health_service")

        with caplog.at_level(logging.DEBUG, logger="tests.health_service"):
            await HealthService(logger).get(None)

        records = [record for record in caplog.records if record.name == "tests.health_service"]
        assert records
        assert all(record.levelno in (logging.DEBUG, logging.INFO) for record in records)
