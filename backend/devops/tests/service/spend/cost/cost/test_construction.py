from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal

from erp_devops.service.spend.cost import CostService
from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.bases.database import Database
from erp_models.ids.record_id import RecordId
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.spend.cost.run import RunCost


class TestCostConstruction:
    """The tests of how the cost service is built."""

    async def test_the_runs_are_read_from_the_database_given(self, database: Database) -> None:
        """Check that a cost service built on a database reads the cost of a run stored in that database.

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

        cost = await CostService(database).run_cost(RecordId(value="run-1"))

        assert isinstance(cost, RunCost)
        assert cost.run_id == RecordId(value="run-1")
        assert str(cost.run_id) == "run-1"
        assert cost.request_id == 313
