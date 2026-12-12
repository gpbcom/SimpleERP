from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.devops.copy.masked.header import MaskedCopyHeader
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.metric import MaskedCopyMetricTable
from erp_models.records.copy.masked import MaskedCopy


class MaskedCopyMetricAdapter(TableAdapter[MaskedCopy, MaskedCopyMetricTable]):
    """The adapter of the metrics of a masked copy, one row per name.

    Attributes:
        header (MaskedCopyHeader): The helper that finds the copy row and builds the model.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.header = MaskedCopyHeader()

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[MaskedCopyMetricTable]:
        """Give the table class of the metric rows.

        Returns:
            Type[MaskedCopyMetricTable]: The table class.
        """
        return MaskedCopyMetricTable

    def to_rows(self, model: MaskedCopy) -> List[TableBase]:
        """Give one row per metric.

        Args:
            model (MaskedCopy): The copy.

        Returns:
            List[TableBase]: The metric rows.
        """
        self.logger.info("Start giving the metric rows of run %s.", model.run_id.value)
        rows: List[TableBase] = [
            MaskedCopyMetricTable(run_id=model.run_id.value, name=name, value=value)
            for name, value in model.metrics.items()
        ]
        return rows

    def to_model(self, rows: List[TableBase]) -> MaskedCopy:
        """Build a copy with only its metrics filled, from the copy row and the metric rows.

        Args:
            rows (List[TableBase]): The copy row and the metric rows. Other rows are left out.

        Returns:
            MaskedCopy: The copy.

        Raises:
            SEAdapterRowsError: If the copy row is missing.
        """
        self.logger.info("Start building the metrics of a copy from %d rows.", len(rows))
        copy = self.header.row(rows)
        metrics = {row.name: float(row.value) for row in rows if isinstance(row, MaskedCopyMetricTable)}
        return self.header.model(copy).model_copy(update={"metrics": metrics})
