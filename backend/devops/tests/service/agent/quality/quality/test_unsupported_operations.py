from __future__ import annotations

import logging

import pytest

from erp_devops.service.agent.quality import QualityService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestQualityServiceUnsupportedOperations:
    async def attempt(self, quality_service: QualityService, operation: str) -> None:
        match operation:
            case "create":
                await quality_service.create(NoPayload())
            case "get":
                await quality_service.get(None)
            case "update":
                await quality_service.update(None, NoPayload())
            case "delete":
                await quality_service.delete(None)
            case _:
                await quality_service.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, quality_service: QualityService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(quality_service, operation)

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list"])
    async def test_an_unsupported_operation_logs_an_info_start_line_before_it_is_refused(
        self, caplog: pytest.LogCaptureFixture, quality_service: QualityService, operation: str
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await self.attempt(quality_service, operation)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
