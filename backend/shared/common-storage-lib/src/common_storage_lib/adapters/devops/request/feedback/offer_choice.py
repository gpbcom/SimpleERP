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
from common_storage_lib.tables.devops.request.feedback.offer_choice import RequestOfferChoiceTable
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.offer.enums import OfferChoice


class RequestOfferChoiceAdapter(TableAdapter[RequestOfferChoice, RequestOfferChoiceTable]):
    """The adapter of the offer choice of a company."""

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
    def table(self) -> Type[RequestOfferChoiceTable]:
        """Give the table class of the rows.

        Returns:
            Type[RequestOfferChoiceTable]: The table class.
        """
        return RequestOfferChoiceTable

    def to_rows(self, model: RequestOfferChoice) -> List[TableBase]:
        """Give the row of the model, and no other row.

        Args:
            model (RequestOfferChoice): The model.

        Returns:
            List[TableBase]: The one row.
        """
        self.logger.info("Start giving the rows of one offer choice of a company.")
        row = RequestOfferChoiceTable(
            ticket_number=model.request,
            company_id=model.company.value,
            choice=model.choice.value,
            chosen_at=model.chosen_at,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> RequestOfferChoice:
        """Build the model back from its row.

        Args:
            rows (List[TableBase]): The one row of the table.

        Returns:
            RequestOfferChoice: The model.

        Raises:
            SEAdapterRowsError: If the rows are not exactly one row of the table, or do not build a valid model.
        """
        self.logger.info("Start building one offer choice of a company from %d rows.", len(rows))
        row = rows[0] if len(rows) == 1 else None
        if not isinstance(row, RequestOfferChoiceTable):
            self.logger.error("Expected one row of the table RequestOfferChoiceTable, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one row of the table RequestOfferChoiceTable.")
        try:
            model = RequestOfferChoice(
                request=row.ticket_number,
                company=CompanyId(value=row.company_id),
                choice=OfferChoice(row.choice),
                chosen_at=row.chosen_at,
            )
        except (ValidationError, ValueError) as error:
            self.logger.error("Cannot build one offer choice of a company: %s.", type(error).__name__)
            raise SEAdapterRowsError("Cannot build one offer choice of a company from its row.") from error
        self.logger.debug("Built one offer choice of a company.")
        return model
