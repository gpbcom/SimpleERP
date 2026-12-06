from __future__ import annotations

import pytest

from erp_devops.service.copy.copy import CopyService
from erp_devops.service.copy.masker import Masker
from erp_devops.storage.copy.copy import CopyRepository
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.copy.copies_config.copies_config import CopiesConfig
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestUnsupportedOperations:
    async def attempt(self, service: CopyService, operation: str) -> None:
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
        self, copies: CopyRepository, masker: Masker, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(CopyService(CopiesConfig(), copies, masker=masker), operation)
