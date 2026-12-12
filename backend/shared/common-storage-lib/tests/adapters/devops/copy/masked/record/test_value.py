from __future__ import annotations

from typing import Dict, List, Tuple

import pytest
from pydantic import JsonValue

from common_storage_lib.adapters.devops.copy.masked.record.value import MaskedCopyRecordValueAdapter
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from common_storage_lib.tables.devops.copy.masked.record.record import MaskedCopyRecordTable
from common_storage_lib.tables.devops.copy.masked.record.value import MaskedCopyRecordValueTable
from erp_models.records.copy.masked import MaskedCopy


class TestMaskedCopyRecordValueAdapter:
    """The tests of the adapter of the content of the records, one value row per leaf of the document."""

    def test_the_adapter_serves_the_masked_copy_record_value_table(self) -> None:
        """Check that ``table`` is ``MaskedCopyRecordValueTable``."""
        assert MaskedCopyRecordValueAdapter().table is MaskedCopyRecordValueTable

    def test_it_gives_the_value_rows_of_every_record_and_no_other_row(self, a_copy: MaskedCopy) -> None:
        """Check the key, the path and the kind of each value row, in a path made of JSON Pointers and ``[n]``.

        Args:
            a_copy (MaskedCopy): A ready copy with two records.
        """
        rows = MaskedCopyRecordValueAdapter().to_rows(a_copy)
        assert all(isinstance(row, MaskedCopyRecordValueTable) for row in rows)
        assert sorted((row.record_type, row.position, row.path, str(row.kind)) for row in rows) == [
            ("customer", 0, "/lines/[0]/quantity", "number"),
            ("customer", 0, "/lines/[0]/sku", "text"),
            ("customer", 0, "/meta", "empty-object"),
            ("customer", 0, "/name", "text"),
            ("customer", 0, "/note", "null"),
            ("customer", 0, "/tags", "empty-list"),
            ("customer", 1, "", "empty-object"),
        ]
        assert {row.run_id for row in rows} == {"run-1"}

    def test_the_model_has_only_the_records_filled(self, a_copy: MaskedCopy, copy_row: MaskedCopyTable) -> None:
        """Check that the model built from the copy row and the value rows holds the records and nothing else.

        Args:
            a_copy (MaskedCopy): A ready copy with two records.
            copy_row (MaskedCopyTable): The row of the copy.
        """
        adapter = MaskedCopyRecordValueAdapter()
        model = adapter.to_model([copy_row, *adapter.to_rows(a_copy)])
        assert model.records["customer"] == a_copy.records["customer"]
        assert model.logs == []
        assert model.events == []
        assert model.metrics == {}

    def test_an_empty_document_is_one_empty_object_row_at_the_root(self) -> None:
        """Check that ``{}`` gives one row, of kind ``empty-object``, at the path ``""``."""
        parent = MaskedCopyRecordTable(run_id="run-1", record_type="customer", position=3)
        rows = MaskedCopyRecordValueAdapter().to_values(parent, {})
        assert [(row.path, str(row.kind)) for row in rows] == [("", "empty-object")]
        assert [(row.run_id, row.record_type, row.position) for row in rows] == [("run-1", "customer", 3)]

    @pytest.mark.parametrize(
        ("document", "expected"),
        [
            ({"a": []}, [("/a", "empty-list")]),
            ({"a": {}}, [("/a", "empty-object")]),
            ({"a": None}, [("/a", "null")]),
            ({"a": "x", "b": 2.5, "c": True}, [("/a", "text"), ("/b", "number"), ("/c", "boolean")]),
            ({"a": [1, {"b": False}]}, [("/a/[0]", "number"), ("/a/[1]/b", "boolean")]),
        ],
    )
    def test_each_leaf_of_a_document_is_one_row_with_its_own_kind(
        self, document: Dict[str, JsonValue], expected: List[Tuple[str, str]]
    ) -> None:
        """Check the path and the kind that each kind of leaf gets, among them an empty list, an empty object, a null.

        Args:
            document (Dict[str, JsonValue]): The document of a record.
            expected (List[Tuple[str, str]]): The path and the kind of each row.
        """
        parent = MaskedCopyRecordTable(run_id="run-1", record_type="customer", position=0)
        rows = MaskedCopyRecordValueAdapter().to_values(parent, document)
        assert sorted((row.path, str(row.kind)) for row in rows) == sorted(expected)

    @pytest.mark.parametrize(
        "document",
        [{}, {"a": []}, {"a": {}}, {"a": None}, {"a": [[], {}, None]}, {"a": [1, {"b": "x", "c": [2.5, True]}]}],
    )
    def test_a_document_reads_back_equal_whatever_the_order_of_its_rows(self, document: Dict[str, JsonValue]) -> None:
        """Check that ``to_values`` then ``to_document`` gives the document back, for rows in the reverse order too.

        Args:
            document (Dict[str, JsonValue]): The document of a record.
        """
        adapter = MaskedCopyRecordValueAdapter()
        parent = MaskedCopyRecordTable(run_id="run-1", record_type="customer", position=0)
        rows = adapter.to_values(parent, document)
        assert adapter.to_document(rows) == document
        assert adapter.to_document(list(reversed(rows))) == document
