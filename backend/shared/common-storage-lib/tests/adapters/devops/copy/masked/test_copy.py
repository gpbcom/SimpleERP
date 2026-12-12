from __future__ import annotations

from collections import Counter
from typing import List

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.copy.masked.copy import MaskedCopyAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from common_storage_lib.tables.devops.copy.masked.event.event import MaskedCopyEventTable
from common_storage_lib.tables.devops.copy.masked.event.value import MaskedCopyEventValueTable
from common_storage_lib.tables.devops.copy.masked.log import MaskedCopyLogTable
from common_storage_lib.tables.devops.copy.masked.metric import MaskedCopyMetricTable
from common_storage_lib.tables.devops.copy.masked.record.record import MaskedCopyRecordTable
from common_storage_lib.tables.devops.copy.masked.record.value import MaskedCopyRecordValueTable
from erp_models.records.copy.masked import MaskedCopy


class TestMaskedCopyAdapter:
    """The tests of the aggregate adapter of the masked copy and of every table that holds a part of it."""

    def test_the_adapter_serves_the_masked_copy_table(self) -> None:
        """Check that ``table`` is ``MaskedCopyTable``."""
        assert MaskedCopyAdapter().table is MaskedCopyTable

    def test_the_first_row_is_the_copy_with_its_columns(self, a_copy: MaskedCopy) -> None:
        """Check that the first row is the copy, whose record types are kept even for a type without a record.

        Args:
            a_copy (MaskedCopy): A ready copy.
        """
        row = MaskedCopyAdapter().to_rows(a_copy)[0]
        assert isinstance(row, MaskedCopyTable)
        assert (row.run_id, row.company_id, row.country, row.state) == ("run-1", "C-1", "FR", "ready")
        assert row.refreshed_at == a_copy.refreshed_at
        assert sorted(row.record_types) == ["customer", "invoice"]

    def test_the_rows_of_every_table_follow_the_copy(self, a_copy: MaskedCopy) -> None:
        """Check the number of rows of each of the eight tables, with no content column in a record or an event.

        Args:
            a_copy (MaskedCopy): A ready copy.
        """
        rows = MaskedCopyAdapter().to_rows(a_copy)
        counts = Counter(type(row) for row in rows)
        assert counts == {
            MaskedCopyTable: 1,
            MaskedCopyRecordTable: 2,
            MaskedCopyRecordValueTable: 7,
            MaskedCopyLogTable: 2,
            MaskedCopyEventTable: 2,
            MaskedCopyEventValueTable: 3,
            MaskedCopyMetricTable: 2,
        }

    def test_each_row_comes_after_the_row_it_belongs_to(self, a_copy: MaskedCopy) -> None:
        """Check that the copy is first, and that a value row comes after its record or event row.

        Args:
            a_copy (MaskedCopy): A ready copy.
        """
        rows: List[TableBase] = MaskedCopyAdapter().to_rows(a_copy)
        assert isinstance(rows[0], MaskedCopyTable)
        for index, row in enumerate(rows):
            if isinstance(row, MaskedCopyRecordValueTable):
                parents = [
                    earlier
                    for earlier in rows[:index]
                    if isinstance(earlier, MaskedCopyRecordTable)
                    and (earlier.run_id, earlier.record_type, earlier.position)
                    == (row.run_id, row.record_type, row.position)
                ]
                assert len(parents) == 1
            if isinstance(row, MaskedCopyEventValueTable):
                parents = [
                    earlier
                    for earlier in rows[:index]
                    if isinstance(earlier, MaskedCopyEventTable)
                    and (earlier.run_id, earlier.position) == (row.run_id, row.position)
                ]
                assert len(parents) == 1

    def test_the_positions_follow_the_order_of_the_lists(self, a_copy: MaskedCopy) -> None:
        """Check that the position of a record, a log line and an event is its index in its list.

        Args:
            a_copy (MaskedCopy): A ready copy.
        """
        rows = MaskedCopyAdapter().to_rows(a_copy)
        assert [(row.record_type, row.position) for row in rows if isinstance(row, MaskedCopyRecordTable)] == [
            ("customer", 0),
            ("customer", 1),
        ]
        assert [(row.position, row.line) for row in rows if isinstance(row, MaskedCopyLogTable)] == [
            (0, "first line"),
            (1, "second line"),
        ]
        assert [row.position for row in rows if isinstance(row, MaskedCopyEventTable)] == [0, 1]

    def test_a_copy_reads_back_equal_with_its_empty_list_empty_object_and_null(self, a_copy: MaskedCopy) -> None:
        """Check that ``to_rows`` then ``to_model`` gives an equal copy, whose documents hold ``[]``, ``{}`` and null.

        Args:
            a_copy (MaskedCopy): A ready copy.
        """
        adapter = MaskedCopyAdapter()
        assert adapter.to_model(adapter.to_rows(a_copy)) == a_copy

    def test_the_copy_reads_back_whatever_the_order_of_its_rows(self, a_copy: MaskedCopy) -> None:
        """Check that the rows read from the database in any order give the same copy.

        Args:
            a_copy (MaskedCopy): A ready copy.
        """
        adapter = MaskedCopyAdapter()
        assert adapter.to_model(list(reversed(adapter.to_rows(a_copy)))) == a_copy

    def test_a_held_copy_has_only_its_row_and_reads_back_equal(self, a_held_copy: MaskedCopy) -> None:
        """Check that a copy without content writes one row only, and reads back equal.

        Args:
            a_held_copy (MaskedCopy): A copy that holds no content.
        """
        adapter = MaskedCopyAdapter()
        rows = adapter.to_rows(a_held_copy)
        assert [type(row) for row in rows] == [MaskedCopyTable]
        assert adapter.to_model(rows) == a_held_copy

    @pytest.mark.parametrize("rows", [[], [MaskedCopyLogTable(run_id="run-1", position=0, line="orphan")]])
    def test_rows_without_the_row_of_the_copy_are_refused(self, rows: List[TableBase]) -> None:
        """Check that no copy is built from rows that lack the row of the copy.

        Args:
            rows (List[TableBase]): Rows without a ``MaskedCopyTable``.
        """
        with pytest.raises(SEAdapterRowsError):
            MaskedCopyAdapter().to_model(rows)
