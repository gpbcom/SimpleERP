from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.storage.problem.problem import ProblemRepository


class TestStartLines:
    LOGGER_NAME = "tests.problem_repository.start"

    def real_path(self) -> Path:
        return Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "error-codes.yaml"

    async def call(self, repository: ProblemRepository, operation: str) -> None:
        match operation:
            case "create":
                await repository.create(NoPayload())
            case "read":
                await repository.read(None)
            case "update":
                await repository.update(None, NoPayload())
            case "delete":
                await repository.delete(None)
            case _:
                await repository.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "read", "update", "delete", "list"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        repository = ProblemRepository(self.real_path(), logging.getLogger(self.LOGGER_NAME))

        with caplog.at_level(logging.DEBUG, logger=self.LOGGER_NAME):
            try:
                await self.call(repository, operation)
            except SEOperationNotSupportedError:
                assert operation != "read"

        records = [record for record in caplog.records if record.name == self.LOGGER_NAME]
        assert records
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_still_raises_after_its_start_line(self, operation: str) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.call(ProblemRepository(self.real_path()), operation)
