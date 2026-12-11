from __future__ import annotations

import pytest

from erp_devops.storage.github.user.ticket.ticket import UserTicketRepository
from erp_models.exceptions.errors import SEOperationNotSupportedError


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
