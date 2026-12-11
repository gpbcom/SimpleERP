from __future__ import annotations

import pytest

from erp_devops.service.agent.devops_agent import DevOpsAgentService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId


class TestUnsupportedOperations:
    async def attempt(self, service: DevOpsAgentService, operation: str) -> None:
        if operation == "update":
            await service.update(RecordId(value="run-1"), NoPayload())
        else:
            await service.delete(RecordId(value="run-1"))

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, run_service: DevOpsAgentService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(run_service, operation)
