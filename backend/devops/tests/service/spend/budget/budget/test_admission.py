from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

import pytest

from erp_devops.service.spend.budget import BudgetService
from erp_devops.service.spend.cost import CostService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.spend.budget import BudgetRepository
from erp_models.configuration.platform.store_config.store_config import StoreConfig
from erp_models.configuration.spend.budgets_config.budgets_config import BudgetsConfig
from erp_models.records.agent.devops_agent_run.devops_agent_run import DevOpsAgentRun
from erp_models.records.platform.audit_entry.enums import ActorRole
from erp_models.schema.responses.spend.run_admission.enums import AdmissionDecision
from erp_models.schema.responses.spend.run_admission.run_admission import RunAdmission

REQUEST = 313
WORKFLOW = "triage-and-fix"


def a_run(run_id: str, cost: str) -> DevOpsAgentRun:
    return DevOpsAgentRun(
        run_id=run_id,
        repository="acme/erp",
        request=REQUEST,
        workflow=WORKFLOW,
        started_at=datetime(2026, 12, 1, 9, 0, tzinfo=UTC),
        ended_at=datetime(2026, 12, 1, 9, 12, tzinfo=UTC),
        turns=18,
        input_tokens=120000,
        output_tokens=9500,
        cost_usd=Decimal(cost),
    )


class TestBudgetAdmission:
    @pytest.fixture
    def store(self, tmp_path: Path) -> StoreConfig:
        return StoreConfig(runs_path=str(tmp_path / "runs" / "runs.jsonl"))

    @pytest.fixture
    def service(self, store: StoreConfig) -> BudgetService:
        return BudgetService(BudgetsConfig(), store)

    @pytest.fixture
    def runs(self, store: StoreConfig) -> DevOpsAgentRepository:
        return DevOpsAgentRepository(Path(store.runs_path), Path(store.rights_path))

    async def test_the_budgets_are_built_beside_the_runs_file(self, service: BudgetService, tmp_path: Path) -> None:
        await service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        repository = BudgetRepository(tmp_path / "runs" / "budgets.jsonl", tmp_path / "runs" / "budget_notices.jsonl")
        saved = await repository.read(REQUEST)

        assert saved is not None
        assert saved.amount_eur == Decimal("100.00")

    async def test_the_cost_service_is_built_on_the_runs_of_the_store(
        self, store: StoreConfig, runs: DevOpsAgentRepository
    ) -> None:
        await runs.create(a_run("run-1", "100.00"))
        service = BudgetService(BudgetsConfig(), store)
        await service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        assert (await service.admit(REQUEST, WORKFLOW)).decision == AdmissionDecision.STOPPED

    async def test_a_given_cost_service_is_used(self, store: StoreConfig, runs: DevOpsAgentRepository) -> None:
        await runs.create(a_run("run-1", "100.00"))
        service = BudgetService(BudgetsConfig(), store, cost_service=CostService(store, runs))
        await service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        assert (await service.admit(REQUEST, WORKFLOW)).decision == AdmissionDecision.STOPPED

    async def test_a_request_within_its_budget_is_allowed(
        self, service: BudgetService, runs: DevOpsAgentRepository
    ) -> None:
        await runs.create(a_run("run-1", "40.00"))
        await service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        admission = await service.admit(REQUEST, WORKFLOW)

        assert isinstance(admission, RunAdmission)
        assert admission.decision == AdmissionDecision.ALLOWED
        assert admission.request == REQUEST
        assert admission.work_kind == WORKFLOW

    async def test_a_request_without_a_budget_is_allowed(self, service: BudgetService) -> None:
        admission = await service.admit(REQUEST, WORKFLOW)

        assert admission.decision == AdmissionDecision.ALLOWED
        assert admission.status.amount_eur is None

    @pytest.mark.parametrize("cost", ["100.00", "100.01", "250.00"])
    async def test_a_request_at_or_over_its_budget_is_stopped(
        self, service: BudgetService, runs: DevOpsAgentRepository, cost: str
    ) -> None:
        await runs.create(a_run("run-1", cost))
        await service.set_budget(REQUEST, Decimal("100.00"), ActorRole.MAINTAINER)

        assert (await service.admit(REQUEST, WORKFLOW)).decision == AdmissionDecision.STOPPED

    async def test_the_admission_carries_the_turn_limit_of_the_kind(self, store: StoreConfig) -> None:
        service = BudgetService(BudgetsConfig(turn_limits={WORKFLOW: 30}, default_turn_limit=50), store)

        assert (await service.admit(REQUEST, WORKFLOW)).turn_limit == 30
        assert (await service.admit(REQUEST, "review")).turn_limit == 50
