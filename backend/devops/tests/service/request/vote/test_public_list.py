from __future__ import annotations

from json import dumps
from typing import List

import pytest
from pydantic import JsonValue

from erp_devops.service.exceptions import SEReadInvalidCursorError
from erp_devops.service.request.vote import RequestVoteService
from erp_models.ids.company_id import CompanyId
from erp_models.schema.requests.request.status.query import RequestStatusQuery
from erp_models.schema.requests.request.vote.casting import VoteCasting
from tests.service.request.vote.conftest import OWNER_COMPANY, OWNER_REPORTER, REASON, TITLE, Decliner


class TestPublicList:
    def requests_of(self, items: List[JsonValue]) -> List[JsonValue]:
        found: List[JsonValue] = []
        for item in items:
            assert isinstance(item, dict)
            found.append(item["request"])
        return found

    async def test_the_list_shows_each_declined_request_with_its_votes(
        self, service: RequestVoteService, decline: Decliner
    ) -> None:
        await decline(101)
        await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))
        await service.create(VoteCasting(request=101, company=CompanyId(value="Gamma SA")))

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Delta SA")))

        assert page.total == 1
        assert page.next_cursor is None
        item = page.items[0]
        assert item["request"] == 101
        assert item["title"] == TITLE
        assert item["reason"] == REASON
        assert item["votes"] == 2
        assert item["voted"] is False
        assert "declined_at" in item

    @pytest.mark.parametrize(("company", "voted"), [("Beta SA", True), ("Delta SA", False)])
    async def test_the_voted_flag_tells_whether_the_asking_company_voted(
        self, service: RequestVoteService, decline: Decliner, company: str, voted: bool
    ) -> None:
        await decline(101)
        await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))

        page = await service.list(RequestStatusQuery(company=CompanyId(value=company)))

        assert page.items[0]["voted"] is voted

    async def test_a_withdrawn_vote_is_not_counted_in_the_list(
        self, service: RequestVoteService, decline: Decliner
    ) -> None:
        await decline(101)
        await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))
        await service.delete((101, CompanyId(value="Beta SA")))

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Beta SA")))

        assert page.items[0]["votes"] == 0
        assert page.items[0]["voted"] is False

    async def test_the_list_names_no_company_and_no_person(
        self, service: RequestVoteService, decline: Decliner
    ) -> None:
        await decline(101)
        await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Beta SA")))

        for item in page.items:
            assert "company" not in item
            assert "reporter" not in item
        dumped = dumps(page.model_dump(mode="json"))
        assert OWNER_COMPANY not in dumped
        assert OWNER_REPORTER not in dumped
        assert "Beta SA" not in dumped

    async def test_the_most_recently_declined_request_comes_first(
        self, service: RequestVoteService, decline: Decliner
    ) -> None:
        for request in (101, 102, 103):
            await decline(request)

        page = await service.list(RequestStatusQuery(company=CompanyId(value="Beta SA")))

        assert self.requests_of(page.items) == [103, 102, 101]

    async def test_the_list_pages_with_a_cursor(self, service: RequestVoteService, decline: Decliner) -> None:
        for request in (101, 102, 103):
            await decline(request)

        first = await service.list(RequestStatusQuery(company=CompanyId(value="Beta SA"), limit=2))
        assert first.next_cursor is not None
        second = await service.list(
            RequestStatusQuery(company=CompanyId(value="Beta SA"), limit=2, cursor=first.next_cursor)
        )

        assert self.requests_of(first.items) == [103, 102]
        assert self.requests_of(second.items) == [101]
        assert second.next_cursor is None
        assert (first.total, second.total) == (3, 3)

    async def test_a_bad_cursor_is_refused(self, service: RequestVoteService, decline: Decliner) -> None:
        await decline(101)

        with pytest.raises(SEReadInvalidCursorError):
            await service.list(RequestStatusQuery(company=CompanyId(value="Beta SA"), cursor="not-a-cursor"))
