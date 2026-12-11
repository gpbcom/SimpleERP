from __future__ import annotations

import json
import logging
from pathlib import Path

import pytest

from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.outputs.contract.document import OpenApiDocument
from erp_platform.service.contract.contract import ContractService


class TestStartLines:
    LOGGER_NAME = "tests.contract_service.start"

    def a_document(self, tmp_path: Path) -> Path:
        path = tmp_path / "openapi.json"
        path.write_text(json.dumps({"openapi": "3.1.0", "info": {"title": "P", "version": "1"}, "paths": {}}))
        return path

    async def call(self, service: ContractService, operation: str, path: Path) -> None:
        match operation:
            case "create":
                await service.create(NoPayload())
            case "get":
                await service.get(None)
            case "update":
                await service.update(None, NoPayload())
            case "delete":
                await service.delete(None)
            case "list":
                await service.list(NoPayload())
            case _:
                document = OpenApiDocument({"openapi": "3.1.0", "info": {"title": "P", "version": "1"}, "paths": {}})
                await service.check(document, path, None)

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list", "check"])
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, caplog: pytest.LogCaptureFixture, tmp_path: Path, operation: str
    ) -> None:
        service = ContractService(logger=logging.getLogger(self.LOGGER_NAME))

        with caplog.at_level(logging.DEBUG, logger=self.LOGGER_NAME):
            try:
                await self.call(service, operation, self.a_document(tmp_path))
            except SEOperationNotSupportedError:
                assert operation != "check"

        records = [record for record in caplog.records if record.name == self.LOGGER_NAME]
        assert records
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("operation", ["create", "get", "update", "delete", "list"])
    async def test_an_unsupported_operation_still_raises_after_its_start_line(
        self, tmp_path: Path, operation: str
    ) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await self.call(ContractService(), operation, self.a_document(tmp_path))
