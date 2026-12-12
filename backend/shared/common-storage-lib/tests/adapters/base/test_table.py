from __future__ import annotations

from logging import Logger, getLogger
from typing import Awaitable, Callable, Dict

import pytest

from common_storage_lib.adapters.base.table import TableAdapter
from tests.adapters.base.helpers.parent_row import ParentRow
from tests.adapters.base.helpers.value_adapter import ValueAdapter
from tests.adapters.base.helpers.value_row import ValueRow


class TestTableAdapter:
    """Tests of ``TableAdapter``, the abstract base of the adapters between a table and its model."""

    METHODS = ["table", "to_rows", "to_model"]

    def test_the_base_cannot_be_instantiated(self) -> None:
        """Check that ``TableAdapter`` is abstract."""
        with pytest.raises(TypeError):
            TableAdapter()  # type: ignore[abstract]

    @pytest.mark.parametrize("missing", METHODS)
    def test_a_subclass_leaving_one_member_abstract_cannot_be_instantiated(self, missing: str) -> None:
        """Check that ``table``, ``to_rows`` and ``to_model`` are each abstract.

        Args:
            missing (str): The member the subclass leaves out.
        """
        body: Dict[str, Callable[..., Awaitable[None]]] = {}
        for name in self.METHODS:
            if name != missing:
                body[name] = self.noop
        partial = type("Partial", (TableAdapter,), body)
        with pytest.raises(TypeError):
            partial()

    def test_the_logger_defaults_to_a_module_logger(self) -> None:
        """Check that an adapter built with no logger has one."""
        assert isinstance(ValueAdapter().logger, Logger)

    def test_the_logger_given_is_kept(self) -> None:
        """Check that an adapter keeps the logger it is given."""
        logger = getLogger("a-given-logger")
        assert ValueAdapter(logger).logger is logger

    def test_the_table_is_the_class_of_the_rows(self) -> None:
        """Check that ``table`` gives the table class."""
        assert ValueAdapter().table is ValueRow

    def test_the_rows_start_with_the_parent_and_are_instances_of_their_tables(self) -> None:
        """Check that ``to_rows`` gives the parent row first, then its value rows."""
        rows = ValueAdapter().to_rows({"a": 1, "b": "x"})
        assert isinstance(rows[0], ParentRow)
        assert len(rows) == 3
        assert all(isinstance(row, ValueRow) for row in rows[1:])

    def test_the_model_is_built_back_from_its_rows(self) -> None:
        """Check that ``to_model`` undoes ``to_rows``."""
        adapter = ValueAdapter()
        model = {"a": [1, 2, {"b": None}], "c": "x"}
        assert adapter.to_model(adapter.to_rows(model)) == model

    async def noop(self) -> None:
        """Stand in for an abstract member.

        Returns:
            None: Nothing.
        """
