from __future__ import annotations

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.service.user_feature.user_feature import UserFeatureService


class TestUserFeatureServiceUnsupportedOperations:
    async def attempt(self, service: UserFeatureService, operation: str) -> None:
        match operation:
            case "create":
                await service.create(NoPayload())
            case "get":
                await service.get(5)
            case "update":
                await service.update(5, NoPayload())
            case _:
                await service.delete(5)

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, service: UserFeatureService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(service, operation)
