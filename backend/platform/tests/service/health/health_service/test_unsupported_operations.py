from __future__ import annotations

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.service.health.health_service import HealthService


class TestUnsupportedOperations:
    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_operation_the_health_status_never_takes_is_refused(self, operation: str) -> None:
        service = HealthService()
        calls = {
            "create": lambda: service.create(NoPayload()),
            "update": lambda: service.update(None, NoPayload()),
            "delete": lambda: service.delete(None),
            "list": lambda: service.list(NoPayload()),
        }

        with pytest.raises(SEOperationNotSupportedError):
            await calls[operation]()
