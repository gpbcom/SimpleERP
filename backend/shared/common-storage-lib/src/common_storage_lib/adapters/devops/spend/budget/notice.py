from __future__ import annotations

# Standard library imports
from logging import Logger
from typing import List, Optional, Type

# First-party imports
from common_storage_lib.adapters.base.exceptions import SEAdapterRowsError
from common_storage_lib.adapters.base.table import TableAdapter
from common_storage_lib.tables.base.table import TableBase
from common_storage_lib.tables.devops.spend.budget.notice import BudgetNoticeTable
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.notice import BudgetNotice


class BudgetNoticeAdapter(TableAdapter[BudgetNotice, BudgetNoticeTable]):
    """The adapter of the budget notice."""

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
    def table(self) -> Type[BudgetNoticeTable]:
        """Give the table class of the budget notice row.

        Returns:
            Type[BudgetNoticeTable]: The table class.
        """
        return BudgetNoticeTable

    def to_rows(self, model: BudgetNotice) -> List[TableBase]:
        """Give the row of one budget notice.

        Args:
            model (BudgetNotice): The model.

        Returns:
            List[TableBase]: The row, alone.
        """
        self.logger.info("Start giving the row of a budget notice.")
        row = BudgetNoticeTable(
            request_number=model.request,
            kind=model.notice_kind.value,
            threshold_pct=model.threshold_pct,
            spent_eur=model.spent_eur,
            amount_eur=model.amount_eur,
            raised_at=model.raised_at,
            recipients=model.recipients,
        )
        rows: List[TableBase] = [row]
        return rows

    def to_model(self, rows: List[TableBase]) -> BudgetNotice:
        """Build a budget notice back from its row.

        Args:
            rows (List[TableBase]): The row, alone.

        Returns:
            BudgetNotice: The model.

        Raises:
            SEAdapterRowsError: If there is not exactly one row, or it belongs to another table.
        """
        self.logger.info("Start building a budget notice from %d rows.", len(rows))
        if len(rows) != 1 or not isinstance(rows[0], BudgetNoticeTable):
            self.logger.error("Expected one budget notice row, got %d rows.", len(rows))
            raise SEAdapterRowsError("Expected one budget notice row.")
        row = rows[0]
        return BudgetNotice(
            request=row.request_number,
            notice_kind=BudgetNoticeKind(row.kind),
            threshold_pct=row.threshold_pct,
            spent_eur=row.spent_eur,
            amount_eur=row.amount_eur,
            raised_at=row.raised_at,
            recipients=row.recipients,
        )
