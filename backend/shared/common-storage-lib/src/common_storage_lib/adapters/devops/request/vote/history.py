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
from common_storage_lib.tables.devops.request.vote.history import RequestVoteHistoryTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote


class RequestVoteHistoryAdapter(TableAdapter[RequestVote, RequestVoteHistoryTable]):
    """The adapter of the history entry of a vote."""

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
    def table(self) -> Type[RequestVoteHistoryTable]:
        """Give the table class of the rows.

        Returns:
            Type[RequestVoteHistoryTable]: The table class.
        """
        return RequestVoteHistoryTable

    def to_rows(self, model: RequestVote) -> List[TableBase]:
        """Give the row of the model, and no other row.

        Args:
            model (RequestVote): The model.

        Returns:
            List[TableBase]: The one row.
        """
        self.logger.info("Start giving the rows of one history entry of a vote.")
        row = RequestVoteHistoryTable(
            ticket_number=model.request,
            company_id=model.company.value,
            state=model.state.value,
            voted_at=model.voted_at,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> RequestVote:
        """Build the model back from its row.

        Args:
            rows (List[TableBase]): The one row of the table.

        Returns:
            RequestVote: The model.

        Raises:
            SEAdapterRowsError: If the rows are not exactly one row of the table, or do not build a valid model.
        """
        self.logger.info("Start building one history entry of a vote from %d rows.", len(rows))
        row = rows[0] if len(rows) == 1 else None
        if not isinstance(row, RequestVoteHistoryTable):
            self.logger.error("Expected one row of the table RequestVoteHistoryTable, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one row of the table RequestVoteHistoryTable.")
        try:
            model = RequestVote(
                request=row.ticket_number,
                company=CompanyId(value=row.company_id),
                voted_at=row.voted_at,
                state=VoteState(row.state),
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot build one history entry of a vote: %s.", type(error).__name__)
            raise SEAdapterRowsError("Cannot build one history entry of a vote from its row.") from error
        self.logger.debug("Built one history entry of a vote.")
        return model
