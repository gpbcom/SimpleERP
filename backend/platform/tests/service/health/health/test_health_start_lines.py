from __future__ import annotations

import logging

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.service.health.health import HealthService


class TestStartLines:
    LOGGER_NAME = "tests.health_service.start"

    async def call(self, service: HealthService, operation: str) -> None:
        match operation:
            case "create":
                await service.create(NoPayload())
            case "get":
                await service.get(None)
            case "update":
                await service.update(None, NoPayload())
            case "delete":
                await service.delete(None)
            case _:
                await service.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        service = HealthService(logging.getLogger(self.LOGGER_NAME))

        with caplog.at_level(logging.DEBUG, logger=self.LOGGER_NAME):
            try:
                await self.call(service, operation)
            except SEOperationNotSupportedError:
                assert operation != "get"

        records = [record for record in caplog.records if record.name == self.LOGGER_NAME]
        assert records
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_still_raises_after_its_start_line(self, operation: str) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.call(HealthService(), operation)
