from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Optional

# First-party imports
from erp_devops.models.budgets.enums import AdmissionDecision, BudgetState
from erp_devops.models.budgets.run_admission import RunAdmission
from erp_devops.models.config.budgets.budgets_config import BudgetsConfig
from erp_devops.service.budgets.budget_service import BudgetService


class AdmissionService:
    """Admit or stop the next agent run of a request against its budget (D398, BR-F25-30).

    Attributes:
        budgets (BudgetService): Where the status of a request is read.
        config (BudgetsConfig): The turn limits.
        logger (Logger): Logger instance.

    Notes:
        - **It only decides for the next run**: a run in progress and the recorded runs are never touched.
        - Raising the budget allows the request again, since the decision is read from the latest budget.
    """

    def __init__(self, budgets: BudgetService, config: BudgetsConfig, logger: Optional[Logger] = None) -> None:
        """Initialise the service.

        Args:
            budgets (BudgetService): Where the status of a request is read.
            config (BudgetsConfig): The turn limits.
            logger (Optional[Logger]): Logger instance.
        """
        self.budgets = budgets
        self.config = config
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _turn_limit(self, kind: str) -> Optional[int]:
        """Give the turn limit of a kind of run.

        Args:
            kind (str): The kind of work.

        Returns:
            Optional[int]: The limit of the kind, else the default, else ``None``.
        """
        return self.config.turn_limits.get(kind, self.config.default_turn_limit)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def admit(self, request: int, kind: str) -> RunAdmission:
        """Decide whether the next run of a request may start.

        Args:
            request (int): The request number.
            kind (str): The kind of work the run would do.

        Returns:
            RunAdmission: The decision, the turn limit of the kind and the status.

        Raises:
            SEBudgetRequestUnknownError: If ``request`` is not a request number.
        """
        status = await self.budgets.status(request)
        match status.state:
            case BudgetState.REACHED:
                decision = AdmissionDecision.STOPPED
                self.logger.warning("Stopped the next %s run of request %d: its budget is reached.", kind, request)
            case BudgetState.WARNED | BudgetState.WITHIN:
                decision = AdmissionDecision.ALLOWED
                self.logger.info("Allowed the next %s run of request %d.", kind, request)
        return RunAdmission(
            request=request, work_kind=kind, decision=decision, turn_limit=self._turn_limit(kind), status=status
        )
