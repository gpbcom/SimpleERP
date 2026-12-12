from __future__ import annotations

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.copy.masked.log import MaskedCopyLogAdapter
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from common_storage_lib.tables.devops.copy.masked.log import MaskedCopyLogTable
from erp_models.records.copy.masked import MaskedCopy


class TestMaskedCopyLogAdapter:
    """The tests of the adapter of the log lines of a masked copy."""

    def test_the_adapter_serves_the_masked_copy_log_table(self) -> None:
        """Check that ``table`` is ``MaskedCopyLogTable``."""
        assert MaskedCopyLogAdapter().table is MaskedCopyLogTable

    def test_it_gives_one_row_per_line_and_no_other_row(self, a_copy: MaskedCopy) -> None:
        """Check that the rows are those of the log table only, one per line, in the order of the lines.

        Args:
            a_copy (MaskedCopy): A ready copy with two log lines.
        """
        rows = MaskedCopyLogAdapter().to_rows(a_copy)
        assert all(isinstance(row, MaskedCopyLogTable) for row in rows)
        assert [(row.run_id, row.position, row.line) for row in rows] == [
            ("run-1", 0, "first line"),
            ("run-1", 1, "second line"),
        ]

    def test_the_model_has_only_the_logs_filled(self, a_copy: MaskedCopy, copy_row: MaskedCopyTable) -> None:
        """Check that the model built from the copy row and the log rows holds the logs and nothing else.

        Args:
            a_copy (MaskedCopy): A ready copy with two log lines.
            copy_row (MaskedCopyTable): The row of the copy.
        """
        adapter = MaskedCopyLogAdapter()
        model = adapter.to_model([copy_row, *adapter.to_rows(a_copy)])
        assert model == a_copy.model_copy(update={"records": {}, "events": [], "metrics": {}})

    def test_a_copy_without_a_line_gives_no_row(self, a_held_copy: MaskedCopy) -> None:
        """Check that a copy without logs gives no row.

        Args:
            a_held_copy (MaskedCopy): A copy that holds no content.
        """
        assert MaskedCopyLogAdapter().to_rows(a_held_copy) == []

    def test_rows_without_the_row_of_the_copy_are_refused(self, a_copy: MaskedCopy) -> None:
        """Check that no model is built from log rows alone.

        Args:
            a_copy (MaskedCopy): A ready copy with two log lines.
        """
        adapter = MaskedCopyLogAdapter()
        with pytest.raises(SEAdapterRowsError):
            adapter.to_model(adapter.to_rows(a_copy))
