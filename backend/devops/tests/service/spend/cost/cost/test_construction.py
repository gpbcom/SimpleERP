from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

from erp_devops.service.spend.cost import CostService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.configuration.platform.store_config.store_config import StoreConfig
from erp_models.records.agent.devops_agent_run.devops_agent_run import DevOpsAgentRun
from erp_models.records.spend.run_cost.run_cost import RunCost


class TestCostConstruction:
    async def test_the_runs_are_read_from_the_runs_file_of_the_store(self, tmp_path: Path) -> None:
        store = StoreConfig(
            runs_path=str(tmp_path / "runs.jsonl"),
            rights_path=str(tmp_path / "rights.jsonl"),
            audit_path=str(tmp_path / "audit.jsonl"),
        )
        await DevOpsAgentRepository(Path(store.runs_path), Path(store.rights_path)).create(
            DevOpsAgentRun(
                run_id="run-1",
                repository="acme/erp",
                request=313,
                workflow="triage-and-fix",
                started_at=datetime(2026, 12, 1, 9, 0, tzinfo=UTC),
                ended_at=datetime(2026, 12, 1, 9, 12, tzinfo=UTC),
                turns=18,
                input_tokens=120000,
                output_tokens=9500,
                cost_usd=Decimal("40.00"),
            )
        )

        cost = await CostService(store).run_cost("run-1")

        assert isinstance(cost, RunCost)
        assert cost.run_id == "run-1"
        assert cost.request == 313
