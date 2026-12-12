from __future__ import annotations

import inspect
import logging
from collections.abc import Hashable
from typing import Awaitable, Callable, Dict

import pytest
from pydantic import JsonValue

from erp_entities.storage.base import BaseRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from tests.storage.note import NoteRepository


class TestBaseRepository:
    METHODS = ["create", "read", "update", "delete", "list"]

    def test_the_base_cannot_be_instantiated(self) -> None:
        with pytest.raises(TypeError):
            BaseRepository()  # type: ignore[abstract]

    @pytest.mark.parametrize("missing", METHODS)
    def test_a_subclass_leaving_one_method_abstract_cannot_be_instantiated(self, missing: str) -> None:
        body: Dict[str, Callable[..., Awaitable[None]]] = {name: self.noop for name in self.METHODS if name != missing}
        partial = type("Partial", (BaseRepository,), body)
        with pytest.raises(TypeError):
            partial()

    def test_the_type_parameters_are_named_and_the_key_is_hashable(self) -> None:
        names = [parameter.__name__ for parameter in BaseRepository.__type_params__]
        assert names == ["RecordT", "KeyT", "CreateT", "ChangeT", "QueryT"]
        assert BaseRepository.__type_params__[1].__bound__ is Hashable

    @pytest.mark.parametrize("name", METHODS)
    def test_the_five_methods_are_coroutine_functions(self, name: str) -> None:
        assert inspect.iscoroutinefunction(getattr(BaseRepository, name))

    def test_the_logger_defaults_to_one_of_the_module_of_the_subclass(self) -> None:
        assert NoteRepository().logger.name == NoteRepository.__module__

    def test_a_given_logger_is_kept(self) -> None:
        logger = logging.getLogger("given")
        assert NoteRepository(logger).logger is logger

    @pytest.mark.parametrize("name", ["__init__", "_not_supported"])
    def test_the_base_defines_neither_a_constructor_nor_the_old_refusal(self, name: str) -> None:
        assert name not in BaseRepository.__dict__

    def test_unsupported_returns_the_error_and_logs_one_error(self, caplog: pytest.LogCaptureFixture) -> None:
        repository = NoteRepository()
        with caplog.at_level(logging.ERROR):
            error = repository._unsupported("delete")
        assert isinstance(error, SEOperationNotSupportedError)
        assert str(error) == "Operation 'delete' is not supported. Not offered by NoteRepository."
        assert [record.levelno for record in caplog.records] == [logging.ERROR]

    @pytest.mark.parametrize("name", METHODS)
    def test_each_operation_takes_keyword_options_and_no_positional_variadic(self, name: str) -> None:
        """Check that each operation has a ``**kwargs`` parameter and no ``*args``.

        Args:
            name (str): The operation checked.

        Returns:
            None: Nothing.

        Raises:
            AssertionError: If the signature differs.
        """
        kinds = [parameter.kind for parameter in inspect.signature(getattr(BaseRepository, name)).parameters.values()]
        assert inspect.Parameter.VAR_KEYWORD in kinds
        assert inspect.Parameter.VAR_POSITIONAL not in kinds

    @pytest.mark.parametrize(("name", "parameter"), [("read", "key"), ("list", "query")])
    def test_the_key_of_read_and_the_query_of_list_default_to_none(self, name: str, parameter: str) -> None:
        """Check that ``read`` and ``list`` accept no key and no query.

        Args:
            name (str): The operation checked.
            parameter (str): Its optional parameter.

        Returns:
            None: Nothing.

        Raises:
            AssertionError: If the default is not ``None``.
        """
        parameters = inspect.signature(getattr(BaseRepository, name)).parameters
        assert parameters[parameter].default is None

    async def test_a_note_repository_reads_and_lists_without_arguments(self) -> None:
        """Check that ``NoteRepository`` follows the new optional signatures.

        Returns:
            None: Nothing.

        Raises:
            AssertionError: If a call without argument fails.
        """
        repository = NoteRepository()
        await repository.create("first")
        assert await repository.read() is None
        assert await repository.list() == ["first"]

    async def noop(self, *args: JsonValue) -> None:
        return None

    async def test_the_operations_of_a_note_repository_work(self) -> None:
        repository = NoteRepository()
        assert await repository.create("first") == "first"
        assert await repository.read(1) == "first"
        assert await repository.update(1, "changed") == "changed"
        assert await repository.read(1) == "changed"

    async def test_reading_a_missing_key_returns_none(self) -> None:
        assert await NoteRepository().read(42) is None

    async def test_list_returns_every_record_in_order(self) -> None:
        repository = NoteRepository()
        for note in ["a", "b", "c"]:
            await repository.create(note)
        assert await repository.list(NoPayload()) == ["a", "b", "c"]

    async def test_an_unsupported_operation_logs_an_error_and_raises(self, caplog: pytest.LogCaptureFixture) -> None:
        repository = NoteRepository()
        with caplog.at_level(logging.ERROR), pytest.raises(SEOperationNotSupportedError):
            await repository.delete(1)
        assert any(record.levelno == logging.ERROR for record in caplog.records)
