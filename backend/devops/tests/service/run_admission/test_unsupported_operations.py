from __future__ import annotations

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.service.run_admission.run_admission import RunAdmissionService


class TestUnsupportedOperations:
    async def attempt(self, service: RunAdmissionService, operation: str) -> None:
        match operation:
            case "create":
                await service.create(NoPayload())
            case "get":
                await service.get(7)
            case "update":
                await service.update(7, NoPayload())
            case "delete":
                await service.delete(7)
            case _:
                await service.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, admission_service: RunAdmissionService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(admission_service, operation)
