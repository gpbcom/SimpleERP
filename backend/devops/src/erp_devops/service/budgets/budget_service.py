from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from decimal import ROUND_HALF_UP, Decimal
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_devops.models.audit.enums import ActorRole
from erp_devops.models.budgets.budget_notice import BudgetNotice
from erp_devops.models.budgets.budget_status import BudgetStatus
from erp_devops.models.budgets.enums import BudgetNoticeKind, BudgetState
from erp_devops.models.budgets.request_budget import RequestBudget
from erp_devops.models.config.budgets.budgets_config import BudgetsConfig
from erp_devops.service.budgets.exceptions import SEBudgetRequestUnknownError
from erp_devops.service.costs.cost_service import CostService
from erp_devops.service.costs.exceptions import SECostRequestUnknownError
from erp_devops.storage.budgets.budget_notice_repository import BudgetNoticeRepository
from erp_devops.storage.budgets.request_budget_repository import RequestBudgetRepository


class BudgetService:
    """Set the budget of a request, give where it stands, and warn the maintainers (D398, UC-F25-18).

    Attributes:
        FULL_PCT (int): The share at which the budget is reached, in percent.
        SHARE_PLACES (Decimal): The quantum of a share, two decimals.
        NOTICES_LIMIT (int): The most notices read at once.
        budgets (RequestBudgetRepository): Where the versions of the budgets are kept.
        notices_repository (BudgetNoticeRepository): Where the notices are kept.
        costs (CostService): Where the spend of a request is read.
        config (BudgetsConfig): The warning thresholds.
        logger (Logger): Logger instance.

    Notes:
        - Setting a budget appends a version, so every change is kept with who set it.
        - **A notice is stored once per request, kind and threshold**, so evaluating again raises nothing new.
        - A request without a budget is always within it.
    """

    FULL_PCT: ClassVar[int] = 100
    SHARE_PLACES: ClassVar[Decimal] = Decimal("0.01")
    NOTICES_LIMIT: ClassVar[int] = 1_000_000

    def __init__(
        self,
        budgets: RequestBudgetRepository,
        notices: BudgetNoticeRepository,
        costs: CostService,
        config: BudgetsConfig,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            budgets (RequestBudgetRepository): Where the versions of the budgets are kept.
            notices (BudgetNoticeRepository): Where the notices are kept.
            costs (CostService): Where the spend of a request is read.
            config (BudgetsConfig): The warning thresholds.
            logger (Optional[Logger]): Logger instance.
        """
        self.budgets = budgets
        self.notices_repository = notices
        self.costs = costs
        self.config = config
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _status_of(self, request: int, budget: Optional[RequestBudget], spent: Decimal) -> BudgetStatus:
        """Build the status of a request from its budget and its spend.

        Args:
            request (int): The request number.
            budget (Optional[RequestBudget]): The budget in force, if any.
            spent (Decimal): What the request has cost, in euros.

        Returns:
            BudgetStatus: The state, the share and the thresholds reached.
        """
        if budget is None:
            self.logger.debug("Request %d has no budget.", request)
            return BudgetStatus(request=request, spent_eur=spent)
        share = (spent * self.FULL_PCT / budget.amount_eur).quantize(self.SHARE_PLACES, rounding=ROUND_HALF_UP)
        reached = [threshold for threshold in self.config.warning_thresholds_pct if share >= threshold]
        state = BudgetState.WITHIN
        if share >= self.FULL_PCT:
            state = BudgetState.REACHED
        elif reached:
            state = BudgetState.WARNED
        self.logger.debug("Request %d stands at %s%% of its budget.", request, share)
        return BudgetStatus(
            request=request,
            amount_eur=budget.amount_eur,
            spent_eur=spent,
            share_pct=share,
            state=state,
            thresholds_reached=reached,
        )

    async def _notify(self, status: BudgetStatus, amount: Decimal, kind: BudgetNoticeKind, threshold: int) -> None:
        """Raise one notice for the maintainers, once.

        Args:
            status (BudgetStatus): Where the request stands.
            amount (Decimal): The budget, in euros.
            kind (BudgetNoticeKind): A warning or a budget reached.
            threshold (int): The threshold crossed, in percent.
        """
        notice = BudgetNotice(
            request=status.request,
            notice_kind=kind,
            threshold_pct=threshold,
            spent_eur=status.spent_eur,
            amount_eur=amount,
            raised_at=datetime.now(UTC),
        )
        if await self.notices_repository.add(notice):
            self.logger.warning(
                "Notified the maintainers: request %d, %s at %d%%, %s of %s EUR.",
                status.request,
                kind.value,
                threshold,
                status.spent_eur,
                amount,
            )

    ############################
    # Publicly Exposed Methods #
    ############################

    async def set_budget(self, request: int, amount_eur: Decimal, actor: ActorRole) -> RequestBudget:
        """Set the budget of a request, as a new version.

        Args:
            request (int): The request number.
            amount_eur (Decimal): The budget, in euros.
            actor (ActorRole): The role of the person who sets it.

        Returns:
            RequestBudget: The version kept.

        Raises:
            SERequestBudgetInvalidAmountEur: If the amount is not a valid budget.
        """
        budget = RequestBudget(request=request, amount_eur=amount_eur, set_by=actor.value, set_at=datetime.now(UTC))
        saved = await self.budgets.save(budget)
        self.logger.info("Set the budget of request %d to %s EUR as %s.", request, saved.amount_eur, actor.value)
        return saved

    async def history(self, request: int) -> List[RequestBudget]:
        """List every version of the budget of a request, oldest first.

        Args:
            request (int): The request number.

        Returns:
            List[RequestBudget]: The versions, empty when none was set.
        """
        return await self.budgets.history(request)

    async def notices(self, request: int) -> List[BudgetNotice]:
        """List the notices raised on a request, oldest first.

        Args:
            request (int): The request number.

        Returns:
            List[BudgetNotice]: The notices of the request.
        """
        newest = await self.notices_repository.newest(0, self.NOTICES_LIMIT)
        found = [notice for notice in reversed(newest) if notice.request == request]
        self.logger.debug("Found %d notices for request %d.", len(found), request)
        return found

    async def status(self, request: int) -> BudgetStatus:
        """Give where a request stands against its budget.

        Args:
            request (int): The request number.

        Returns:
            BudgetStatus: The budget, the spend, the share and the state.

        Raises:
            SEBudgetRequestUnknownError: If ``request`` is not a request number.
        """
        try:
            costs = await self.costs.request_costs(request)
        except SECostRequestUnknownError as error:
            self.logger.error("Request %d is not a request number.", request)
            raise SEBudgetRequestUnknownError(
                f"Unknown request: {request!r}. "  # noqa: E501
                f"Must be an integer of {RequestBudget.REQUEST_MIN} or more."
            ) from error
        budget = await self.budgets.latest(request)
        status = self._status_of(request, budget, costs.total_eur)
        self.logger.info("Request %d is %s.", request, status.state.value)
        return status

    async def evaluate(self, request: int) -> BudgetStatus:
        """Give the status of a request and raise the notices it has earned, once each.

        Args:
            request (int): The request number.

        Returns:
            BudgetStatus: The status evaluated.

        Raises:
            SEBudgetRequestUnknownError: If ``request`` is not a request number.
        """
        status = await self.status(request)
        if status.amount_eur is None:
            return status
        for threshold in status.thresholds_reached:
            await self._notify(status, status.amount_eur, BudgetNoticeKind.WARNING, threshold)
        if status.state == BudgetState.REACHED:
            await self._notify(status, status.amount_eur, BudgetNoticeKind.REACHED, self.FULL_PCT)
        return status
