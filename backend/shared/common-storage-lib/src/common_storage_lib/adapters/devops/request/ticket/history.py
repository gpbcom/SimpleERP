from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# Third-party imports
from pydantic import ValidationError

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.request.ticket.history import UserTicketHistoryTable
from erp_models.records.request.enums import RequestState
from erp_models.records.request.status import RequestStatus


class UserTicketHistoryAdapter(TableAdapter[RequestStatus, UserTicketHistoryTable]):
    """The adapter of the history entry of a user ticket."""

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
    def table(self) -> Type[UserTicketHistoryTable]:
        """Give the table class of the rows.

        Returns:
            Type[UserTicketHistoryTable]: The table class.
        """
        return UserTicketHistoryTable

    def to_rows(self, model: RequestStatus) -> List[TableBase]:
        """Give the row of the model, and no other row.

        Args:
            model (RequestStatus): The model.

        Returns:
            List[TableBase]: The one row.
        """
        self.logger.info("Start giving the rows of one history entry of a user ticket.")
        row = UserTicketHistoryTable(
            ticket_number=model.request,
            status=model.status.value,
            release=model.release,
            reason=model.reason,
            title=model.title,
            changed_at=model.changed_at,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> RequestStatus:
        """Build the model back from its row.

        Args:
            rows (List[TableBase]): The one row of the table.

        Returns:
            RequestStatus: The model.

        Raises:
            SEAdapterRowsError: If the rows are not exactly one row of the table, or do not build a valid model.
        """
        self.logger.info("Start building one history entry of a user ticket from %d rows.", len(rows))
        row = rows[0] if len(rows) == 1 else None
        if not isinstance(row, UserTicketHistoryTable):
            self.logger.error("Expected one row of the table UserTicketHistoryTable, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one row of the table UserTicketHistoryTable.")
        try:
            model = RequestStatus(
                request=row.ticket_number,
                status=RequestState(row.status),
                release=row.release,
                reason=row.reason,
                title=row.title,
                changed_at=row.changed_at,
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot build one history entry of a user ticket: %s.", type(error).__name__)
            raise SEAdapterRowsError("Cannot build one history entry of a user ticket from its row.") from error
        self.logger.debug("Built one history entry of a user ticket.")
        return model
