from __future__ import annotations

# Standard library imports
from datetime import UTC, datetime
from decimal import ROUND_HALF_UP, Decimal
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_devops.service.spend.cost import CostService
from erp_devops.service.spend.exceptions.budget_errors import SEBudgetRequestUnknownError
from erp_devops.service.spend.exceptions.cost_errors import SECostRequestUnknownError
from erp_devops.storage.bases.database import Database
from erp_devops.storage.spend.budget import BudgetRepository
from erp_devops.storage.spend.internals.enums import BudgetRecord
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.spend.budgets import BudgetsConfig
from erp_models.records.platform.audit.enums import ActorRole
from erp_models.records.spend.budget.enums import BudgetNoticeKind
from erp_models.records.spend.budget.notice import BudgetNotice
from erp_models.records.spend.budget.request import RequestBudget
from erp_models.schema.responses.spend.budget.enums import AdmissionDecision, BudgetState
from erp_models.schema.responses.spend.budget.notice_page import BudgetNoticePage
from erp_models.schema.responses.spend.budget.run_admission import RunAdmission
from erp_models.schema.responses.spend.budget.status import BudgetStatus


class BudgetService(BaseService[RequestBudget, int, RequestBudget, NoPayload, int]):
    """Set the budget of a request, give where it stands, and warn the maintainers (D398, UC-F25-18).

    Attributes:
        FULL_PCT (int): The share at which the budget is reached, in percent.
        SHARE_PLACES (Decimal): The quantum of a share, two decimals.
        config (BudgetsConfig): The warning thresholds and the turn limits.
        database (Database): The database the budgets and the runs are stored in.
        budget_repository (BudgetRepository): Where the versions of the budgets are kept.
        costs (CostService): Where the spend of a request is read.
        logger (Logger): Logger instance.

    Notes:
        - The commands are ``set_budget``, ``status``, ``notices``, ``list_notices``, ``evaluate`` and ``admit``.
        - ``admit`` answers whether the next run of a request may start, from its latest budget. **It only decides
          for the next run**: a run in progress and the recorded runs are never touched.
        - ``create`` appends a version of a budget, ``get`` gives the one in force on a request and ``list`` every
          version of a request, oldest first: its signature overrides the base one with ``# type: ignore[override]``.
          ``update`` and ``delete`` raise ``SEOperationNotSupportedError``, since a change is a new version.
        - Setting a budget appends a version, so every change is kept with who set it.
        - **A notice is stored once per request, kind and threshold**, so evaluating again raises nothing new.
        - A request without a budget is always within it.
    """

    FULL_PCT: ClassVar[int] = 100
    SHARE_PLACES: ClassVar[Decimal] = Decimal("0.01")

    def __init__(
        self,
        config: BudgetsConfig,
        database: Database,
        budget_repository: Optional[BudgetRepository] = None,
        cost_service: Optional[CostService] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            config (BudgetsConfig): The warning thresholds and the turn limits.
            database (Database): The database the budgets and the runs are stored in.
            budget_repository (Optional[BudgetRepository]): Where the versions of the budgets are kept. By default,
                one on the database.
            cost_service (Optional[CostService]): Where the spend of a request is read. By default, one on the database.
            logger (Optional[Logger]): Logger instance.
        """
        self.config = config
        self.database = database
        self.logger = logger if logger else getLogger(__name__)
        self.budget_repository = budget_repository if budget_repository else BudgetRepository(database)
        self.costs = cost_service if cost_service else CostService(database)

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
            return BudgetStatus(request_id=request, spent_eur=spent)
        share = (spent * self.FULL_PCT / budget.amount_eur).quantize(self.SHARE_PLACES, rounding=ROUND_HALF_UP)
        reached = [threshold for threshold in self.config.warning_thresholds_pct if share >= threshold]
        state = BudgetState.WITHIN
        if share >= self.FULL_PCT:
            state = BudgetState.REACHED
        elif reached:
            state = BudgetState.WARNED
        self.logger.debug("Request %d stands at %s%% of its budget.", request, share)
        return BudgetStatus(
            request_id=request,
            amount_eur=budget.amount_eur,
            spent_eur=spent,
            share_pct=share,
            state=state,
            thresholds_reached=reached,
        )

    def _notice(self, status: BudgetStatus, amount: Decimal, kind: BudgetNoticeKind, threshold: int) -> BudgetNotice:
        """Build one notice for the maintainers.

        Args:
            status (BudgetStatus): Where the request stands.
            amount (Decimal): The budget, in euros.
            kind (BudgetNoticeKind): A warning or a budget reached.
            threshold (int): The threshold crossed, in percent.

        Returns:
            BudgetNotice: The notice, raised now.
        """
        return BudgetNotice(
            request=status.request_id,
            notice_kind=kind,
            threshold_pct=threshold,
            spent_eur=status.spent_eur,
            amount_eur=amount,
            raised_at=datetime.now(UTC),
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: RequestBudget) -> RequestBudget:
        """Keep a new version of the budget of a request.

        Args:
            payload (RequestBudget): The version to keep.

        Returns:
            RequestBudget: The version kept.
        """
        self.logger.info("Start creating a budget version for request %d.", payload.request)
        self.logger.debug("Keeping a budget version for request %d.", payload.request)
        return await self.budget_repository.create(payload)

    async def get(self, key: int) -> Optional[RequestBudget]:
        """Give the budget in force on a request.

        Args:
            key (int): The request number.

        Returns:
            Optional[RequestBudget]: The last version saved, or ``None`` when there is none.
        """
        self.logger.info("Start reading the budget of request %d.", key)
        self.logger.debug("Reading the budget of request %d.", key)
        return await self.budget_repository.read(key)

    async def update(self, key: int, change: NoPayload) -> RequestBudget:
        """Refuse the change of a version: a new version is appended instead.

        Args:
            key (int): The request number.
            change (NoPayload): Nothing.

        Returns:
            RequestBudget: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating the budget of request %d.", key)
        raise self._unsupported("update")

    async def delete(self, key: int) -> None:
        """Refuse the deletion of a version: the versions stay for the audit.

        Args:
            key (int): The request number.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting the budget of request %d.", key)
        raise self._unsupported("delete")

    async def list(self, query: int) -> List[RequestBudget]:  # type: ignore[override]
        """List every version of the budget of a request, oldest first.

        Args:
            query (int): The request number.

        Returns:
            List[RequestBudget]: The versions, empty when none was set.
        """
        self.logger.info("Start listing the budget versions of request %d.", query)
        return await self.budget_repository.list(query)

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
        self.logger.info("Start setting the budget of request %d as %s.", request, actor.value)
        budget = RequestBudget(request=request, amount_eur=amount_eur, set_by=actor.value, set_at=datetime.now(UTC))
        saved = await self.create(budget)
        self.logger.info("Set the budget of request %d to %s EUR as %s.", request, saved.amount_eur, actor.value)
        return saved

    async def notices(self, request: int) -> List[BudgetNotice]:
        """List the notices raised on a request, oldest first.

        Args:
            request (int): The request number.

        Returns:
            List[BudgetNotice]: The notices of the request.
        """
        self.logger.info("Start listing the notices of request %d.", request)
        found = await self.budget_repository.list(record=BudgetRecord.REQUEST_NOTICE, request=request)
        self.logger.debug("Found %d notices for request %d.", len(found), request)
        return found

    async def list_notices(self, page: int, size: int) -> BudgetNoticePage:
        """Give one page of the notices raised on every request, newest first.

        Args:
            page (int): The number of the page, from the first.
            size (int): How many notices a page holds at most.

        Returns:
            BudgetNoticePage: The notices of the page and how many there are in all.
        """
        self.logger.info("Start listing page %d of the budget notices.", page)
        items = await self.budget_repository.list(record=BudgetRecord.NOTICE, offset=(page - 1) * size, limit=size)
        total = await self.budget_repository.read(record=BudgetRecord.NOTICE_COUNT)
        self.logger.debug("Listed %d of %d notices.", len(items), total)
        return BudgetNoticePage(items=items, page=page, size=size, total=total)

    async def status(self, request: int) -> BudgetStatus:
        """Give where a request stands against its budget.

        Args:
            request (int): The request number.

        Returns:
            BudgetStatus: The budget, the spend, the share and the state.

        Raises:
            SEBudgetRequestUnknownError: If ``request`` is not a request number.
        """
        self.logger.info("Start giving the budget status of request %d.", request)
        try:
            spent = await self.costs.request_total(request)
        except SECostRequestUnknownError as error:
            self.logger.error("Request %d is not a request number.", request)
            raise SEBudgetRequestUnknownError(
                f"Unknown request: {request!r}. "  # noqa: E501
                f"Must be an integer of {RequestBudget.REQUEST_MIN} or more."
            ) from error
        budget = await self.get(request)
        status = self._status_of(request, budget, spent)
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
        self.logger.info("Start evaluating the budget of request %d.", request)
        status = await self.status(request)
        if status.amount_eur is None:
            self.logger.debug("Request %d has no budget, so no notice is raised.", request)
            return status
        earned = [
            self._notice(status, status.amount_eur, BudgetNoticeKind.WARNING, threshold)
            for threshold in status.thresholds_reached
        ]
        if status.state == BudgetState.REACHED:
            earned.append(self._notice(status, status.amount_eur, BudgetNoticeKind.REACHED, self.FULL_PCT))
        for notice in await self.budget_repository.create(earned):
            self.logger.warning(
                "Notified the maintainers: request %d, %s at %d%%, %s of %s EUR.",
                notice.request,
                notice.notice_kind.value,
                notice.threshold_pct,
                notice.spent_eur,
                notice.amount_eur,
            )
        self.logger.info("Evaluated request %d, state %s.", request, status.state.value)
        return status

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
        self.logger.info("Start admitting the next %s run of request %d.", kind, request)
        status = await self.status(request)
        match status.state:
            case BudgetState.REACHED:
                self.logger.info("Admission of request %d: stopped, its budget is reached.", request)
                decision = AdmissionDecision.STOPPED
                self.logger.warning("Stopped the next %s run of request %d: its budget is reached.", kind, request)
            case BudgetState.WARNED | BudgetState.WITHIN:
                self.logger.info("Admission of request %d: allowed, its budget is within or warned.", request)
                decision = AdmissionDecision.ALLOWED
                self.logger.info("Allowed the next %s run of request %d.", kind, request)
        return RunAdmission(
            request_id=request, kind=kind, decision=decision, turn_limit=self._turn_limit(kind), status=status
        )
