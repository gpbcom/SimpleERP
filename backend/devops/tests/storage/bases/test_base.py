from __future__ import annotations

import ast
import inspect
from pathlib import Path
from typing import List

import pytest

from erp_devops.storage.bases.base import BaseRepository
from erp_devops.storage.bases.internals.options import RepositoryOptions
from erp_models.exceptions.errors import SEOperationNotSupportedError
from tests.storage.bases.sample import SampleRepository
from tests.support.logs.log_capture import LogCapture


class TestBaseRepository:
    def imported_packages(self) -> List[str]:
        source = Path(__file__).resolve().parents[3] / "src" / "erp_devops" / "storage" / "bases" / "base.py"
        names: List[str] = []
        for node in ast.walk(ast.parse(source.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Import):
                names.extend(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                names.append(node.module.split(".")[0])
        return names

    def test_the_base_cannot_be_instantiated_while_a_method_is_abstract(self) -> None:
        with pytest.raises(TypeError):
            BaseRepository()  # type: ignore[abstract]

    @pytest.mark.parametrize("method", ["create", "read", "update", "delete", "list"])
    def test_each_of_the_five_operations_is_abstract(self, method: str) -> None:
        assert method in BaseRepository.__abstractmethods__

    def test_unsupported_returns_the_error_without_raising_it(self) -> None:
        error = SampleRepository()._unsupported("delete")
        assert isinstance(error, SEOperationNotSupportedError)

    def test_the_module_imports_no_agpl_package(self) -> None:
        forbidden = [name for name in self.imported_packages() if name.startswith("erp_") and name != "erp_devops"]
        assert forbidden == []

    @pytest.mark.parametrize("method", ["create", "read", "update", "delete", "list"])
    def test_each_operation_takes_keyword_options_and_no_positional_extras(self, method: str) -> None:
        """Check that each operation has a ``**kwargs`` parameter and no ``*args``.

        Args:
            method (str): The operation name.

        Returns:
            None: Nothing.
        """
        kinds = [p.kind for p in inspect.signature(getattr(BaseRepository, method)).parameters.values()]
        assert inspect.Parameter.VAR_KEYWORD in kinds
        assert inspect.Parameter.VAR_POSITIONAL not in kinds

    @pytest.mark.parametrize(("method", "parameter"), [("read", "key"), ("list", "query")])
    def test_a_read_key_and_a_list_query_default_to_none(self, method: str, parameter: str) -> None:
        """Check that ``read``'s ``key`` and ``list``'s ``query`` default to ``None``.

        Args:
            method (str): The operation name.
            parameter (str): The parameter name.

        Returns:
            None: Nothing.
        """
        assert inspect.signature(getattr(BaseRepository, method)).parameters[parameter].default is None

    def test_the_repository_options_are_a_typed_dictionary_with_no_key(self) -> None:
        """Check that ``RepositoryOptions`` is a non-total ``TypedDict`` with no key.

        Returns:
            None: Nothing.
        """
        assert RepositoryOptions.__total__ is False
        assert RepositoryOptions.__annotations__ == {}

    async def test_a_subclass_works_through_the_five_async_methods(self) -> None:
        repository = SampleRepository()
        assert await repository.create("alpha") == "alpha"
        assert await repository.read("alpha") == "alpha"
        assert await repository.list("alp") == ["alpha"]
        await repository.delete("alpha")
        assert await repository.read("alpha") is None

    async def test_an_unsupported_operation_raises_the_operation_error(self) -> None:
        with pytest.raises(SEOperationNotSupportedError) as raised:
            await SampleRepository().update("alpha", "beta")
        assert "update" in str(raised.value)
        assert "SampleRepository" in str(raised.value)

    async def test_an_unsupported_operation_is_logged_at_error(self, caplog: pytest.LogCaptureFixture) -> None:
        with LogCapture() as capture, pytest.raises(SEOperationNotSupportedError):
            await SampleRepository().update("alpha", "beta")
        assert capture.contains("SampleRepository")
        assert capture.contains("update")
        assert [record.levelname for record in caplog.records] == ["ERROR"]

    async def test_a_none_key_or_query_reads_nothing(self) -> None:
        """Check that a ``None`` key reads ``None`` and a ``None`` query lists ``[]``.

        Returns:
            None: Nothing.
        """
        repository = SampleRepository()
        await repository.create("alpha")
        assert await repository.read() is None
        assert await repository.list() == []
