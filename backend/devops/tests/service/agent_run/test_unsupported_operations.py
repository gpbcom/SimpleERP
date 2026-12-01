from __future__ import annotations

import pytest

from erp_devops.models.base.no_payload import NoPayload
from erp_devops.models.exceptions import SEOperationNotSupportedError
from erp_devops.service.agent_run.agent_run_service import AgentRunService


class TestUnsupportedOperations:
    async def attempt(self, service: AgentRunService, operation: str) -> None:
        if operation == "update":
            await service.update("run-1", NoPayload())
        else:
            await service.delete("run-1")

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, run_service: AgentRunService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(run_service, operation)
