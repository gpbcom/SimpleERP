from __future__ import annotations

import pytest

from erp_devops.service.spend.budget import BudgetService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestUnsupportedOperations:
    """The tests of the operations the budget service does not offer."""

    async def attempt(self, service: BudgetService, operation: str) -> None:
        """Call ``update`` or ``delete`` of the service on the request 7.

        Args:
            service (BudgetService): The service to call.
            operation (str): ``update`` to call ``update``, anything else to call ``delete``.
        """
        match operation:
            case "update":
                await service.update(7, NoPayload())
            case _:
                await service.delete(7)

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, budget_service: BudgetService, operation: str
    ) -> None:
        """Check that ``update`` and ``delete`` raise the operation not supported error.

        Args:
            budget_service (BudgetService): The service under test.
            operation (str): The operation attempted, ``update`` or ``delete``.
        """
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(budget_service, operation)
