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
from common_storage_lib.tables.devops.request.feedback.rating import RequestRatingTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.rating import RequestRating


class RequestRatingAdapter(TableAdapter[RequestRating, RequestRatingTable]):
    """The adapter of the rating of a company."""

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
    def table(self) -> Type[RequestRatingTable]:
        """Give the table class of the rows.

        Returns:
            Type[RequestRatingTable]: The table class.
        """
        return RequestRatingTable

    def to_rows(self, model: RequestRating) -> List[TableBase]:
        """Give the row of the model, and no other row.

        Args:
            model (RequestRating): The model.

        Returns:
            List[TableBase]: The one row.
        """
        self.logger.info("Start giving the rows of one rating of a company.")
        row = RequestRatingTable(
            ticket_number=model.request,
            company_id=model.company.value,
            rating=model.rating,
            rated_at=model.rated_at,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> RequestRating:
        """Build the model back from its row.

        Args:
            rows (List[TableBase]): The one row of the table.

        Returns:
            RequestRating: The model.

        Raises:
            SEAdapterRowsError: If the rows are not exactly one row of the table, or do not build a valid model.
        """
        self.logger.info("Start building one rating of a company from %d rows.", len(rows))
        row = rows[0] if len(rows) == 1 else None
        if not isinstance(row, RequestRatingTable):
            self.logger.error("Expected one row of the table RequestRatingTable, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one row of the table RequestRatingTable.")
        try:
            model = RequestRating(
                request=row.ticket_number,
                company=CompanyId(value=row.company_id),
                rating=row.rating,
                rated_at=row.rated_at,
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot build one rating of a company: %s.", type(error).__name__)
            raise SEAdapterRowsError("Cannot build one rating of a company from its row.") from error
        self.logger.debug("Built one rating of a company.")
        return model
