from __future__ import annotations

from typing import Tuple

import pytest
from pydantic import JsonValue

from erp_devops.service.github.user.ticket.ticket import UserTicketService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError


class TestUserTicketServiceUnsupportedOperations:
    @pytest.mark.parametrize(
        ("operation", "arguments"),
        [("create", (NoPayload(),)), ("update", (6, NoPayload())), ("delete", (6,))],
    )
    async def test_an_operation_that_is_no_read_is_not_supported(
        self, service: UserTicketService, operation: str, arguments: Tuple[JsonValue, ...]
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await getattr(service, operation)(*arguments)
