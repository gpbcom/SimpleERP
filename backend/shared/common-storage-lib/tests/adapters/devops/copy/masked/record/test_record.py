from __future__ import annotations

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.copy.masked.record.record import MaskedCopyRecordAdapter
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from common_storage_lib.tables.devops.copy.masked.record.record import MaskedCopyRecordTable
from common_storage_lib.tables.devops.copy.masked.record.value import MaskedCopyRecordValueTable
from erp_models.records.copy.masked import MaskedCopy


class TestMaskedCopyRecordAdapter:
    """The tests of the adapter of the records of a masked copy, with the value rows of their content."""

    def test_the_adapter_serves_the_masked_copy_record_table(self) -> None:
        """Check that ``table`` is ``MaskedCopyRecordTable``."""
        assert MaskedCopyRecordAdapter().table is MaskedCopyRecordTable

    def test_it_gives_the_record_rows_and_their_value_rows_only(self, a_copy: MaskedCopy) -> None:
        """Check that the rows are those of the record table and of its value table, and no other.

        Args:
            a_copy (MaskedCopy): A ready copy with two records.
        """
        rows = MaskedCopyRecordAdapter().to_rows(a_copy)
        assert {type(row) for row in rows} == {MaskedCopyRecordTable, MaskedCopyRecordValueTable}
        assert next(row for row in rows if isinstance(row, MaskedCopyRecordTable)).record_type == "customer"
        assert len([row for row in rows if isinstance(row, MaskedCopyRecordValueTable)]) == 7

    def test_a_record_row_comes_before_its_value_rows(self, a_copy: MaskedCopy) -> None:
        """Check that the parents come first: no value row precedes the record row it belongs to.

        Args:
            a_copy (MaskedCopy): A ready copy with two records.
        """
        rows = MaskedCopyRecordAdapter().to_rows(a_copy)
        seen = set()
        for row in rows:
            if isinstance(row, MaskedCopyRecordTable):
                seen.add((row.run_id, row.record_type, row.position))
            if isinstance(row, MaskedCopyRecordValueTable):
                assert (row.run_id, row.record_type, row.position) in seen

    def test_the_model_has_only_the_records_filled(self, a_copy: MaskedCopy, copy_row: MaskedCopyTable) -> None:
        """Check that the model built from the copy row and these rows holds the records, a type without one included.

        Args:
            a_copy (MaskedCopy): A ready copy with two records.
            copy_row (MaskedCopyTable): The row of the copy.
        """
        adapter = MaskedCopyRecordAdapter()
        model = adapter.to_model([copy_row, *adapter.to_rows(a_copy)])
        assert model == a_copy.model_copy(update={"logs": [], "events": [], "metrics": {}})

    def test_rows_without_the_row_of_the_copy_are_refused(self, a_copy: MaskedCopy) -> None:
        """Check that no model is built from record rows alone.

        Args:
            a_copy (MaskedCopy): A ready copy with two records.
        """
        adapter = MaskedCopyRecordAdapter()
        with pytest.raises(SEAdapterRowsError):
            adapter.to_model(adapter.to_rows(a_copy))
