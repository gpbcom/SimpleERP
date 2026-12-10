from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_devops.service.platform.log import LogService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestLogServiceUnsupportedOperations:
    async def attempt(self, service: LogService, operation: str) -> None:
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
    async def test_an_operation_the_service_does_not_offer_is_refused(self, tmp_path: Path, operation: str) -> None:
        service = LogService(tmp_path / "logger.yaml")

        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(service, operation)

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list"])
    async def test_an_unsupported_operation_logs_an_info_start_line_before_it_is_refused(
        self, caplog: pytest.LogCaptureFixture, tmp_path: Path, operation: str
    ) -> None:
        service = LogService(tmp_path / "logger.yaml")

        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await self.attempt(service, operation)

        assert caplog.records[0].levelno == logging.INFO
        assert caplog.records[0].getMessage().startswith("Start ")
