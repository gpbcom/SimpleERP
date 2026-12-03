from __future__ import annotations

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.service.triage.triage import TriageService


class TestTriageServiceUnsupportedOperations:
    async def attempt(self, service: TriageService, operation: str) -> None:
        match operation:
            case "get":
                await service.get(1)
            case "update":
                await service.update(1, NoPayload())
            case "delete":
                await service.delete(1)
            case _:
                await service.list(NoPayload())

    @pytest.mark.parametrize("operation", ["get", "update", "delete", "list"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, service: TriageService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(service, operation)
