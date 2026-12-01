from __future__ import annotations

from pathlib import Path

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.service.problem.problem_service import ProblemService


class TestUnsupportedOperations:
    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list"])
    async def test_an_operation_a_problem_never_takes_is_refused(self, operation: str) -> None:
        service = ProblemService(Path("error_codes.yaml"))
        calls = {
            "create": lambda: service.create(NoPayload()),
            "get": lambda: service.get("PLATFORM-ROUTE-01"),
            "update": lambda: service.update("PLATFORM-ROUTE-01", NoPayload()),
            "delete": lambda: service.delete("PLATFORM-ROUTE-01"),
            "list": lambda: service.list(NoPayload()),
        }

        with pytest.raises(SEOperationNotSupportedError):
            await calls[operation]()
