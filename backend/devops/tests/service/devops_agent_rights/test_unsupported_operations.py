from __future__ import annotations

import pytest

from erp_devops.models.no_payloads.no_payload import NoPayload
from erp_devops.models.operations.exceptions.operation_errors import SEOperationNotSupportedError
from erp_devops.models.rights.enums import AgentPermission
from erp_devops.service.devops_agent_rights.devops_agent_rights import DevopsAgentRightsService


class TestUnsupportedOperations:
    async def attempt(self, service: DevopsAgentRightsService, operation: str) -> None:
        if operation == "update":
            await service.update(("acme/erp", AgentPermission.ISSUES), NoPayload())
        else:
            await service.delete(("acme/erp", AgentPermission.ISSUES))

    @pytest.mark.parametrize("operation", ["update", "delete"])
    async def test_an_operation_the_service_does_not_offer_is_refused(
        self, service: DevopsAgentRightsService, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.attempt(service, operation)
