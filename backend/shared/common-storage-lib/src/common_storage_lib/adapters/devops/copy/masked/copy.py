from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.devops.copy.masked.event.event import MaskedCopyEventAdapter
from common_storage_lib.adapters.devops.copy.masked.header import MaskedCopyHeader
from common_storage_lib.adapters.devops.copy.masked.log import MaskedCopyLogAdapter
from common_storage_lib.adapters.devops.copy.masked.metric import MaskedCopyMetricAdapter
from common_storage_lib.adapters.devops.copy.masked.record.record import MaskedCopyRecordAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from erp_models.records.copy.masked import MaskedCopy


class MaskedCopyAdapter(TableAdapter[MaskedCopy, MaskedCopyTable]):
    """The aggregate adapter of a masked copy, which composes the adapters of its parts.

    Attributes:
        header (MaskedCopyHeader): The helper that finds the copy row and builds the model.
        records (MaskedCopyRecordAdapter): The adapter of the records and their values.
        logs (MaskedCopyLogAdapter): The adapter of the log lines.
        events (MaskedCopyEventAdapter): The adapter of the events and their values.
        metrics (MaskedCopyMetricAdapter): The adapter of the metrics.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter and the adapters of the parts.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.header = MaskedCopyHeader()
        self.records = MaskedCopyRecordAdapter()
        self.logs = MaskedCopyLogAdapter()
        self.events = MaskedCopyEventAdapter()
        self.metrics = MaskedCopyMetricAdapter()

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[MaskedCopyTable]:
        """Give the table class of the copy row.

        Returns:
            Type[MaskedCopyTable]: The table class.
        """
        return MaskedCopyTable

    def to_rows(self, model: MaskedCopy) -> List[TableBase]:
        """Give the copy row, then the records and their values, the logs, the events and their values, the metrics.

        Args:
            model (MaskedCopy): The copy.

        Returns:
            List[TableBase]: The rows, each parent before its children.

        Notes:
            - The record types are kept in the copy row, so that a type without a record is not lost.
        """
        self.logger.info("Start giving the rows of the copy of run %s.", model.run_id.value)
        copy = MaskedCopyTable(
            run_id=model.run_id.value,
            company_id=model.company_id.value,
            country=model.country,
            state=model.state.value,
            record_types=list(model.records),
            refreshed_at=model.refreshed_at,
        )
        rows: List[TableBase] = [
            copy,
            *self.records.to_rows(model),
            *self.logs.to_rows(model),
            *self.events.to_rows(model),
            *self.metrics.to_rows(model),
        ]
        return rows

    def to_model(self, rows: List[TableBase]) -> MaskedCopy:
        """Build a copy back from its rows, whatever their order.

        Args:
            rows (List[TableBase]): The copy row and the rows of its parts.

        Returns:
            MaskedCopy: The copy.

        Raises:
            SEAdapterRowsError: If the copy row is missing, or the rows of a part do not fit.
        """
        self.logger.info("Start building a copy from %d rows.", len(rows))
        copy = self.header.row(rows)
        return self.header.model(copy).model_copy(
            update={
                "records": self.records.to_model(rows).records,
                "logs": self.logs.to_model(rows).logs,
                "events": self.events.to_model(rows).events,
                "metrics": self.metrics.to_model(rows).metrics,
            }
        )
