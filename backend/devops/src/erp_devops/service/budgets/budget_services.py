from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import Optional

# First-party imports
from erp_devops.models.config.budgets.budgets_config import BudgetsConfig
from erp_devops.models.config.budgets.quality_config import QualityConfig
from erp_devops.models.store.store_config import StoreConfig
from erp_devops.service.budgets.admission_service import AdmissionService
from erp_devops.service.budgets.budget_service import BudgetService
from erp_devops.service.costs.cost_service import CostService
from erp_devops.service.quality.quality_service import QualityService
from erp_devops.storage.agent_run.agent_run_repository import AgentRunRepository
from erp_devops.storage.budgets.budget_notice_repository import BudgetNoticeRepository
from erp_devops.storage.budgets.request_budget_repository import RequestBudgetRepository


class BudgetServices:
    """Assemble the services of the costs, budgets and quality, so that the api layer never imports storage (D398).

    Attributes:
        store (StoreConfig): Where the runs are stored.
        budgets (BudgetsConfig): The thresholds and the turn limits.
        quality (QualityConfig): The quality configuration.
        runs (AgentRunRepository): Where the runs are read.
        budget_versions (RequestBudgetRepository): Where the versions of the budgets are kept.
        notices (BudgetNoticeRepository): Where the notices to the maintainers are kept.
        cost_service (CostService): The cost totals.
        budget_service (BudgetService): The budgets and their notices.
        admission_service (AdmissionService): The admission of the next run of a request.
        quality_service (QualityService): The quality figures of the runs.
        logger (Logger): Logger instance.

    Notes:
        - The budget and notice files sit beside the runs file, in its folder.
    """

    def __init__(
        self,
        store: StoreConfig,
        budgets: BudgetsConfig,
        quality: QualityConfig,
        logger: Optional[Logger] = None,
    ) -> None:
        """Build the repositories and the services over them.

        Args:
            store (StoreConfig): The store configuration.
            budgets (BudgetsConfig): The budgets configuration.
            quality (QualityConfig): The quality configuration.
            logger (Optional[Logger]): Logger instance.
        """
        self.store = store
        self.budgets = budgets
        self.quality = quality
        self.logger = logger if logger else getLogger(__name__)
        folder = Path(store.runs_path).parent
        self.runs = AgentRunRepository(Path(store.runs_path))
        self.budget_versions = RequestBudgetRepository(folder / "budgets.jsonl")
        self.notices = BudgetNoticeRepository(folder / "budget_notices.jsonl")
        self.cost_service = CostService(self.runs)
        self.budget_service = BudgetService(self.budget_versions, self.notices, self.cost_service, budgets)
        self.admission_service = AdmissionService(self.budget_service, budgets)
        self.quality_service = QualityService(self.runs, quality)
        self.logger.debug("Assembled the services of the budgets in %s.", folder)
