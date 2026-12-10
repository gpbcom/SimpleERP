from __future__ import annotations

from datetime import UTC, datetime
from typing import Callable, Dict, List

import pytest
from pydantic import JsonValue

from erp_devops.service.exceptions import SEReadInvalidCursorError, SEReadInvalidViewError
from erp_devops.service.request.status import RequestStatusService
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.schema.requests.request.status.query import RequestStatusQuery
from tests.service.request.status.seeding.seeding import make_change


class TestListViewsAndFilters:
    def column(self, items: List[Dict[str, JsonValue]], name: str) -> List[JsonValue]:
        return [item[name] for item in items]

    def test_the_views_and_the_facets_of_the_list(self) -> None:
        assert [view.value for view in RequestStatusService.VIEWS] == ["all", "recently-changed"]
        assert RequestStatusService.FACETS == ("state", "status")

    async def seed_three(self, service: RequestStatusService, seed: Callable) -> None:
        await seed("sub-0001", 101, modified=1_700_000_100)
        await seed("sub-0002", 102, modified=1_700_000_300)
        await seed("sub-0003", 103, modified=1_700_000_200)
        await service.create(make_change(datetime(2026, 12, 3, tzinfo=UTC), 101, RequestState.PLANNED, release="1.2.0"))
        await service.create(make_change(datetime(2026, 12, 1, tzinfo=UTC), 103, RequestState.STUDIED))

    async def test_every_row_carries_a_state_equal_to_its_status(
        self, service: RequestStatusService, seed: Callable
    ) -> None:
        await self.seed_three(service, seed)

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL")))

        assert self.column(page.items, "state") == self.column(page.items, "status")
        assert sorted(str(state) for state in self.column(page.items, "state")) == ["planned", "received", "studied"]

    async def test_the_default_view_keeps_the_most_recently_changed_record_first(
        self, service: RequestStatusService, seed: Callable
    ) -> None:
        await self.seed_three(service, seed)

        default = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL")))
        everything = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL"), view="all"))

        assert self.column(default.items, "request") == [102, 103, 101]
        assert everything.items == default.items

    async def test_the_recently_changed_view_sorts_by_change_date_with_unchanged_rows_last(
        self, service: RequestStatusService, seed: Callable
    ) -> None:
        await self.seed_three(service, seed)

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL"), view="recently-changed"))

        assert self.column(page.items, "request") == [101, 103, 102]
        assert page.total == 3

    @pytest.mark.parametrize(
        ("field", "value", "expected"),
        [
            ("status", "planned", [101]),
            ("state", "studied", [103]),
            ("status", "received", [102]),
            ("state", "shipped", []),
        ],
    )
    async def test_the_filters_keep_the_rows_with_that_text(
        self, service: RequestStatusService, seed: Callable, field: str, value: str, expected: List[int]
    ) -> None:
        await self.seed_three(service, seed)
        query = RequestStatusQuery(company=CompanyId(value="Acme SARL"), **{field: value})

        page = await service.list(query)

        assert self.column(page.items, "request") == expected
        assert page.total == len(expected)

    async def test_the_facets_count_the_rows_of_the_filtered_list(
        self, service: RequestStatusService, seed: Callable
    ) -> None:
        await self.seed_three(service, seed)

        everything = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL")))
        planned = await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL"), status="planned"))

        assert everything.facets == {
            "state": {"planned": 1, "received": 1, "studied": 1},
            "status": {"planned": 1, "received": 1, "studied": 1},
        }
        assert planned.facets == {"state": {"planned": 1}, "status": {"planned": 1}}

    async def test_the_list_holds_only_the_requests_of_the_company(
        self, service: RequestStatusService, seed: Callable
    ) -> None:
        await self.seed_three(service, seed)
        await seed("sub-0004", 104, company="Beta SA")

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Beta SA"), view="recently-changed"))

        assert self.column(page.items, "request") == [104]
        assert page.facets == {"state": {"received": 1}, "status": {"received": 1}}

    async def test_an_unknown_view_is_refused(self, service: RequestStatusService) -> None:
        with pytest.raises(SEReadInvalidViewError):
            await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL"), view="not-a-view"))

    async def test_a_bad_cursor_is_refused(self, service: RequestStatusService, seed: Callable) -> None:
        await seed("sub-0001", 101)

        with pytest.raises(SEReadInvalidCursorError):
            await service.list(RequestStatusQuery(company=CompanyId(value="Acme SARL"), cursor="not-a-cursor"))
