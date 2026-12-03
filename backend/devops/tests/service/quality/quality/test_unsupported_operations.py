from __future__ import annotations

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.service.quality.quality import QualityService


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
