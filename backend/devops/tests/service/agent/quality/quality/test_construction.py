from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

from erp_devops.service.agent.quality import QualityService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_models.configuration.agent.quality import QualityConfig
from erp_models.configuration.platform.store import StoreConfig
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun


class TestQualityConstruction:
    async def test_the_runs_are_read_from_the_runs_file_of_the_store(self, tmp_path: Path) -> None:
        store = StoreConfig(
            runs_path=str(tmp_path / "runs.jsonl"),
            rights_path=str(tmp_path / "rights.jsonl"),
            audit_path=str(tmp_path / "audit.jsonl"),
        )
        await DevOpsAgentRepository(Path(store.runs_path), Path(store.rights_path)).create(
            DevOpsAgentRun(
                run_id=RecordId(value="run-1"),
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

        report = await QualityService(QualityConfig(), store).report(
            datetime(2026, 12, 1, tzinfo=UTC), datetime(2026, 12, 2, tzinfo=UTC)
        )

        assert sum(kind.run_count for kind in report.per_kind) == 1
