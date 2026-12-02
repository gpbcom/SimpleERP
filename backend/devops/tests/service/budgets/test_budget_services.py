from __future__ import annotations

from pathlib import Path

from erp_devops.models.config.budgets.budgets_config import BudgetsConfig
from erp_devops.models.config.budgets.quality_config import QualityConfig
from erp_devops.models.store.store_config import StoreConfig
from erp_devops.service.budgets.admission_service import AdmissionService
from erp_devops.service.budgets.budget_service import BudgetService
from erp_devops.service.budgets.budget_services import BudgetServices
from erp_devops.service.costs.cost_service import CostService
from erp_devops.service.quality.quality_service import QualityService


class TestBudgetServices:
    def build(self, tmp_path: Path) -> BudgetServices:
        store = StoreConfig(runs_path=str(tmp_path / "runs" / "runs.jsonl"))
        return BudgetServices(store, BudgetsConfig(), QualityConfig())

    def test_the_four_services_are_built(self, tmp_path: Path) -> None:
        services = self.build(tmp_path)
        assert isinstance(services.cost_service, CostService)
        assert isinstance(services.budget_service, BudgetService)
        assert isinstance(services.admission_service, AdmissionService)
        assert isinstance(services.quality_service, QualityService)

    def test_the_services_share_one_runs_repository(self, tmp_path: Path) -> None:
        services = self.build(tmp_path)
        assert services.cost_service.runs is services.runs
        assert services.quality_service.runs is services.runs

    def test_the_budgets_sit_beside_the_runs(self, tmp_path: Path) -> None:
        services = self.build(tmp_path)
        assert services.budget_versions.path == tmp_path / "runs" / "budgets.jsonl"
        assert services.notices.path == tmp_path / "runs" / "budget_notices.jsonl"
