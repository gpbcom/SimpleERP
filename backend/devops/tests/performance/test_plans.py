from __future__ import annotations

from time import perf_counter
from typing import List

from erp_devops.storage.request.internals.enums import RequestRecord
from erp_models.paging.listing_query import ListingQuery
from tests.performance.measured_calls import MeasuredCalls
from tests.performance.statement_plans import StatementPlans


class TestPlans:
    """The tests of the plans and the time of the statements that list, count and sum on 100000 rows.

    Attributes:
        FACETS_MAX_S (float): The longest time, in seconds, the facets of the unfiltered list may take.
    """

    FACETS_MAX_S = 1.0

    async def test_every_list_count_and_sum_reads_an_index_on_100000_rows(
        self, calls: MeasuredCalls, plans: StatementPlans
    ) -> None:
        """Check that every named call runs at least one statement and that the plan of each statement has no problem.

        Args:
            calls (MeasuredCalls): The measured calls on the large database.
            plans (StatementPlans): The reader of the plans of the statements.
        """
        problems: List[str] = []
        for name in MeasuredCalls.NAMES:
            with plans.capture() as statements:
                await calls.run_named(name)
            if not statements:
                problems.append(f"{name}: ran no statement")
            for statement, parameters in statements:
                problems.extend(plans.problems(name, statement, parameters))
        assert problems == []

    async def test_the_facets_of_the_unfiltered_list_are_one_statement_that_answers_in_time(
        self, calls: MeasuredCalls, statements
    ) -> None:
        """Check that the counts of the unfiltered list come from one statement, in time, and total 100000.

        Args:
            calls (MeasuredCalls): The measured calls on the large database.
            statements (StatementCounter): The counter of the statements run.
        """
        statements.reset()
        started = perf_counter()
        counts = await calls.requests.read(record=RequestRecord.COUNTS, listing=ListingQuery())
        elapsed_s = perf_counter() - started
        assert counts.total == 100_000
        assert statements.count == 1
        assert elapsed_s <= self.FACETS_MAX_S
