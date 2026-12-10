from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.service.problem.problem import ProblemService


class TestStartLines:
    LOGGER_NAME = "tests.problem_service.start"

    def real_path(self) -> Path:
        return Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "error-codes.yaml"

    async def call(self, service: ProblemService, operation: str) -> None:
        match operation:
            case "create":
                await service.create(NoPayload())
            case "get":
                await service.get("PLATFORM-ROUTE-01")
            case "update":
                await service.update("PLATFORM-ROUTE-01", NoPayload())
            case "delete":
                await service.delete("PLATFORM-ROUTE-01")
            case "list":
                await service.list(NoPayload())
            case _:
                await service.problem("PLATFORM-ROUTE-01", 404)

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list", "problem"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        service = ProblemService(self.real_path(), logger=logging.getLogger(self.LOGGER_NAME))

        with caplog.at_level(logging.DEBUG, logger=self.LOGGER_NAME):
            try:
                await self.call(service, operation)
            except SEOperationNotSupportedError:
                assert operation != "problem"

        records = [record for record in caplog.records if record.name == self.LOGGER_NAME]
        assert records
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list"])
    async def test_an_unsupported_operation_still_raises_after_its_start_line(self, operation: str) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.call(ProblemService(self.real_path()), operation)
