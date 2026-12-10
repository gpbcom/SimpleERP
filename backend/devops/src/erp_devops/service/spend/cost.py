from __future__ import annotations

# Standard library imports
from decimal import ROUND_HALF_UP, Decimal
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_devops.service.bases.base import BaseService
from erp_devops.service.spend.exceptions.cost_errors import SECostRequestUnknownError, SECostRunUnknownError
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.base.no_payload import NoPayload
from erp_models.configuration.platform.store import StoreConfig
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
        store (StoreConfig): Where the runs and the rights are stored.
        devops_agent_repository (DevOpsAgentRepository): Where the runs are read.
        logger (Logger): Logger instance.

    Notes:
        - The commands are ``run_cost`` and ``request_costs``.
        - ``get`` gives the cost of a run and ``list`` one page of requests with their costs, asked with
          ``(page, size)``: its signature overrides the base one with ``# type: ignore[override]``. ``create``,
          ``update`` and ``delete`` raise ``SEOperationNotSupportedError``, since a cost is computed from the runs.
        - Every amount is a ``Decimal``, never a float.
        - **Each run is rounded to two decimals once, and every total is the sum of the rounded runs**, so that the
          total, the lines per kind and the runs of a request always agree.
        - A page is paged on the server: only the requests of the page are built in full.
        - The kind of work of a run is its workflow.
        - **No exchange rate is specified, so a dollar is counted as one euro.**
    """

    EUR_PER_USD: ClassVar[Decimal] = Decimal("1")
    PLACES: ClassVar[Decimal] = Decimal("0.01")

    def __init__(
        self,
        store: StoreConfig,
        devops_agent_repository: Optional[DevOpsAgentRepository] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Initialise the service.

        Args:
            store (StoreConfig): Where the runs and the rights are stored.
            devops_agent_repository (Optional[DevOpsAgentRepository]): Where the runs are read. By default, one on the
                runs and rights files of the store.
            logger (Optional[Logger]): Logger instance.
        """
        self.store = store
        self.devops_agent_repository = (
            devops_agent_repository
            if devops_agent_repository
            else DevOpsAgentRepository(Path(store.runs_path), Path(store.rights_path))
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

    def _build(self, request: int, runs: List[DevOpsAgentRun]) -> RequestCosts:
        """Build the costs of one request from its runs.

        Args:
            request (int): The request number.
            runs (List[DevOpsAgentRun]): The runs of the request, in stored order.

        Returns:
            RequestCosts: The total, the lines per kind of work, in order of first run, and the runs.
        """
        run_costs = [self._to_run_cost(run) for run in runs]
        amounts: Dict[str, Decimal] = {}
        counts: Dict[str, int] = {}
        for cost in run_costs:
            amounts[cost.kind] = amounts.get(cost.kind, Decimal("0")) + cost.cost_eur
            counts[cost.kind] = counts.get(cost.kind, 0) + 1
        kinds = [KindCost(kind=kind, cost_eur=amount, run_count=counts[kind]) for kind, amount in amounts.items()]
        total = sum((cost.cost_eur for cost in run_costs), Decimal("0.00"))
        self.logger.debug("Built the costs of request %d from %d runs.", request, len(run_costs))
        return RequestCosts(request_id=request, total_eur=total, kinds=kinds, runs=run_costs)

    def _latest(self, runs: List[DevOpsAgentRun]) -> float:
        """Give the start of the most recent run of a request.

        Args:
            runs (List[DevOpsAgentRun]): The runs of the request.

        Returns:
            float: The timestamp of the latest start.
        """
        return max(run.started_at for run in runs).timestamp()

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
        costs = self._build(request, await self.devops_agent_repository.list(request))
        self.logger.info("Costed request %d at %s EUR.", request, costs.total_eur)
        return costs

    async def list(self, query: Tuple[int, int]) -> RequestCostsPage:  # type: ignore[override]
        """Give one page of requests with their costs, the most recently run first.

        Args:
            query (Tuple[int, int]): The number of the page, from the first, and how many requests a page holds at most.

        Returns:
            RequestCostsPage: The requests of the page and how many there are in all.
        """
        self.logger.info("Start costing page %d of requests.", query[0])
        page, size = query
        by_request: Dict[int, List[DevOpsAgentRun]] = {}
        for run in await self.devops_agent_repository.list(None):
            by_request.setdefault(run.request, []).append(run)
        latest = {request: self._latest(runs) for request, runs in by_request.items()}
        ordered = sorted(by_request, key=latest.__getitem__, reverse=True)
        start = (page - 1) * size
        items = [self._build(request, by_request[request]) for request in ordered[start : start + size]]
        self.logger.info("Costed page %d of %d requests, %d in all.", page, len(items), len(ordered))
        return RequestCostsPage(items=items, page=page, size=size, total=len(ordered))
