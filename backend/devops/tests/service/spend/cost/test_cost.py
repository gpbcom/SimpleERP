from __future__ import annotations

from decimal import Decimal

import pytest

from erp_devops.service.spend.cost import CostService
from erp_devops.service.spend.exceptions.cost_errors import SECostRequestUnknownError
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.ids.record_id import RecordId
from tests.service.spend.cost.helpers import a_costed_run


class TestCostService:
    async def test_the_costs_of_one_run_carry_its_request_kind_cost_and_turns(
        self, cost_service: CostService, runs_repository: DevOpsAgentRepository
    ) -> None:
        await runs_repository.create(a_costed_run("run-1", 313, "triage-and-fix", "12.50", turns=7))

        cost = await cost_service.run_cost(RecordId(value="run-1"))

        assert (str(cost.run_id), cost.request_id, cost.kind, cost.cost_eur, cost.turns) == (
            "run-1",
            313,
            "triage-and-fix",
            Decimal("12.50"),
            7,
        )

    async def test_a_request_of_214_euros_is_split_per_kind_with_no_rounding_loss(
        self, cost_service: CostService, runs_repository: DevOpsAgentRepository
    ) -> None:
        for run_id, workflow, amount in [
            ("run-1", "triage", "10.10"),
            ("run-2", "triage", "20.20"),
            ("run-3", "build", "100.35"),
            ("run-4", "build", "50.10"),
            ("run-5", "review", "33.25"),
        ]:
            await runs_repository.create(a_costed_run(run_id, 313, workflow, amount))

        costs = await cost_service.request_costs(313)

        assert costs.request_id == 313
        assert costs.total_eur == Decimal("214.00")
        assert {line.kind: line.cost_eur for line in costs.kinds} == {
            "triage": Decimal("30.30"),
            "build": Decimal("150.45"),
            "review": Decimal("33.25"),
        }
        assert {line.kind: line.run_count for line in costs.kinds} == {"triage": 2, "build": 2, "review": 1}
        assert sum((line.cost_eur for line in costs.kinds), Decimal("0")) == costs.total_eur
        assert len(costs.runs) == 5

    async def test_many_small_amounts_add_up_exactly(
        self, cost_service: CostService, runs_repository: DevOpsAgentRepository
    ) -> None:
        for index in range(30):
            await runs_repository.create(a_costed_run(f"run-{index}", 7, "triage", "0.10"))

        costs = await cost_service.request_costs(7)

        assert costs.total_eur == Decimal("3.00")

    async def test_only_the_runs_of_the_asked_request_are_counted(
        self, cost_service: CostService, runs_repository: DevOpsAgentRepository
    ) -> None:
        await runs_repository.create(a_costed_run("run-1", 1, "triage", "5.00"))
        await runs_repository.create(a_costed_run("run-2", 2, "triage", "7.00"))

        costs = await cost_service.request_costs(2)

        assert costs.total_eur == Decimal("7.00")

    async def test_a_request_with_no_run_costs_nothing_and_has_no_lines(self, cost_service: CostService) -> None:
        costs = await cost_service.request_costs(99)

        assert costs.total_eur == Decimal("0.00")
        assert costs.kinds == []
        assert costs.runs == []

    @pytest.mark.parametrize("request_id", [0, -1])
    async def test_an_unknown_request_is_refused_with_the_service_error(
        self, cost_service: CostService, request_id: int
    ) -> None:
        with pytest.raises(SECostRequestUnknownError):
            await cost_service.request_costs(request_id)
