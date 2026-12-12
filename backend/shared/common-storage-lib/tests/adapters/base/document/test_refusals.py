from __future__ import annotations

from decimal import Decimal
from typing import List, Union, cast

import pytest
from pydantic import JsonValue

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError, SEAdapterValueError
from common_storage_lib.tables.base.enums import ValueKind
from tests.adapters.base.helpers.parent_row import ParentRow
from tests.adapters.base.helpers.value_adapter import ValueAdapter
from tests.adapters.base.helpers.value_row import ValueRow


class TestDocumentRefusals:
    """Tests of what ``DocumentAdapter`` refuses: values no row can hold, and rows that do not fit."""

    def _number(self, path: str) -> ValueRow:
        """Give a number row.

        Args:
            path (str): Its path.

        Returns:
            ValueRow: The row.
        """
        return ValueRow(parent_id="p1", path=path, kind=ValueKind.NUMBER.value, number_value=Decimal(1))

    @pytest.mark.parametrize("number", [float("nan"), float("inf"), float("-inf")])
    @pytest.mark.parametrize("wrap", ["root", "object", "list"])
    def test_nan_and_infinity_are_refused(self, number: float, wrap: str) -> None:
        """Check that no typed row holds NaN or infinity, wherever they are.

        Args:
            number (float): NaN or an infinity.
            wrap (str): Where the number sits: at the root, in an object or in a list.
        """
        documents = {"root": number, "object": {"a": {"b": number}}, "list": [1, [number]]}
        with pytest.raises(SEAdapterValueError):
            ValueAdapter().to_values(ParentRow(id="p1"), documents[wrap])

    @pytest.mark.parametrize("key", [1, None, 1.5, True])
    def test_a_key_that_is_not_text_is_refused(self, key: Union[int, float, bool, None]) -> None:
        """Check that an object key must be text.

        Args:
            key (Union[int, float, bool, None]): A key that is not text.
        """
        with pytest.raises(SEAdapterValueError):
            ValueAdapter().to_values(ParentRow(id="p1"), cast(JsonValue, {key: "x"}))

    @pytest.mark.parametrize("paths", [[], ["/a", "/a"], ["", ""]])
    def test_no_rows_or_a_repeated_path_is_refused(self, paths: List[str]) -> None:
        """Check that no rows at all, or two rows with one path, are refused.

        Args:
            paths (List[str]): The paths of the number rows.
        """
        with pytest.raises(SEAdapterRowsError):
            ValueAdapter().to_document([self._number(path) for path in paths])

    @pytest.mark.parametrize(
        "paths",
        [
            ["", "/a"],
            ["/a", "/a/b"],
            ["/a", "/[0]"],
            ["/[0]", "/[2]"],
            ["/[1]"],
            ["/a/[0]", "/a/b"],
            ["a"],
            ["/a~3"],
            ["/a~"],
            ["/[x]"],
            ["/[-1]"],
        ],
    )
    def test_rows_whose_paths_do_not_fit_are_refused(self, paths: List[str]) -> None:
        """Check that paths that cannot be one document are refused.

        Args:
            paths (List[str]): The paths of the number rows.
        """
        with pytest.raises(SEAdapterRowsError):
            ValueAdapter().to_document([self._number(path) for path in paths])

    def test_a_row_of_an_unknown_kind_is_refused(self) -> None:
        """Check that a row whose kind is not a ``ValueKind`` is refused."""
        row = ValueRow(parent_id="p1", path="", kind="weird")
        with pytest.raises(SEAdapterRowsError):
            ValueAdapter().to_document([row])

    def test_a_row_missing_the_value_of_its_kind_is_refused(self) -> None:
        """Check that a ``text`` row with no text is refused."""
        row = ValueRow(parent_id="p1", path="", kind=ValueKind.TEXT.value)
        with pytest.raises(SEAdapterRowsError):
            ValueAdapter().to_document([row])

    def test_the_rows_of_a_model_without_its_parent_are_refused(self) -> None:
        """Check that ``to_model`` refuses value rows with no parent row."""
        adapter = ValueAdapter()
        rows = adapter.to_rows({"a": 1})
        with pytest.raises(SEAdapterRowsError):
            adapter.to_model(rows[1:])
