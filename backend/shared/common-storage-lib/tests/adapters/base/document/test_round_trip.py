from __future__ import annotations

import json
from typing import List

import pytest
from pydantic import JsonValue

from tests.adapters.base.helpers.parent_row import ParentRow
from tests.adapters.base.helpers.value_adapter import ValueAdapter


class TestDocumentRoundTrip:
    """Tests that ``DocumentAdapter`` builds a document back exactly from its typed rows."""

    DOCUMENTS: List[JsonValue] = [
        {},
        [],
        None,
        "",
        "text",
        True,
        False,
        0,
        1,
        -7,
        1.5,
        -0.25,
        12345678.125,
        12345678901234567890123456789,
        {"a": {}, "b": [], "c": None},
        [[], {}, None, [[]], [{}]],
        {"a": [1, [2, [3, {"b": [True, None]}]]], "c": {"d": {"e": "f"}}},
        {"a/b": 1, "a~b": 2, "~": 3, "/": 4, "~0": 5, "~1": 6, "~2": 7, "": 8},
        {"[": 1, "[0]": 2, "[x": 3, "a[0]": 4},
        [0, 1, True, False, 0.0, 1.0],
        {"zero": 0, "one": 1, "yes": True, "no": False},
        {"unicode": "café 中文", "empty": "", "spaces": "  x  "},
    ]

    def _round_trip(self, document: JsonValue, reverse: bool = False) -> JsonValue:
        """Store a document as rows and build it back.

        Args:
            document (JsonValue): The document.
            reverse (bool): Whether to give the rows back in reverse order.

        Returns:
            JsonValue: The document built back.
        """
        adapter = ValueAdapter()
        rows = adapter.to_values(ParentRow(id="p1"), document)
        if reverse:
            rows.reverse()
        return adapter.to_document(rows)

    @pytest.mark.parametrize("document", DOCUMENTS)
    def test_a_document_is_built_back_exactly(self, document: JsonValue) -> None:
        """Check that ``to_document`` undoes ``to_values``, types included.

        Args:
            document (JsonValue): A document.
        """
        back = self._round_trip(document)
        assert json.dumps(back, sort_keys=True) == json.dumps(document, sort_keys=True)

    @pytest.mark.parametrize("document", DOCUMENTS)
    def test_the_order_of_the_rows_does_not_matter(self, document: JsonValue) -> None:
        """Check that the rows give the same document in reverse order.

        Args:
            document (JsonValue): A document.
        """
        back = self._round_trip(document, reverse=True)
        assert json.dumps(back, sort_keys=True) == json.dumps(document, sort_keys=True)

    @pytest.mark.parametrize("value", [True, False])
    def test_a_boolean_is_not_read_back_as_a_number(self, value: bool) -> None:
        """Check that a boolean comes back as a ``bool``.

        Args:
            value (bool): A boolean.
        """
        assert self._round_trip([value]) == [value]
        back = self._round_trip([value])
        assert isinstance(back, list)
        assert isinstance(back[0], bool)

    @pytest.mark.parametrize("value", [0, 1, 10, 12345678901234567890])
    def test_an_integer_comes_back_as_an_integer(self, value: int) -> None:
        """Check that an integer is not read back as a float.

        Args:
            value (int): An integer.
        """
        back = self._round_trip([value])
        assert isinstance(back, list)
        assert type(back[0]) is int
        assert back[0] == value

    @pytest.mark.parametrize("value", [0.0, 1.0, 1.5, -2.25, 0.1])
    def test_a_float_comes_back_as_a_float(self, value: float) -> None:
        """Check that a float is not read back as an integer.

        Args:
            value (float): A float.
        """
        back = self._round_trip([value])
        assert isinstance(back, list)
        assert type(back[0]) is float
        assert back[0] == value
