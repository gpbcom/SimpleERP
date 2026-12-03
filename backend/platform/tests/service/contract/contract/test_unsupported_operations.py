from __future__ import annotations

from typing import Union

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.outputs.contracts.contract_report import ContractReport
from erp_models.paging.cursor_pages.cursor_page import CursorPage
from erp_platform.service.contract.contract import ContractService


class TestUnsupportedOperations:
    async def call(
        self, service: ContractService, operation: str
    ) -> Union[ContractReport, CursorPage[ContractReport], None]:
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
