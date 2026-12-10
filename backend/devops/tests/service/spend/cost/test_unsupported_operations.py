from __future__ import annotations

import pytest

from erp_devops.service.spend.cost import CostService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId


class TestUnsupportedOperations:
    async def attempt(self, service: CostService, operation: str) -> None:
        match operation:
            case "create":
                await service.create(NoPayload())
            case "update":
                await service.update(RecordId(value="R-1"), NoPayload())
            case _:
                await service.delete(RecordId(value="R-1"))

    @pytest.mark.parametrize("operation", ["create", "update", "delete"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, cost_service: CostService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(cost_service, operation)
