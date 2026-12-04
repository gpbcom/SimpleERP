from __future__ import annotations

import pytest

from erp_devops.service.request.request import RequestService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestUnsupportedOperations:
    async def attempt(self, service: RequestService, operation: str) -> None:
        if operation == "update":
            await service.update("sub-0001", NoPayload())
        else:
            await service.delete("sub-0001")

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_a_request_does_not_support_is_refused(
        self, service: RequestService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(service, operation)
