from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import List, Optional

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.copy.masked.copy import MaskedCopyTable
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.masked import MaskedCopy
from erp_models.schema.responses.copy.enums import CopyState


class MaskedCopyHeader:
    """The copy row of a masked copy, found among rows and used to build the model that a part of the copy fills.

    Attributes:
        logger (Logger): Logger instance.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the helper.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Publicly Exposed Methods #
    ############################

    def row(self, rows: List[TableBase]) -> MaskedCopyTable:
        """Find the one row of the copy among rows.

        Args:
            rows (List[TableBase]): The rows.

        Returns:
            MaskedCopyTable: The row of the copy.

        Raises:
            SEAdapterRowsError: If there is no row of the copy, or more than one.
        """
        self.logger.info("Start looking for the copy row among %d rows.", len(rows))
        copies = [row for row in rows if isinstance(row, MaskedCopyTable)]
        if len(copies) != 1:
            self.logger.error("Expected one copy row, got %d.", len(copies))
            raise SEAdapterRowsError(f"Expected one copy row, got {len(copies)}.")
        return copies[0]

    def model(self, row: MaskedCopyTable) -> MaskedCopy:
        """Build a copy from its row, with no record, log, event or metric.

        Args:
            row (MaskedCopyTable): The row of the copy.

        Returns:
            MaskedCopy: The copy, whose parts a caller fills with ``model_copy``.
        """
        self.logger.info("Start building the copy of run %s.", row.run_id)
        return MaskedCopy(
            run_id=RecordId(value=row.run_id),
            company_id=CompanyId(value=row.company_id),
            country=row.country,
            state=CopyState(row.state),
            refreshed_at=row.refreshed_at,
        )
