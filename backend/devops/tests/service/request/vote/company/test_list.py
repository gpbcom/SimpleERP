from __future__ import annotations

from datetime import UTC, datetime
from typing import Dict, List

import pytest
from pydantic import JsonValue

from erp_devops.service.exceptions import SEReadInvalidCursorError, SEReadInvalidViewError
from erp_devops.service.request.vote import RequestVoteService
from erp_models.ids.company_id import CompanyId
from erp_models.schema.requests.request.vote.casting import VoteCasting
from erp_models.schema.requests.request.vote.query import RequestVoteQuery
from tests.service.request.vote.conftest import Decliner
from tests.support.triage.fixed_clock import FixedClock


class TestCompanyList:
    def column(self, items: List[Dict[str, JsonValue]], name: str) -> List[JsonValue]:
        return [item[name] for item in items]

    def test_the_views_and_the_facets_of_the_list(self) -> None:
        assert [view.value for view in RequestVoteService.VIEWS] == ["all", "open-counted", "recently-changed"]
        assert RequestVoteService.FACETS == ("state", "request", "company")

    async def vote_on(
        self, service: RequestVoteService, clock: FixedClock, request: int, company: str, moment: datetime
    ) -> None:
        clock.moment = moment
        await service.create(VoteCasting(request=request, company=CompanyId(value=company)))

    async def seed_votes(self, service: RequestVoteService, decline: Decliner, clock: FixedClock) -> None:
        for request in (101, 102, 103):
            await decline(request)
        await self.vote_on(service, clock, 101, "Beta SA", datetime(2026, 5, 20, 8, 0, tzinfo=UTC))
        await self.vote_on(service, clock, 102, "Beta SA", datetime(2026, 6, 1, 0, 30, tzinfo=UTC))
        await self.vote_on(service, clock, 103, "Beta SA", datetime(2026, 6, 2, 9, 0, tzinfo=UTC))
        await self.vote_on(service, clock, 101, "Gamma SA", datetime(2026, 6, 2, 10, 0, tzinfo=UTC))
        await service.delete((102, CompanyId(value="Beta SA")))

    async def test_a_row_holds_the_request_the_state_the_company_and_the_date_of_its_vote(
        self, service: RequestVoteService, decline: Decliner, clock: FixedClock
    ) -> None:
        await decline(101)
        await self.vote_on(service, clock, 101, "Beta SA", datetime(2026, 5, 31, 23, 30, tzinfo=UTC))

        page = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA")))

        assert page.items == [{"request": 101, "state": "counted", "company": "Beta SA", "date": "2026-05-31"}]
        assert page.total == 1
        assert page.next_cursor is None

    async def test_the_list_holds_only_the_lines_of_the_company_counted_and_withdrawn(
        self, service: RequestVoteService, decline: Decliner, clock: FixedClock
    ) -> None:
        await self.seed_votes(service, decline, clock)

        page = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA")))

        assert self.column(page.items, "company") == ["Beta SA", "Beta SA", "Beta SA"]
        assert self.column(page.items, "request") == [101, 103, 102]
        assert sorted(str(state) for state in self.column(page.items, "state")) == ["counted", "counted", "withdrawn"]

    async def test_a_company_without_a_vote_has_an_empty_list(
        self, service: RequestVoteService, decline: Decliner, clock: FixedClock
    ) -> None:
        await self.seed_votes(service, decline, clock)

        page = await service.list_company(RequestVoteQuery(company=CompanyId(value="Delta SA")))

        assert page.items == []
        assert page.total == 0
        assert page.new_this_month == 0

    async def test_the_default_view_lists_the_oldest_line_first(
        self, service: RequestVoteService, decline: Decliner, clock: FixedClock
    ) -> None:
        await self.seed_votes(service, decline, clock)

        default = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA")))
        everything = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA"), view="all"))

        assert self.column(default.items, "request") == [101, 103, 102]
        assert everything.items == default.items

    async def test_the_open_counted_view_keeps_only_the_counted_lines(
        self, service: RequestVoteService, decline: Decliner, clock: FixedClock
    ) -> None:
        await self.seed_votes(service, decline, clock)

        page = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA"), view="open-counted"))

        assert self.column(page.items, "request") == [101, 103]
        assert set(self.column(page.items, "state")) == {"counted"}

    async def test_the_recently_changed_view_lists_the_newest_line_first(
        self, service: RequestVoteService, decline: Decliner, clock: FixedClock
    ) -> None:
        await self.seed_votes(service, decline, clock)

        page = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA"), view="recently-changed"))

        assert self.column(page.items, "request") == [102, 103, 101]

    @pytest.mark.parametrize(
        ("filters", "requests"),
        [
            ({"state": "withdrawn"}, [102]),
            ({"state": "counted"}, [101, 103]),
            ({"request": "103"}, [103]),
            ({"request": "999"}, []),
            ({"voter": "Beta SA"}, [101, 103, 102]),
            ({"voter": "Gamma SA"}, []),
            ({"state": "counted", "request": "101"}, [101]),
        ],
    )
    async def test_the_filters_are_compared_as_text(
        self,
        service: RequestVoteService,
        decline: Decliner,
        clock: FixedClock,
        filters: Dict[str, str],
        requests: List[int],
    ) -> None:
        await self.seed_votes(service, decline, clock)

        page = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA"), **filters))

        assert self.column(page.items, "request") == requests
        assert page.total == len(requests)

    async def test_the_facets_count_the_filtered_rows(
        self, service: RequestVoteService, decline: Decliner, clock: FixedClock
    ) -> None:
        await self.seed_votes(service, decline, clock)

        everything = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA")))
        counted = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA"), state="counted"))

        assert everything.facets == {
            "state": {"counted": 2, "withdrawn": 1},
            "request": {"101": 1, "102": 1, "103": 1},
            "company": {"Beta SA": 3},
        }
        assert counted.facets == {
            "state": {"counted": 2},
            "request": {"101": 1, "103": 1},
            "company": {"Beta SA": 2},
        }

    async def test_the_new_votes_of_the_month_are_counted_on_the_filtered_rows_from_the_clock(
        self, service: RequestVoteService, decline: Decliner, clock: FixedClock
    ) -> None:
        await self.seed_votes(service, decline, clock)
        clock.moment = datetime(2026, 6, 15, 12, 0, tzinfo=UTC)

        everything = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA")))
        counted = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA"), state="counted"))

        assert everything.new_this_month == 2
        assert counted.new_this_month == 1

    async def test_the_month_is_the_one_of_the_clock_in_utc(
        self, service: RequestVoteService, decline: Decliner, clock: FixedClock
    ) -> None:
        await decline(101)
        await decline(102)
        await self.vote_on(service, clock, 101, "Beta SA", datetime(2026, 5, 31, 23, 30, tzinfo=UTC))
        await self.vote_on(service, clock, 102, "Beta SA", datetime(2026, 6, 1, 0, 30, tzinfo=UTC))

        june = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA")))
        clock.moment = datetime(2026, 5, 31, 23, 45, tzinfo=UTC)
        may = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA")))
        filtered = await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA"), request="101"))

        assert june.new_this_month == 1
        assert may.new_this_month == 1
        assert filtered.new_this_month == 1

    async def test_an_unknown_view_is_refused(self, service: RequestVoteService) -> None:
        with pytest.raises(SEReadInvalidViewError):
            await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA"), view="not-a-view"))

    async def test_a_bad_cursor_is_refused(self, service: RequestVoteService) -> None:
        with pytest.raises(SEReadInvalidCursorError):
            await service.list_company(RequestVoteQuery(company=CompanyId(value="Beta SA"), cursor="not-a-cursor"))
