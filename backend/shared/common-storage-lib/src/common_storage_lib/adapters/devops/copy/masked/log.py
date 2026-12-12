from __future__ import annotations

# Standard library imports
from logging import Logger
from operator import attrgetter
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.adapters.devops.copy.masked.header import MaskedCopyHeader
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.log import MaskedCopyLogTable
from erp_models.records.copy.masked import MaskedCopy


class MaskedCopyLogAdapter(TableAdapter[MaskedCopy, MaskedCopyLogTable]):
    """The adapter of the log lines of a masked copy, one row per line.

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
    def table(self) -> Type[MaskedCopyLogTable]:
        """Give the table class of the log rows.

        Returns:
            Type[MaskedCopyLogTable]: The table class.
        """
        return MaskedCopyLogTable

    def to_rows(self, model: MaskedCopy) -> List[TableBase]:
        """Give one row per log line, the position being the index of the line.

        Args:
            model (MaskedCopy): The copy.

        Returns:
            List[TableBase]: The log rows, in the order of the lines.
        """
        self.logger.info("Start giving the log rows of run %s.", model.run_id.value)
        rows: List[TableBase] = [
            MaskedCopyLogTable(run_id=model.run_id.value, position=position, line=line)
            for position, line in enumerate(model.logs)
        ]
        return rows

    def to_model(self, rows: List[TableBase]) -> MaskedCopy:
        """Build a copy with only its logs filled, from the copy row and the log rows.

        Args:
            rows (List[TableBase]): The copy row and the log rows, in any order. Other rows are left out.

        Returns:
            MaskedCopy: The copy.

        Raises:
            SEAdapterRowsError: If the copy row is missing.
        """
        self.logger.info("Start building the logs of a copy from %d rows.", len(rows))
        copy = self.header.row(rows)
        lines = sorted((row for row in rows if isinstance(row, MaskedCopyLogTable)), key=attrgetter("position"))
        return self.header.model(copy).model_copy(update={"logs": [row.line for row in lines]})
