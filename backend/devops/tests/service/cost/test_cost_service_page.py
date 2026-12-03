from __future__ import annotations

from datetime import timedelta
from decimal import Decimal

import pytest

from erp_devops.service.cost.cost import CostService
from erp_devops.storage.devops_agent_run.devops_agent_run import DevopsAgentRunRepository
from tests.service.cost.helpers import FIRST_START, a_costed_run


class TestCostServicePage:
    @pytest.fixture
    async def three_requests(self, runs_repository: DevopsAgentRunRepository) -> None:
        await runs_repository.create(a_costed_run("run-1", 10, "triage", "1.00", FIRST_START))
        await runs_repository.create(a_costed_run("run-2", 20, "triage", "2.00", FIRST_START + timedelta(hours=2)))
        await runs_repository.create(a_costed_run("run-3", 30, "build", "3.00", FIRST_START + timedelta(hours=1)))
        await runs_repository.create(a_costed_run("run-4", 10, "build", "4.00", FIRST_START + timedelta(hours=3)))

    @pytest.mark.usefixtures("three_requests")
    async def test_the_first_page_lists_the_requests_newest_first_with_their_costs(
        self, cost_service: CostService
    ) -> None:
        page = await cost_service.list((1, 2))

        assert (page.page, page.size, page.total) == (1, 2, 3)
        assert [item.request for item in page.items] == [10, 20]
        assert [item.total_eur for item in page.items] == [Decimal("5.00"), Decimal("2.00")]

    @pytest.mark.usefixtures("three_requests")
    async def test_the_last_page_holds_what_is_left(self, cost_service: CostService) -> None:
        page = await cost_service.list((2, 2))

        assert [item.request for item in page.items] == [30]
        assert page.total == 3

    @pytest.mark.usefixtures("three_requests")
    @pytest.mark.parametrize("page_number", [3, 50])
    async def test_a_page_beyond_the_last_is_empty(self, cost_service: CostService, page_number: int) -> None:
        page = await cost_service.list((page_number, 2))

        assert page.items == []
        assert page.total == 3

    async def test_a_store_with_no_run_gives_an_empty_page(self, cost_service: CostService) -> None:
        page = await cost_service.list((1, 10))

        assert (page.items, page.total) == ([], 0)
