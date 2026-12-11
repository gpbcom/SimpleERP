from __future__ import annotations

from typing import List, Tuple

from erp_devops.service.spend.budget import BudgetService
from erp_devops.storage.bases.database import Database
from erp_models.configuration.spend.budgets import BudgetsConfig
from erp_models.schema.responses.spend.budget.notice_page import BudgetNoticePage


class RecordingBudgetService(BudgetService):
    """A budget service that answers an empty page of notices and records the pages it was asked for.

    Attributes:
        asked (List[Tuple[int, int]]): The page and size of each call of ``list_notices``.
    """

    def __init__(self, config: BudgetsConfig, database: Database) -> None:
        """Build the service and an empty list of calls.

        Args:
            config (BudgetsConfig): The budgets configuration.
            database (Database): The database of the service.
        """
        super().__init__(config, database)
        self.asked: List[Tuple[int, int]] = []

    async def list_notices(self, page: int, size: int) -> BudgetNoticePage:
        """Record the page asked for and answer an empty page.

        Args:
            page (int): The number of the page.
            size (int): The size of the page.

        Returns:
            An empty page with the page and size asked for.
        """
        self.asked.append((page, size))
        return BudgetNoticePage(items=[], page=page, size=size, total=0)
