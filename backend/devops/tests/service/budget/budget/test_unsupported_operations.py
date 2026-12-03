from __future__ import annotations

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.service.budget.budget import BudgetService


class TestUnsupportedOperations:
    async def attempt(self, service: BudgetService, operation: str) -> None:
        match operation:
            case "update":
                await service.update(7, NoPayload())
            case _:
                await service.delete(7)

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, budget_service: BudgetService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(budget_service, operation)
