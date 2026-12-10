from __future__ import annotations

import json
import logging
from pathlib import Path

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.storage.contract.contract import ContractRepository


class TestStartLines:
    LOGGER_NAME = "tests.contract_repository.start"

    def a_document(self, tmp_path: Path) -> Path:
        path = tmp_path / "openapi.json"
        path.write_text(json.dumps({"openapi": "3.1.0", "info": {"title": "P", "version": "1"}, "paths": {}}))
        return path

    async def call(self, repository: ContractRepository, operation: str, path: Path) -> None:
        match operation:
            case "create":
                await repository.create(NoPayload())
            case "read":
                await repository.read(path)
            case "update":
                await repository.update(path, NoPayload())
            case "delete":
                await repository.delete(path)
            case _:
                await repository.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "read", "update", "delete", "list"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, caplog: pytest.LogCaptureFixture, tmp_path: Path, operation: str
    ) -> None:
        repository = ContractRepository(logging.getLogger(self.LOGGER_NAME))

        with caplog.at_level(logging.DEBUG, logger=self.LOGGER_NAME):
            try:
                await self.call(repository, operation, self.a_document(tmp_path))
            except SEOperationNotSupportedError:
                assert operation != "read"

        records = [record for record in caplog.records if record.name == self.LOGGER_NAME]
        assert records
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_still_raises_after_its_start_line(
        self, tmp_path: Path, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.call(ContractRepository(), operation, self.a_document(tmp_path))
