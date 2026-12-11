from __future__ import annotations

import logging

import pytest

from erp_devops.service.platform.health import HealthService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestHealthServiceUnsupportedOperations:
    async def attempt(self, service: HealthService, operation: str) -> None:
        match operation:
            case "create":
                await service.create(NoPayload())
            case "update":
                await service.update(None, NoPayload())
            case "delete":
                await service.delete(None)
            case _:
                await service.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_operation_the_service_does_not_offer_is_refused(self, operation: str) -> None:
        service = HealthService()

        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(service, operation)

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_logs_an_info_start_line_before_it_is_refused(
        self, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await self.attempt(HealthService(), operation)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
