from __future__ import annotations

import inspect
import logging
from collections.abc import Hashable
from typing import Awaitable, Callable, Dict

import pytest
from pydantic import JsonValue

from erp_entities.service.base import BaseService
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.paging.cursor_pages.cursor_page import CursorPage
from tests.service.note import NoteService
from tests.service.settings import SettingsService


class TestBaseService:
    METHODS = ["create", "get", "update", "delete", "list"]

    def test_the_base_cannot_be_instantiated(self) -> None:
        with pytest.raises(TypeError):
            BaseService()  # type: ignore[abstract]

    @pytest.mark.parametrize("missing", METHODS)
    def test_a_subclass_leaving_one_method_abstract_cannot_be_instantiated(self, missing: str) -> None:
        body: Dict[str, Callable[..., Awaitable[None]]] = {name: self.noop for name in self.METHODS if name != missing}
        partial = type("Partial", (BaseService,), body)
        with pytest.raises(TypeError):
            partial()

    def test_the_type_parameters_are_named_and_the_key_is_hashable(self) -> None:
        names = [parameter.__name__ for parameter in BaseService.__type_params__]
        assert names == ["ResourceT", "KeyT", "CreateT", "ChangeT", "QueryT"]
        assert BaseService.__type_params__[1].__bound__ is Hashable

    @pytest.mark.parametrize("name", METHODS)
    def test_the_five_methods_are_coroutine_functions(self, name: str) -> None:
        assert inspect.iscoroutinefunction(getattr(BaseService, name))

    def test_the_logger_defaults_to_one_of_the_module_of_the_subclass(self) -> None:
        assert NoteService().logger.name == NoteService.__module__

    def test_a_given_logger_is_kept(self) -> None:
        logger = logging.getLogger("given")
        assert NoteService(logger).logger is logger

    @pytest.mark.parametrize("name", ["__init__", "_not_supported"])
    def test_the_base_defines_neither_a_constructor_nor_the_old_refusal(self, name: str) -> None:
        assert name not in BaseService.__dict__

    def test_unsupported_returns_the_error_and_logs_one_error(self, caplog: pytest.LogCaptureFixture) -> None:
        service = NoteService()
        with caplog.at_level(logging.ERROR):
            error = service._unsupported("delete")
        assert isinstance(error, SEOperationNotSupportedError)
        assert str(error) == "Operation 'delete' is not supported. Not offered by NoteService."
        assert [record.levelno for record in caplog.records] == [logging.ERROR]

    async def noop(self, *args: JsonValue) -> None:
        return None

    async def test_the_operations_of_a_note_service_work(self) -> None:
        service = NoteService()
        assert await service.create("first") == "first"
        assert await service.get(1) == "first"
        assert await service.update(1, "changed") == "changed"
        assert await service.get(1) == "changed"

    async def test_getting_a_missing_key_returns_none(self) -> None:
        assert await NoteService().get(42) is None

    async def test_list_returns_a_cursor_page_of_every_resource_in_order(self) -> None:
        service = NoteService()
        for note in ["a", "b", "c"]:
            await service.create(note)
        page = await service.list(NoPayload())
        assert isinstance(page, CursorPage)
        assert page.items == ["a", "b", "c"]

    async def test_an_unsupported_operation_logs_an_error_and_raises(self, caplog: pytest.LogCaptureFixture) -> None:
        service = NoteService()
        with caplog.at_level(logging.ERROR), pytest.raises(SEOperationNotSupportedError):
            await service.delete(1)
        assert any(record.levelno == logging.ERROR for record in caplog.records)

    async def test_a_single_resource_answers_get_with_none(self) -> None:
        assert await SettingsService().get(None) == "dark"

    @pytest.mark.parametrize("operation", ["create", "delete", "list"])
    async def test_each_unsupported_operation_of_settings_logs_an_error_and_raises(
        self, operation: str, caplog: pytest.LogCaptureFixture
    ) -> None:
        service = SettingsService()
        arguments = {"create": (NoPayload(),), "delete": (None,), "list": (NoPayload(),)}[operation]
        with caplog.at_level(logging.ERROR), pytest.raises(SEOperationNotSupportedError):
            await getattr(service, operation)(*arguments)
        assert any(record.levelno == logging.ERROR for record in caplog.records)
