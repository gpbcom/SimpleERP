from __future__ import annotations

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.service.contract.contract_service import ContractService


class TestUnsupportedOperations:
    async def call(self, service: ContractService, operation: str) -> object:
        match operation:
            case "create":
                return await service.create(NoPayload())
            case "get":
                return await service.get(None)
            case "update":
                return await service.update(None, NoPayload())
            case "delete":
                return await service.delete(None)
            case _:
                return await service.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list"])
    async def test_an_operation_a_report_has_no_use_for_is_refused(self, operation: str) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.call(ContractService(), operation)
