from __future__ import annotations

from pathlib import Path

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.storage.request_budget.request_budget import RequestBudgetRepository


class TestRequestBudgetRepositoryUnsupportedOperations:
    async def attempt(self, repository: RequestBudgetRepository, operation: str) -> None:
        match operation:
            case "update":
                await repository.update(7, NoPayload())
            case _:
                await repository.delete(7)

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_the_repository_does_not_offer_is_refused(self, tmp_path: Path, operation: str) -> None:
        repository = RequestBudgetRepository(tmp_path / "budgets.jsonl")

        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(repository, operation)
