from __future__ import annotations

import json
import logging
from pathlib import Path

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_platform.storage.contract.contract import ContractRepository


class TestUnsupportedOperations:
    DOCUMENT = {"openapi": "3.1.0", "paths": {}}

    def a_file(self, tmp_path: Path) -> Path:
        path = tmp_path / "openapi.json"
        path.write_text(json.dumps(self.DOCUMENT), encoding="utf-8")
        return path

    async def call(self, repository: ContractRepository, operation: str, path: Path) -> None:
        match operation:
            case "create":
                await repository.create(NoPayload())
            case "update":
                await repository.update(path, NoPayload())
            case "delete":
                await repository.delete(path)
            case _:
                await repository.list(NoPayload())

    @pytest.mark.parametrize("operation", ["create", "update", "delete", "list"])
    async def test_an_unsupported_operation_is_refused_and_logged(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        path = self.a_file(tmp_path)

        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await self.call(ContractRepository(), operation, path)

        assert [record for record in caplog.records if record.levelno == logging.ERROR]

    async def test_a_refused_delete_keeps_the_record(self, tmp_path: Path) -> None:
        repository = ContractRepository()
        path = self.a_file(tmp_path)

        with pytest.raises(SEOperationNotSupportedError):
            await repository.delete(path)

        assert path.exists()
        document = await repository.read(path)
        assert document is not None
        assert document.root == self.DOCUMENT
