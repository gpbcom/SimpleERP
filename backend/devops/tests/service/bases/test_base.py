from __future__ import annotations

import ast
from pathlib import Path
from typing import List

import pytest

from erp_devops.service.bases.base import BaseService
from erp_models.exceptions.errors import SEOperationNotSupportedError
from tests.service.bases.sample import SampleService
from tests.support.logs.log_capture import LogCapture


class TestBaseService:
    def imported_packages(self) -> List[str]:
        source = Path(__file__).resolve().parents[3] / "src" / "erp_devops" / "service" / "bases" / "base.py"
        names: List[str] = []
        for node in ast.walk(ast.parse(source.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Import):
                names.extend(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                names.append(node.module.split(".")[0])
        return names

    def test_the_base_cannot_be_instantiated_while_a_method_is_abstract(self) -> None:
        with pytest.raises(TypeError):
            BaseService()  # type: ignore[abstract]

    @pytest.mark.parametrize("method", ["create", "get", "update", "delete", "list"])
    def test_each_of_the_five_operations_is_abstract(self, method: str) -> None:
        assert method in BaseService.__abstractmethods__

    def test_unsupported_returns_the_error_without_raising_it(self) -> None:
        error = SampleService()._unsupported("delete")
        assert isinstance(error, SEOperationNotSupportedError)

    def test_the_module_imports_no_package_but_erp_models(self) -> None:
        forbidden = [
            name
            for name in self.imported_packages()
            if name.startswith("erp_") and name not in ("erp_devops", "erp_models")
        ]
        assert forbidden == []

    async def test_a_subclass_works_through_the_five_async_methods(self) -> None:
        service = SampleService()
        assert await service.create("alpha") == "alpha"
        assert await service.get("alpha") == "alpha"
        page = await service.list("alp")
        assert page.total == 1
        assert page.items == [{"name": "alpha"}]
        await service.delete("alpha")
        assert await service.get("alpha") is None

    async def test_an_unsupported_operation_raises_the_operation_error(self) -> None:
        with pytest.raises(SEOperationNotSupportedError) as raised:
            await SampleService().update("alpha", "beta")
        assert "update" in str(raised.value)
        assert "SampleService" in str(raised.value)

    async def test_an_unsupported_operation_is_logged_at_error(self, caplog: pytest.LogCaptureFixture) -> None:
        with LogCapture() as capture, pytest.raises(SEOperationNotSupportedError):
            await SampleService().update("alpha", "beta")
        assert capture.contains("SampleService")
        assert capture.contains("update")
        assert [record.levelname for record in caplog.records] == ["ERROR"]
