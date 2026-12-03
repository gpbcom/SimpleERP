from __future__ import annotations

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.service.copy_read.copy_read import CopyReadService
from erp_devops.service.masker.masker import Masker
from erp_devops.storage.copy.copy import CopyRepository
from erp_devops.storage.copy_read.copy_read import CopyReadRepository


class TestUnsupportedOperations:
    async def attempt(self, service: CopyReadService, operation: str) -> None:
        match operation:
            case "create":
                await service.create(NoPayload())
            case "update":
                await service.update("R-1", NoPayload())
            case "delete":
                await service.delete("R-1")
            case _:
                await service.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, copies: CopyRepository, reads: CopyReadRepository, masker: Masker, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(CopyReadService(copies, reads, masker), operation)
