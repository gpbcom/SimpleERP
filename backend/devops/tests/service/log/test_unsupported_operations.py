from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.service.log.log import LogService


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
