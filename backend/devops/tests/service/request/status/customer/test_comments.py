from __future__ import annotations

from datetime import datetime, timedelta

import pytest

from erp_devops.service.exceptions import SEReadNotFoundError
from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.schema.requests.request.request.comment_posting import CommentPosting
from tests.support.triage.fixed_clock import FixedClock


class TestComments:
    async def test_a_comment_on_a_reported_request_is_added_with_the_time_of_the_clock(
        self, service: RequestStatusService, reported: int, now: datetime
    ) -> None:
        comment = await service.add_comment(CompanyId(value="Acme SARL"), reported, CommentPosting(text="Any news?"))

        assert comment.request == reported
        assert str(comment.company) == "Acme SARL"
        assert comment.text == "Any news?"
        assert comment.created_at == now

    async def test_a_comment_is_stored_for_its_company_and_request(
        self, service: RequestStatusService, statuses: RequestStatusRepository, reported: int
    ) -> None:
        added = await service.add_comment(CompanyId(value="Acme SARL"), reported, CommentPosting(text="Any news?"))

        assert await statuses.list(
            record=RequestStatusRecord.COMMENT, request=reported, company=CompanyId(value="Acme SARL")
        ) == [added]

    async def test_the_comments_are_listed_oldest_first(
        self, service: RequestStatusService, clock: FixedClock, reported: int
    ) -> None:
        first = await service.add_comment(CompanyId(value="Acme SARL"), reported, CommentPosting(text="First."))
        clock.moment = clock.moment + timedelta(hours=1)
        second = await service.add_comment(CompanyId(value="Acme SARL"), reported, CommentPosting(text="Second."))

        assert await service.list_comments(CompanyId(value="Acme SARL"), reported) == [first, second]

    async def test_a_request_without_comment_lists_none(self, service: RequestStatusService, reported: int) -> None:
        assert await service.list_comments(CompanyId(value="Acme SARL"), reported) == []

    async def test_another_company_cannot_list_the_comments_of_a_request(
        self, service: RequestStatusService, reported: int
    ) -> None:
        await service.add_comment(CompanyId(value="Acme SARL"), reported, CommentPosting(text="Any news?"))

        with pytest.raises(SEReadNotFoundError):
            await service.list_comments(CompanyId(value="Beta SA"), reported)

    async def test_another_company_cannot_comment_and_nothing_is_written(
        self, service: RequestStatusService, statuses: RequestStatusRepository, reported: int
    ) -> None:
        with pytest.raises(SEReadNotFoundError):
            await service.add_comment(CompanyId(value="Beta SA"), reported, CommentPosting(text="Any news?"))

        assert (
            await statuses.list(
                record=RequestStatusRecord.COMMENT, request=reported, company=CompanyId(value="Beta SA")
            )
            == []
        )
        assert (
            await statuses.list(
                record=RequestStatusRecord.COMMENT, request=reported, company=CompanyId(value="Acme SARL")
            )
            == []
        )

    async def test_a_request_nobody_reported_cannot_be_commented(self, service: RequestStatusService) -> None:
        with pytest.raises(SEReadNotFoundError):
            await service.add_comment(CompanyId(value="Acme SARL"), 999, CommentPosting(text="Any news?"))
