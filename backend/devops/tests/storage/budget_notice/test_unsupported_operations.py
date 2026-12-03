from __future__ import annotations

from decimal import Decimal
from pathlib import Path

import pytest

from erp_devops.models.budgets.enums import BudgetNoticeKind
from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.storage.budget_notice.budget_notice import BudgetNoticeRepository


class TestBudgetNoticeRepositoryUnsupportedOperations:
    async def attempt(self, repository: BudgetNoticeRepository, operation: str) -> None:
        match operation:
            case "update":
                await repository.update((7, BudgetNoticeKind.WARNING, 80, Decimal("250.00")), NoPayload())
            case _:
                await repository.delete((7, BudgetNoticeKind.WARNING, 80, Decimal("250.00")))

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_the_repository_does_not_offer_is_refused(self, tmp_path: Path, operation: str) -> None:
        repository = BudgetNoticeRepository(tmp_path / "notices.jsonl")

        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(repository, operation)
