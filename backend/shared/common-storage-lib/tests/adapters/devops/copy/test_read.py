from __future__ import annotations

from datetime import UTC, datetime
from typing import Optional

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.copy.read import CopyReadAdapter
from common_storage_lib.tables.devops.copy.read import CopyReadTable
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import ReadOutcome
from erp_models.records.copy.read import CopyRead


class TestCopyReadAdapter:
    """The tests of the adapter of the reads of a masked copy."""

    def test_the_adapter_serves_the_copy_read_table(self) -> None:
        """Check that ``table`` is ``CopyReadTable``."""
        assert CopyReadAdapter().table is CopyReadTable

    @pytest.mark.parametrize(
        ("outcome", "reason"),
        [(ReadOutcome.SERVED, None), (ReadOutcome.REFUSED, "The copy is held for a person.")],
    )
    def test_a_read_gives_one_row_and_reads_back_equal(self, outcome: ReadOutcome, reason: Optional[str]) -> None:
        """Check that one read is one row with the columns of the model, and that the model comes back equal.

        Args:
            outcome (ReadOutcome): Whether the read was served or refused.
            reason (Optional[str]): Why a read was refused.
        """
        read = CopyRead(
            run_id=RecordId(value="run-1"),
            company_id=CompanyId(value="C-1"),
            tool="copy_status",
            outcome=outcome,
            read_at=datetime(2026, 1, 2, 3, 4, 5, tzinfo=UTC),
            reason=reason,
        )
        adapter = CopyReadAdapter()
        rows = adapter.to_rows(read)
        assert len(rows) == 1
        row = rows[0]
        assert isinstance(row, CopyReadTable)
        assert (row.run_id, row.company_id, row.tool, row.outcome, row.reason) == (
            "run-1",
            "C-1",
            "copy_status",
            outcome.value,
            reason,
        )
        assert adapter.to_model(rows) == read

    def test_no_rows_are_refused(self) -> None:
        """Check that no read is built from no row."""
        with pytest.raises(SEAdapterRowsError):
            CopyReadAdapter().to_model([])
