from __future__ import annotations

import pytest

from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.devops.copy.masked.metric import MaskedCopyMetricAdapter
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from common_storage_lib.tables.devops.copy.masked.metric import MaskedCopyMetricTable
from erp_models.records.copy.masked import MaskedCopy


class TestMaskedCopyMetricAdapter:
    """The tests of the adapter of the metrics of a masked copy."""

    def test_the_adapter_serves_the_masked_copy_metric_table(self) -> None:
        """Check that ``table`` is ``MaskedCopyMetricTable``."""
        assert MaskedCopyMetricAdapter().table is MaskedCopyMetricTable

    def test_it_gives_one_row_per_metric_and_no_other_row(self, a_copy: MaskedCopy) -> None:
        """Check that the rows are those of the metric table only, one per name.

        Args:
            a_copy (MaskedCopy): A ready copy with two metrics.
        """
        rows = MaskedCopyMetricAdapter().to_rows(a_copy)
        assert all(isinstance(row, MaskedCopyMetricTable) for row in rows)
        assert sorted((row.run_id, row.name, row.value) for row in rows) == [
            ("run-1", "orders", 3.0),
            ("run-1", "revenue", 12.5),
        ]

    def test_the_model_has_only_the_metrics_filled(self, a_copy: MaskedCopy, copy_row: MaskedCopyTable) -> None:
        """Check that the model built from the copy row and the metric rows holds the metrics and nothing else.

        Args:
            a_copy (MaskedCopy): A ready copy with two metrics.
            copy_row (MaskedCopyTable): The row of the copy.
        """
        adapter = MaskedCopyMetricAdapter()
        model = adapter.to_model([copy_row, *adapter.to_rows(a_copy)])
        assert model == a_copy.model_copy(update={"records": {}, "logs": [], "events": []})

    def test_a_copy_without_a_metric_gives_no_row(self, a_held_copy: MaskedCopy) -> None:
        """Check that a copy without metrics gives no row.

        Args:
            a_held_copy (MaskedCopy): A copy that holds no content.
        """
        assert MaskedCopyMetricAdapter().to_rows(a_held_copy) == []

    def test_rows_without_the_row_of_the_copy_are_refused(self, a_copy: MaskedCopy) -> None:
        """Check that no model is built from metric rows alone.

        Args:
            a_copy (MaskedCopy): A ready copy with two metrics.
        """
        adapter = MaskedCopyMetricAdapter()
        with pytest.raises(SEAdapterRowsError):
            adapter.to_model(adapter.to_rows(a_copy))
