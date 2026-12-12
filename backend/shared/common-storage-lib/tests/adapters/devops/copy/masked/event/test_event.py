from __future__ import annotations

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.copy.masked.event.event import MaskedCopyEventAdapter
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from common_storage_lib.tables.devops.copy.masked.event.event import MaskedCopyEventTable
from common_storage_lib.tables.devops.copy.masked.event.value import MaskedCopyEventValueTable
from erp_models.records.copy.masked import MaskedCopy


class TestMaskedCopyEventAdapter:
    """The tests of the adapter of the events of a masked copy, with the value rows of their content."""

    def test_the_adapter_serves_the_masked_copy_event_table(self) -> None:
        """Check that ``table`` is ``MaskedCopyEventTable``."""
        assert MaskedCopyEventAdapter().table is MaskedCopyEventTable

    def test_it_gives_the_event_rows_and_their_value_rows_only(self, a_copy: MaskedCopy) -> None:
        """Check that the rows are those of the event table and of its value table, and no other.

        Args:
            a_copy (MaskedCopy): A ready copy with two events.
        """
        rows = MaskedCopyEventAdapter().to_rows(a_copy)
        assert {type(row) for row in rows} == {MaskedCopyEventTable, MaskedCopyEventValueTable}
        assert [row.position for row in rows if isinstance(row, MaskedCopyEventTable)] == [0, 1]
        assert len([row for row in rows if isinstance(row, MaskedCopyEventValueTable)]) == 3

    def test_an_event_row_comes_before_its_value_rows(self, a_copy: MaskedCopy) -> None:
        """Check that the parents come first: no value row precedes the event row it belongs to.

        Args:
            a_copy (MaskedCopy): A ready copy with two events.
        """
        seen = set()
        for row in MaskedCopyEventAdapter().to_rows(a_copy):
            if isinstance(row, MaskedCopyEventTable):
                seen.add((row.run_id, row.position))
            if isinstance(row, MaskedCopyEventValueTable):
                assert (row.run_id, row.position) in seen

    def test_the_model_has_only_the_events_filled(self, a_copy: MaskedCopy, copy_row: MaskedCopyTable) -> None:
        """Check that the model built from the copy row and these rows holds the events and nothing else.

        Args:
            a_copy (MaskedCopy): A ready copy with two events.
            copy_row (MaskedCopyTable): The row of the copy.
        """
        adapter = MaskedCopyEventAdapter()
        model = adapter.to_model([copy_row, *adapter.to_rows(a_copy)])
        assert model == a_copy.model_copy(update={"records": {}, "logs": [], "metrics": {}})

    def test_rows_without_the_row_of_the_copy_are_refused(self, a_copy: MaskedCopy) -> None:
        """Check that no model is built from event rows alone.

        Args:
            a_copy (MaskedCopy): A ready copy with two events.
        """
        adapter = MaskedCopyEventAdapter()
        with pytest.raises(SEAdapterRowsError):
            adapter.to_model(adapter.to_rows(a_copy))
