from __future__ import annotations

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.service.audit.audit import AuditService


class TestUnsupportedOperations:
    async def attempt(self, service: AuditService, operation: str) -> None:
        if operation == "create":
            await service.create(NoPayload())
        elif operation == "update":
            await service.update("0" * 32, NoPayload())
        else:
            await service.delete("0" * 32)

    @pytest.mark.parametrize("operation", ["create", "update", "delete"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, audit_service: AuditService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(audit_service, operation)
