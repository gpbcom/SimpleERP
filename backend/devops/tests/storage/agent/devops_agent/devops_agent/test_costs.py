from __future__ import annotations

import logging
from datetime import timedelta
from decimal import Decimal
from typing import List

import pytest

from erp_devops.storage.agent.devops_agent import DevOpsAgentRepository
from erp_devops.storage.agent.internals.enums import AgentRecord
from erp_devops.storage.bases.database import Database
from erp_models.ids.record_id import RecordId
from tests.storage.agent.devops_agent.helpers import STARTED_AT, a_run


class TestDevOpsAgentRepositoryCosts:
    """The tests of the costs and the list of requests that the agent repository reads.

    Attributes:
        RATE (Decimal): The conversion rate of dollars to euros that the tests use.
    """

    RATE = Decimal("0.85")

    def ours(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        """Select the log records that the service itself wrote.

        Args:
            caplog (pytest.LogCaptureFixture): The log capture of the test.

        Returns:
            List[logging.LogRecord]: The captured records whose logger name starts with ``erp_devops``.
        """
        return [record for record in caplog.records if record.name.startswith("erp_devops")]

    async def test_the_requests_are_listed_with_the_last_run_first(self, database: Database) -> None:
        """Check that the requests are listed by the start of their last run, the latest first.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", request=1, started_at=STARTED_AT))
        await repository.create(a_run("run-2", request=2, started_at=STARTED_AT + timedelta(hours=1)))
        await repository.create(a_run("run-3", request=3, started_at=STARTED_AT + timedelta(hours=2)))

        assert await repository.list(record=AgentRecord.REQUEST_NUMBER, offset=0, limit=10) == [3, 2, 1]

    async def test_a_new_run_of_a_request_brings_it_back_first(self, database: Database) -> None:
        """Check that a later run of an older request moves that request to the head of the list.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", request=1, started_at=STARTED_AT))
        await repository.create(a_run("run-2", request=2, started_at=STARTED_AT + timedelta(hours=1)))
        await repository.create(a_run("run-3", request=1, started_at=STARTED_AT + timedelta(hours=2)))

        assert await repository.list(record=AgentRecord.REQUEST_NUMBER, offset=0, limit=10) == [1, 2]

    async def test_a_request_with_several_runs_is_listed_once(self, database: Database) -> None:
        """Check that a request that has three runs is listed one time.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        for number in range(3):
            await repository.create(a_run(f"run-{number}", request=1, started_at=STARTED_AT + timedelta(hours=number)))

        assert await repository.list(record=AgentRecord.REQUEST_NUMBER, offset=0, limit=10) == [1]

    @pytest.mark.parametrize(
        ("offset", "limit", "expected"),
        [(0, 2, [5, 4]), (2, 2, [3, 2]), (4, 2, [1]), (5, 2, []), (1, 3, [4, 3, 2])],
    )
    async def test_the_requests_are_listed_one_page_at_a_time(
        self, database: Database, offset: int, limit: int, expected: List[int]
    ) -> None:
        """Check that an offset and a limit select the matching slice of the five requests.

        Args:
            database (Database): The open database of the test.
            offset (int): The number of requests to skip.
            limit (int): The size of the page.
            expected (List[int]): The request numbers of the page.
        """
        repository = DevOpsAgentRepository(database)
        for number in range(1, 6):
            await repository.create(
                a_run(f"run-{number}", request=number, started_at=STARTED_AT + timedelta(hours=number))
            )

        assert await repository.list(record=AgentRecord.REQUEST_NUMBER, offset=offset, limit=limit) == expected

    async def test_the_requests_are_counted(self, database: Database) -> None:
        """Check that the count is zero at first, then counts each request once however many runs it has.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        assert await repository.read(record=AgentRecord.REQUEST_COUNT) == 0
        await repository.create(a_run("run-1", request=1))
        await repository.create(a_run("run-2", request=1))
        await repository.create(a_run("run-3", request=2))

        assert await repository.read(record=AgentRecord.REQUEST_COUNT) == 2

    async def test_the_costs_are_listed_in_recorded_order_for_the_requests_asked(self, database: Database) -> None:
        """Check that the costs of the request asked are listed with their kind and turns, in recorded order.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-3", request=1, workflow="triage", turns=4))
        await repository.create(a_run("run-1", request=2))
        await repository.create(a_run("run-2", request=1, workflow="build", turns=9))

        costs = await repository.list(record=AgentRecord.COST, requests=[1], eur_per_usd=self.RATE)

        assert [(cost.run_id, cost.request_id, cost.kind, cost.turns) for cost in costs] == [
            (RecordId(value="run-3"), 1, "triage", 4),
            (RecordId(value="run-2"), 1, "build", 9),
        ]

    async def test_a_cost_is_converted_then_rounded_to_two_decimals_half_up(self, database: Database) -> None:
        """Check that a cost in dollars is converted at the rate, then rounded half up to two decimals.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", request=1, cost_usd=Decimal("0.5")))
        await repository.create(a_run("run-2", request=1, cost_usd=Decimal("0.42")))

        costs = await repository.list(record=AgentRecord.COST, requests=[1], eur_per_usd=self.RATE)

        assert [cost.cost_eur for cost in costs] == [Decimal("0.43"), Decimal("0.36")]

    async def test_no_request_lists_no_cost(self, database: Database) -> None:
        """Check that an empty list of requests gives an empty list of costs.
        Args:
            database (Database): The open database of the test.
        """
        assert (
            await DevOpsAgentRepository(database).list(record=AgentRecord.COST, requests=[], eur_per_usd=self.RATE)
            == []
        )

    async def test_the_total_is_the_sum_of_the_rounded_runs(self, database: Database) -> None:
        """Check that the total adds the runs after each is rounded, so that small costs do not add up.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        for number in range(3):
            await repository.create(a_run(f"run-{number}", request=1, cost_usd=Decimal("0.004")))
            await repository.create(a_run(f"run-b{number}", request=1, cost_usd=Decimal("0.5")))

        total = await repository.read(record=AgentRecord.COST_TOTAL, request=1, eur_per_usd=Decimal("1"))

        assert total == Decimal("1.50")

    async def test_the_total_agrees_with_the_listed_runs(self, database: Database) -> None:
        """Check that the total of a request equals the sum of the costs that are listed for it.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        for number, cost in enumerate(("0.5", "0.42", "0.333", "0.007")):
            await repository.create(a_run(f"run-{number}", request=1, cost_usd=Decimal(cost)))

        costs = await repository.list(record=AgentRecord.COST, requests=[1], eur_per_usd=self.RATE)

        assert await repository.read(record=AgentRecord.COST_TOTAL, request=1, eur_per_usd=self.RATE) == sum(
            (cost.cost_eur for cost in costs), Decimal("0")
        )

    async def test_a_request_without_a_run_costs_zero(self, database: Database) -> None:
        """Check that a request with no run has a total of ``0.00``.
        Args:
            database (Database): The open database of the test.
        """
        total = await DevOpsAgentRepository(database).read(
            record=AgentRecord.COST_TOTAL, request=1, eur_per_usd=self.RATE
        )

        assert str(total) == "0.00"

    async def test_the_total_counts_the_runs_of_the_request_asked_only(self, database: Database) -> None:
        """Check that the total leaves out the runs of the other requests.
        Args:
            database (Database): The open database of the test.
        """
        repository = DevOpsAgentRepository(database)
        await repository.create(a_run("run-1", request=1, cost_usd=Decimal("1")))
        await repository.create(a_run("run-2", request=2, cost_usd=Decimal("2")))

        assert await repository.read(record=AgentRecord.COST_TOTAL, request=2, eur_per_usd=Decimal("1")) == Decimal(
            "2.00"
        )

    @pytest.mark.parametrize(
        "operation", ["list_request_numbers", "read_request_count", "list_costs", "read_cost_total"]
    )
    async def test_the_first_record_of_each_public_method_is_an_info_start_line(
        self, database: Database, caplog: pytest.LogCaptureFixture, operation: str
    ) -> None:
        """Check that the first log record of each cost method is an ``INFO`` line that starts with ``Start``.
        Args:
            database (Database): The open database of the test.
            caplog (pytest.LogCaptureFixture): The log capture of the test.
            operation (str): The name of the public method that is called.
        """
        repository = DevOpsAgentRepository(database)

        with caplog.at_level(logging.DEBUG):
            match operation:
                case "list_request_numbers":
                    await repository.list(record=AgentRecord.REQUEST_NUMBER, offset=0, limit=10)
                case "read_request_count":
                    await repository.read(record=AgentRecord.REQUEST_COUNT)
                case "list_costs":
                    await repository.list(record=AgentRecord.COST, requests=[1], eur_per_usd=self.RATE)
                case _:
                    await repository.read(record=AgentRecord.COST_TOTAL, request=1, eur_per_usd=self.RATE)

        first = self.ours(caplog)[0]
        assert first.levelno == logging.INFO
        assert first.getMessage().startswith("Start ")
