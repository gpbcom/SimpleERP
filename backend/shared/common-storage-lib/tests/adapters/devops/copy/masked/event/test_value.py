from __future__ import annotations

from typing import Dict

import pytest
from pydantic import JsonValue

from common_storage_lib.adapters.devops.copy.masked.event.value import MaskedCopyEventValueAdapter
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from common_storage_lib.tables.devops.copy.masked.event.event import MaskedCopyEventTable
from common_storage_lib.tables.devops.copy.masked.event.value import MaskedCopyEventValueTable
from erp_models.records.copy.masked import MaskedCopy


class TestMaskedCopyEventValueAdapter:
    """The tests of the adapter of the content of the events, one value row per leaf of the document."""

    def test_the_adapter_serves_the_masked_copy_event_value_table(self) -> None:
        """Check that ``table`` is ``MaskedCopyEventValueTable``."""
        assert MaskedCopyEventValueAdapter().table is MaskedCopyEventValueTable

    def test_it_gives_the_value_rows_of_every_event_and_no_other_row(self, a_copy: MaskedCopy) -> None:
        """Check the key, the path and the kind of each value row.

        Args:
            a_copy (MaskedCopy): A ready copy with two events.
        """
        rows = MaskedCopyEventValueAdapter().to_rows(a_copy)
        assert all(isinstance(row, MaskedCopyEventValueTable) for row in rows)
        assert sorted((row.position, row.path, str(row.kind)) for row in rows) == [
            (0, "/data", "empty-object"),
            (0, "/type", "text"),
            (1, "", "empty-object"),
        ]
        assert {row.run_id for row in rows} == {"run-1"}

    def test_the_model_has_only_the_events_filled(self, a_copy: MaskedCopy, copy_row: MaskedCopyTable) -> None:
        """Check that the model built from the copy row and the value rows holds the events and nothing else.

        Args:
            a_copy (MaskedCopy): A ready copy with two events.
            copy_row (MaskedCopyTable): The row of the copy.
        """
        adapter = MaskedCopyEventValueAdapter()
        model = adapter.to_model([copy_row, *adapter.to_rows(a_copy)])
        assert model.events == a_copy.events
        assert model.records == {}
        assert model.logs == []
        assert model.metrics == {}

    @pytest.mark.parametrize(
        "document",
        [{}, {"a": []}, {"a": {}}, {"a": None}, {"a": [[], {}, None]}, {"a": [1, {"b": "x", "c": [2.5, True]}]}],
    )
    def test_a_document_reads_back_equal_whatever_the_order_of_its_rows(self, document: Dict[str, JsonValue]) -> None:
        """Check that ``to_values`` then ``to_document`` gives the document back, for rows in the reverse order too.

        Args:
            document (Dict[str, JsonValue]): The document of an event.
        """
        adapter = MaskedCopyEventValueAdapter()
        parent = MaskedCopyEventTable(run_id="run-1", position=0)
        rows = adapter.to_values(parent, document)
        assert [(row.run_id, row.position) for row in rows] == [("run-1", 0)] * len(rows)
        assert adapter.to_document(rows) == document
        assert adapter.to_document(list(reversed(rows))) == document
