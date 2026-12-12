from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.read import CopyReadTable
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import ReadOutcome
from erp_models.records.copy.read import CopyRead


class CopyReadAdapter(TableAdapter[CopyRead, CopyReadTable]):
    """The adapter of the reads of a masked copy, one row per read."""

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[CopyReadTable]:
        """Give the table class of the read rows.

        Returns:
            Type[CopyReadTable]: The table class.
        """
        return CopyReadTable

    def to_rows(self, model: CopyRead) -> List[TableBase]:
        """Give the row of one read.

        Args:
            model (CopyRead): The read.

        Returns:
            List[TableBase]: The row, whose ``id`` the database gives.
        """
        self.logger.info("Start giving the row of a read of run %s.", model.run_id.value)
        row = CopyReadTable(
            run_id=model.run_id.value,
            company_id=model.company_id.value,
            tool=model.tool,
            outcome=model.outcome.value,
            read_at=model.read_at,
            reason=model.reason,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> CopyRead:
        """Build a read back from its row.

        Args:
            rows (List[TableBase]): The row of the read.

        Returns:
            CopyRead: The read.

        Raises:
            SEAdapterRowsError: If there is not exactly one row, or it is not a read row.
        """
        self.logger.info("Start building a read from %d rows.", len(rows))
        if len(rows) != 1 or not isinstance(rows[0], CopyReadTable):
            self.logger.error("Expected one read row, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one read row.")
        row = rows[0]
        return CopyRead(
            run_id=RecordId(value=row.run_id),
            company_id=CompanyId(value=row.company_id),
            tool=row.tool,
            outcome=ReadOutcome(row.outcome),
            read_at=row.read_at,
            reason=row.reason,
        )
