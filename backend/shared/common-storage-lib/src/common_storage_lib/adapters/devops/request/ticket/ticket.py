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
from common_storage_lib.tables.devops.request.ticket.ticket import UserTicketTable
from erp_models.records.request.enums import RequestState
from erp_models.records.request.status import RequestStatus


class UserTicketAdapter(TableAdapter[RequestStatus, UserTicketTable]):
    """The adapter of the user ticket with its current status.

    Attributes:
        github_id (int): The identifier of the ticket on GitHub, which the status lacks.
    """

    def __init__(self, github_id: int, logger: Optional[Logger] = None) -> None:
        """Initialise the adapter.

        Args:
            github_id (int): The identifier of the ticket on GitHub, which the status lacks.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.github_id = github_id

    ############################
    # Publicly Exposed Methods #
    ############################

    @property
    def table(self) -> Type[UserTicketTable]:
        """Give the table class of the rows.

        Returns:
            Type[UserTicketTable]: The table class.
        """
        return UserTicketTable

    def to_rows(self, model: RequestStatus) -> List[TableBase]:
        """Give the row of the model, and no other row.

        Args:
            model (RequestStatus): The model.

        Returns:
            List[TableBase]: The one row.
        """
        self.logger.info("Start giving the rows of one user ticket with its current status.")
        row = UserTicketTable(
            number=model.request,
            github_id=self.github_id,
            title=model.title,
            status=model.status.value,
            release=model.release,
            reason=model.reason,
            status_changed_at=model.changed_at,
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
        self.logger.info("Start building one user ticket with its current status from %d rows.", len(rows))
        row = rows[0] if len(rows) == 1 else None
        if not isinstance(row, UserTicketTable):
            self.logger.error("Expected one row of the table UserTicketTable, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one row of the table UserTicketTable.")
        if row.status_changed_at is None:
            self.logger.error("The row has no status_changed_at, so it holds no status.")
            raise SEAdapterRowsError("The row has no status_changed_at.")
        try:
            model = RequestStatus(
                request=row.number,
                status=RequestState(row.status),
                release=row.release,
                reason=row.reason,
                title=row.title,
                changed_at=row.status_changed_at,
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot build one user ticket with its current status: %s.", type(error).__name__)
            raise SEAdapterRowsError("Cannot build one user ticket with its current status from its row.") from error
        self.logger.debug("Built one user ticket with its current status.")
        return model
