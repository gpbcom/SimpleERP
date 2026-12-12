from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import Dict, Optional, Union

import pytest
from pydantic import JsonValue

from common_storage_lib.tables.base.enums import ValueKind
from tests.adapters.base.helpers.parent_row import ParentRow
from tests.adapters.base.helpers.value_adapter import ValueAdapter
from tests.adapters.base.helpers.value_row import ValueRow


class TestDocumentPaths:
    """Tests of the exact paths, kinds and values that ``DocumentAdapter`` writes."""

    def _rows(self, document: JsonValue) -> Dict[str, ValueRow]:
        """Store a document and index its rows by path.

        Args:
            document (JsonValue): The document.

        Returns:
            Dict[str, ValueRow]: The rows by path.
        """
        rows = ValueAdapter().to_values(ParentRow(id="p1"), document)
        return {row.path: row for row in rows}

    @pytest.mark.parametrize(
        ("document", "path", "kind"),
        [
            ("x", "", "text"),
            (True, "", "boolean"),
            (3, "", "number"),
            (None, "", "null"),
            ([], "", "empty-list"),
            ({}, "", "empty-object"),
            ({"a": 1}, "/a", "number"),
            ([1], "/[0]", "number"),
            ({"a": {"b": [{"c": True}]}}, "/a/b/[0]/c", "boolean"),
            ({"a": []}, "/a", "empty-list"),
            ({"a": {}}, "/a", "empty-object"),
            ({"a": None}, "/a", "null"),
            ({"a": ["x", "y"]}, "/a/[1]", "text"),
            ({"": 1}, "/", "number"),
        ],
    )
    def test_a_leaf_has_its_path_and_its_kind(self, document: JsonValue, path: str, kind: str) -> None:
        """Check the path and the kind of one leaf of a small document.

        Args:
            document (JsonValue): A small document.
            path (str): The path expected for one of its rows.
            kind (str): The kind expected for that row.
        """
        rows = self._rows(document)
        assert path in rows
        assert rows[path].kind == kind

    @pytest.mark.parametrize(
        ("key", "path"),
        [
            ("a/b", "/a~1b"),
            ("a~b", "/a~0b"),
            ("~", "/~0"),
            ("/", "/~1"),
            ("~1", "/~01"),
            ("[0]", "/~20]"),
            ("[x", "/~2x"),
            ("a[0]", "/a[0]"),
        ],
    )
    def test_a_key_is_escaped_in_its_path(self, key: str, path: str) -> None:
        """Check that ``~``, ``/`` and a leading ``[`` are escaped.

        Args:
            key (str): An object key.
            path (str): The path of its value.
        """
        assert list(self._rows({key: 1})) == [path]

    def test_a_document_has_one_row_per_leaf_and_none_for_a_container_with_content(self) -> None:
        """Check that only the leaves, the empty lists and the empty objects have a row."""
        rows = self._rows({"a": [1, 2], "b": {"c": []}, "d": {}})
        assert sorted(rows) == ["/a/[0]", "/a/[1]", "/b/c", "/d"]

    def test_every_row_has_the_keys_of_its_parent(self) -> None:
        """Check that each row carries the key of the parent given."""
        rows = ValueAdapter().to_values(ParentRow(id="parent-7"), {"a": 1, "b": [2]})
        assert {row.parent_id for row in rows} == {"parent-7"}

    @pytest.mark.parametrize(
        ("document", "kind", "column", "value"),
        [
            ("x", ValueKind.TEXT, "text_value", "x"),
            ("", ValueKind.TEXT, "text_value", ""),
            (True, ValueKind.BOOLEAN, "boolean_value", True),
            (False, ValueKind.BOOLEAN, "boolean_value", False),
            (0, ValueKind.NUMBER, "number_value", Decimal("0")),
            (1, ValueKind.NUMBER, "number_value", Decimal("1")),
            (42, ValueKind.NUMBER, "number_value", Decimal("42")),
            (1.5, ValueKind.NUMBER, "number_value", Decimal("1.5")),
            (0.1, ValueKind.NUMBER, "number_value", Decimal("0.1")),
            (10**30, ValueKind.NUMBER, "number_value", Decimal(10**30)),
        ],
    )
    def test_a_leaf_sets_its_own_column_and_leaves_the_others_null(
        self, document: JsonValue, kind: ValueKind, column: str, value: Union[Decimal, bool, str, datetime, None]
    ) -> None:
        """Check that a leaf fills the column of its kind and no other.

        Args:
            document (JsonValue): A leaf.
            kind (ValueKind): Its kind.
            column (str): The value column that holds it.
            value (Union[Decimal, bool, str, datetime, None]): The value expected there.
        """
        row = self._rows(document)[""]
        assert row.kind == kind.value
        columns = ["text_value", "number_value", "boolean_value", "date_value"]
        for name in columns:
            if name == column:
                assert getattr(row, name) == value
                assert type(getattr(row, name)) is type(value)
            else:
                assert getattr(row, name) is None

    @pytest.mark.parametrize("document", [None, [], {}])
    def test_a_leaf_without_a_value_leaves_every_value_column_null(self, document: JsonValue) -> None:
        """Check that ``null``, ``empty-list`` and ``empty-object`` hold no value.

        Args:
            document (JsonValue): A leaf without a value.
        """
        row = self._rows(document)[""]
        assert [row.text_value, row.number_value, row.boolean_value, row.date_value] == [None] * 4

    def test_a_date_row_is_read_back_as_iso_text(self) -> None:
        """Check that a ``date`` row gives its ISO-8601 text in the document."""
        moment = datetime(2026, 1, 2, 3, 4, 5, tzinfo=UTC)
        row = ValueRow(parent_id="p1", path="/when", kind=ValueKind.DATE.value, date_value=moment)
        assert ValueAdapter().to_document([row]) == {"when": moment.isoformat()}

    @pytest.mark.parametrize(
        ("number", "expected"),
        [(Decimal("5"), 5), (Decimal("50"), 50), (Decimal("5E+3"), 5000), (Decimal("1.5"), 1.5), (Decimal("2.0"), 2.0)],
    )
    def test_a_number_is_an_integer_when_its_exponent_is_not_negative(
        self, number: Decimal, expected: Optional[float]
    ) -> None:
        """Check the reading of a ``number`` row.

        Args:
            number (Decimal): The stored number.
            expected (Optional[float]): The value read back.
        """
        row = ValueRow(parent_id="p1", path="", kind=ValueKind.NUMBER.value, number_value=number)
        back = ValueAdapter().to_document([row])
        assert back == expected
        assert type(back) is type(expected)
