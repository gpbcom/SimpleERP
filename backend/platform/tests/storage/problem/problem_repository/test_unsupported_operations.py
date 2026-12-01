from __future__ import annotations

import logging
from pathlib import Path

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.errors.catalogs.error_catalog import ErrorCatalog
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.storage.problem.problem_repository import ProblemRepository


class TestUnsupportedOperations:
    def real_path(self) -> Path:
        return Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "error_codes.yaml"

    async def call(self, repository: ProblemRepository, operation: str) -> None:
        match operation:
            case "create":
                await repository.create(NoPayload())
            case "update":
                await repository.update(None, NoPayload())
            case "delete":
                await repository.delete(None)
            case _:
                await repository.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_is_refused_and_logged(
        self, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await self.call(ProblemRepository(self.real_path()), operation)

        assert [record for record in caplog.records if record.levelno == logging.ERROR]

    async def test_the_catalogue_still_reads_after_a_refused_delete(self) -> None:
        repository = ProblemRepository(self.real_path())

        with pytest.raises(SEOperationNotSupportedError):
            await repository.delete(None)

        assert isinstance(await repository.read(None), ErrorCatalog)
