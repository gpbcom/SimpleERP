from __future__ import annotations

import pytest

from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.storage.user_ticket.user_ticket import UserTicketRepository


class TestUserTicketRepositoryUnsupportedOperations:
    async def attempt(self, repository: UserTicketRepository, operation: str) -> None:
        match operation:
            case _:
                await repository.delete(7)

    @pytest.mark.parametrize("operation", ["delete"])
    async def test_an_operation_the_repository_does_not_offer_is_refused(
        self, repository: UserTicketRepository, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(repository, operation)
