from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.spend.budget.history import RequestBudgetHistoryTable
from erp_models.records.spend.budget.request import RequestBudget


class RequestBudgetHistoryAdapter(TableAdapter[RequestBudget, RequestBudgetHistoryTable]):
    """The adapter of the request budget history."""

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
    def table(self) -> Type[RequestBudgetHistoryTable]:
        """Give the table class of the request budget history row.

        Returns:
            Type[RequestBudgetHistoryTable]: The table class.
        """
        return RequestBudgetHistoryTable

    def to_rows(self, model: RequestBudget) -> List[TableBase]:
        """Give the row of one request budget history.

        Args:
            model (RequestBudget): The model.

        Returns:
            List[TableBase]: The row, alone.
        """
        self.logger.info("Start giving the row of a request budget history.")
        row = RequestBudgetHistoryTable(
            request_number=model.request,
            amount_eur=model.amount_eur,
            set_by=model.set_by,
            set_at=model.set_at,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> RequestBudget:
        """Build a request budget history back from its row.

        Args:
            rows (List[TableBase]): The row, alone.

        Returns:
            RequestBudget: The model.

        Raises:
            SEAdapterRowsError: If there is not exactly one row, or it belongs to another table.
        """
        self.logger.info("Start building a request budget history from %d rows.", len(rows))
        if len(rows) != 1 or not isinstance(rows[0], RequestBudgetHistoryTable):
            self.logger.error("Expected one request budget history row, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one request budget history row.")
        row = rows[0]
        return RequestBudget(
            request=row.request_number,
            amount_eur=row.amount_eur,
            set_by=row.set_by,
            set_at=row.set_at,
        )
