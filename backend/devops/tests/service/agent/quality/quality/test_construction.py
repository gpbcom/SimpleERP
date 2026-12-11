from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal

from erp_devops.service.agent.quality import QualityService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_models.configuration.agent.quality import QualityConfig
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun


class TestQualityConstruction:
    """The tests of how the quality service is built."""

    async def test_the_runs_are_read_from_the_database_given(self, database: Database) -> None:
        """Check that a service built from a database alone reports the run stored in that database.

        Args:
            database (Database): The open database of the test.
        """
        await DevOpsAgentRepository(database).create(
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

        report = await QualityService(QualityConfig(), database).report(
            datetime(2026, 12, 1, tzinfo=UTC), datetime(2026, 12, 2, tzinfo=UTC)
        )

        assert sum(kind.run_count for kind in report.per_kind) == 1
