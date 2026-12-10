from __future__ import annotations

import inspect
import json
import logging
from logging import Logger
from pathlib import Path
from typing import Optional

import pytest

from erp_models.exceptions.errors import SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError
from erp_models.outputs.contract.document import OpenApiDocument
from erp_platform.storage.contract.contract import ContractRepository


class TestContractRepository:
    def test_the_unreadable_error_is_an_open_api_document_error(self) -> None:
        assert issubclass(SEOpenApiDocumentUnreadableError, SEOpenApiDocumentError)

    def test_read_is_a_coroutine_function(self) -> None:
        assert inspect.iscoroutinefunction(ContractRepository.read)

    def test_the_repository_has_no_write(self) -> None:
        assert not hasattr(ContractRepository(), "write")

    def test_the_last_constructor_parameter_is_the_optional_logger(self) -> None:
        parameter = list(inspect.signature(ContractRepository.__init__).parameters.values())[-1]

        assert parameter.name == "logger"
        assert parameter.default is None
        assert inspect.get_annotations(ContractRepository.__init__, eval_str=True)["logger"] == Optional[Logger]

    def test_a_given_logger_is_kept(self) -> None:
        logger = logging.getLogger("tests.contract_repository")

        assert ContractRepository(logger).logger is logger

    async def test_a_written_document_is_read_back(self, tmp_path: Path) -> None:
        document = {"openapi": "3.1.0", "info": {"title": "Platform", "version": "1"}, "paths": {}}
        path = tmp_path / "openapi.json"
        path.write_text(json.dumps(document), encoding="utf-8")

        assert await ContractRepository().read(path) == OpenApiDocument(document)

    async def test_non_ascii_text_is_kept(self, tmp_path: Path) -> None:
        summary = "Facturation été €"
        path = tmp_path / "openapi.json"
        path.write_text(json.dumps({"info": {"summary": summary}}, ensure_ascii=False), encoding="utf-8")

        document = await ContractRepository().read(path)

        assert document is not None
        assert document.root["info"] == {"summary": summary}

    async def test_the_key_order_of_the_file_is_kept(self, tmp_path: Path) -> None:
        path = tmp_path / "openapi.json"
        path.write_text('{"zeta": 1, "alpha": 2, "mid": 3}', encoding="utf-8")

        document = await ContractRepository().read(path)

        assert document is not None
        assert list(document.root) == ["zeta", "alpha", "mid"]

    async def test_a_missing_file_is_refused(self, tmp_path: Path) -> None:
        with pytest.raises(SEOpenApiDocumentUnreadableError):
            await ContractRepository().read(tmp_path / "missing.json")

    @pytest.mark.parametrize("content", ["{not json", "", "[]", '"text"', "42", "null"])
    async def test_an_unreadable_document_is_refused(self, tmp_path: Path, content: str) -> None:
        path = tmp_path / "openapi.json"
        path.write_text(content, encoding="utf-8")

        with pytest.raises(SEOpenApiDocumentUnreadableError):
            await ContractRepository().read(path)

    async def test_a_file_that_is_not_utf_8_is_refused(self, tmp_path: Path) -> None:
        path = tmp_path / "openapi.json"
        path.write_bytes(b'{"a": "\xff\xfe"}')

        with pytest.raises(SEOpenApiDocumentUnreadableError):
            await ContractRepository().read(path)

    async def test_invalid_json_keeps_its_cause(self, tmp_path: Path) -> None:
        path = tmp_path / "openapi.json"
        path.write_text("{not json", encoding="utf-8")

        with pytest.raises(SEOpenApiDocumentUnreadableError) as raised:
            await ContractRepository().read(path)

        assert isinstance(raised.value.__cause__, json.JSONDecodeError)

    async def test_a_missing_file_keeps_its_cause(self, tmp_path: Path) -> None:
        with pytest.raises(SEOpenApiDocumentUnreadableError) as raised:
            await ContractRepository().read(tmp_path / "missing.json")

        assert isinstance(raised.value.__cause__, OSError)

    async def test_the_message_and_the_logs_never_quote_the_file_content(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        secret = "TOP-SECRET-CONTENT"
        path = tmp_path / "openapi.json"
        path.write_text("{" + secret, encoding="utf-8")

        with caplog.at_level(logging.DEBUG), pytest.raises(SEOpenApiDocumentUnreadableError) as raised:
            await ContractRepository().read(path)

        assert secret not in str(raised.value)
        assert secret not in caplog.text
