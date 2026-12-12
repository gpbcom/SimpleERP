from __future__ import annotations

# Standard library imports
from decimal import ROUND_HALF_UP, Decimal
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_devops.service.spend.exceptions.cost_errors import SECostRequestUnknownError, SECostRunUnknownError
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.bases.database import Database
from erp_models.base.no_payload import NoPayload
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.spend.cost.run import RunCost
from erp_models.schema.responses.spend.cost.kind import KindCost
from erp_models.schema.responses.spend.cost.page import RequestCostsPage
from erp_models.schema.responses.spend.cost.request import RequestCosts


class CostService(BaseService[RunCost, RecordId, NoPayload, NoPayload, Tuple[int, int]]):
    """Give what the agents' runs cost, per run, per request and per kind of work (UC-F25-18, BR-F25-11).

    Attributes:
        EUR_PER_USD (Decimal): The euros one US dollar is worth.
        PLACES (Decimal): The quantum of a cost, two decimals.
        database (Database): The database the runs are stored in.
        devops_agent_repository (DevOpsAgentRepository): Where the runs are read.
        logger (Logger): Logger instance.

    Notes:
        - The commands are ``run_cost``, ``request_costs`` and ``request_total``.
        - ``get`` gives the cost of a run and ``list`` one page of requests with their costs, asked with
          ``(page, size)``: its signature overrides the base one with ``# type: ignore[override]``. ``create``,
          ``update`` and ``delete`` raise ``SEOperationNotSupportedError``, since a cost is computed from the runs.
        - Every amount is a ``Decimal``, never a float.
        - **Each run is rounded to two decimals once, and every total is the sum of the rounded runs**, so that the
          total, the lines per kind and the runs of a request always agree.
        - A page is paged in the database: only the requests of the page are read, and their costs are rounded and
          summed there.
        - The kind of work of a run is its workflow.
        - **No exchange rate is specified, so a dollar is counted as one euro.**
    """

    EUR_PER_USD: ClassVar[Decimal] = Decimal("1")
    PLACES: ClassVar[Decimal] = Decimal("0.01")

    def __init__(
        self,
        database: Database,
        devops_agent_repository: Optional[DevOpsAgentRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            database (Database): The database the runs are stored in.
            devops_agent_repository (Optional[DevOpsAgentRepository]): Where the runs are read. By default, one on
                the database.
            logger (Optional[Logger]): Logger instance.
        """
        self.database = database
        self.devops_agent_repository = (
            devops_agent_repository if devops_agent_repository else DevOpsAgentRepository(database)
        )
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _to_run_cost(self, run: DevOpsAgentRun) -> RunCost:
        """Convert one run to its cost.

        Args:
            run (DevOpsAgentRun): The run.

        Returns:
            RunCost: Its request, kind of work, cost in euros and turns.
        """
        cost_eur = (run.cost_usd * self.EUR_PER_USD).quantize(self.PLACES, rounding=ROUND_HALF_UP)
        self.logger.debug("Converted run %s to its cost in euros.", run.run_id)
        return RunCost(run_id=run.run_id, request_id=run.request, kind=run.workflow, cost_eur=cost_eur, turns=run.turns)

    def _build(self, request: int, run_costs: List[RunCost]) -> RequestCosts:
        """Build the costs of one request from the cost of its runs.

        Args:
            request (int): The request number.
            run_costs (List[RunCost]): The costs of the runs of the request, in stored order.

        Returns:
            RequestCosts: The total, the lines per kind of work, in order of first run, and the runs.
        """
        amounts: Dict[str, Decimal] = {}
        counts: Dict[str, int] = {}
        for cost in run_costs:
            amounts[cost.kind] = amounts.get(cost.kind, Decimal("0")) + cost.cost_eur
            counts[cost.kind] = counts.get(cost.kind, 0) + 1
        kinds = [KindCost(kind=kind, cost_eur=amount, run_count=counts[kind]) for kind, amount in amounts.items()]
        total = sum((cost.cost_eur for cost in run_costs), Decimal("0.00"))
        self.logger.debug("Built the costs of request %d from %d runs.", request, len(run_costs))
        return RequestCosts(request_id=request, total_eur=total, kinds=kinds, runs=run_costs)

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: NoPayload) -> RunCost:
        """Refuse the creation of a cost: it is computed from the runs.

        Args:
            payload (NoPayload): Nothing.

        Returns:
            RunCost: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start creating a cost.")
        raise self._unsupported("create")

    async def get(self, key: RecordId) -> Optional[RunCost]:
        """Give the cost of one run.

        Args:
            key (RecordId): The run identifier.

        Returns:
            Optional[RunCost]: Its request, kind of work, cost in euros and turns, or ``None`` when there is no run.
        """
        self.logger.info("Start reading the cost of agent run %s.", key)
        run = await self.devops_agent_repository.read(key)
        if run is None:
            self.logger.debug("Agent run %s is unknown.", key)
            return None
        return self._to_run_cost(run)

    async def update(self, key: RecordId, change: NoPayload) -> RunCost:
        """Refuse the change of a cost: it is computed from the runs.

        Args:
            key (RecordId): The run identifier.
            change (NoPayload): Nothing.

        Returns:
            RunCost: Never returned, the operation always raises.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start updating the cost of agent run %s.", key)
        raise self._unsupported("update")

    async def delete(self, key: RecordId) -> None:
        """Refuse the deletion of a cost: it is computed from the runs.

        Args:
            key (RecordId): The run identifier.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start deleting the cost of agent run %s.", key)
        raise self._unsupported("delete")

    async def run_cost(self, run_id: RecordId) -> RunCost:
        """Give the cost of one run.

        Args:
            run_id (RecordId): The run identifier.

        Returns:
            RunCost: Its request, kind of work, cost in euros and turns.

        Raises:
            SECostRunUnknownError: If no run has this identifier.
        """
        self.logger.info("Start costing agent run %s.", run_id)
        cost = await self.get(run_id)
        if cost is None:
            self.logger.error("Agent run %s is unknown.", run_id)
            raise SECostRunUnknownError(f"Agent run {run_id!r} is unknown.")
        self.logger.info("Costed agent run %s.", run_id)
        return cost

    async def request_costs(self, request: int) -> RequestCosts:
        """Give the cost of one request, in total and per kind of work.

        Args:
            request (int): The request number.

        Returns:
            RequestCosts: The costs, at zero with no line when the request has no run.

        Raises:
            SECostRequestUnknownError: If ``request`` is not a request number.
        """
        self.logger.info("Start costing request %d.", request)
        if request < RequestCosts.REQUEST_ID_MIN:
            self.logger.error("Request %d is not a request number.", request)
            raise SECostRequestUnknownError(
                f"Unknown request: {request!r}. "  # noqa: E501
                f"Must be an integer of {RequestCosts.REQUEST_ID_MIN} or more."
            )
        run_costs = await self.devops_agent_repository.list(
            record=AgentRecord.COST, requests=[request], eur_per_usd=self.EUR_PER_USD
        )
        costs = self._build(request, run_costs)
        self.logger.info("Costed request %d at %s EUR.", request, costs.total_eur)
        return costs

    async def request_total(self, request: int) -> Decimal:
        """Give what a request has cost in all, summed in the database.

        Args:
            request (int): The request number.

        Returns:
            Decimal: The sum of its runs, each rounded to two decimals, ``0.00`` when it has no run.

        Raises:
            SECostRequestUnknownError: If ``request`` is not a request number.
        """
        self.logger.info("Start totalling the cost of request %d.", request)
        if request < RequestCosts.REQUEST_ID_MIN:
            self.logger.error("Request %d is not a request number.", request)
            raise SECostRequestUnknownError(
                f"Unknown request: {request!r}. "  # noqa: E501
                f"Must be an integer of {RequestCosts.REQUEST_ID_MIN} or more."
            )
        total = await self.devops_agent_repository.read(
            record=AgentRecord.COST_TOTAL, request=request, eur_per_usd=self.EUR_PER_USD
        )
        self.logger.info("Totalled request %d at %s EUR.", request, total)
        return total

    async def list(self, query: Tuple[int, int]) -> RequestCostsPage:  # type: ignore[override]
        """Give one page of requests with their costs, the most recently run first.

        Args:
            query (Tuple[int, int]): The number of the page, from the first, and how many requests a page holds at most.

        Returns:
            RequestCostsPage: The requests of the page and how many there are in all.
        """
        self.logger.info("Start costing page %d of requests.", query[0])
        page, size = query
        requests = await self.devops_agent_repository.list(
            record=AgentRecord.REQUEST_NUMBER, offset=(page - 1) * size, limit=size
        )
        total = await self.devops_agent_repository.read(record=AgentRecord.REQUEST_COUNT)
        by_request: Dict[int, List[RunCost]] = {request: [] for request in requests}
        for cost in await self.devops_agent_repository.list(
            record=AgentRecord.COST, requests=requests, eur_per_usd=self.EUR_PER_USD
        ):
            by_request[cost.request_id].append(cost)
        items = [self._build(request, by_request[request]) for request in requests]
        self.logger.info("Costed page %d of %d requests, %d in all.", page, len(items), total)
        return RequestCostsPage(items=items, page=page, size=size, total=total)
