from __future__ import annotations

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.service.health.health import HealthService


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
