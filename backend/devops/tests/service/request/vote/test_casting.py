from __future__ import annotations

import pytest

from erp_devops.service.request.exceptions import SERequestVoteDuplicateError, SERequestVoteNotPublicError
from erp_devops.service.request.status import RequestStatusService
from erp_devops.service.request.vote import RequestVoteService
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.vote.enums import VoteState
from erp_models.schema.requests.request.vote.casting import VoteCasting
from tests.service.request.vote.conftest import NOW, Decliner


class TestCasting:
    async def test_a_company_votes_on_a_declined_request(self, service: RequestVoteService, decline: Decliner) -> None:
        await decline(101)

        vote = await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))

        assert (vote.request, str(vote.company), vote.state, vote.voted_at) == (101, "Beta SA", VoteState.COUNTED, NOW)
        assert await service.get((101, CompanyId(value="Beta SA"))) == vote

    async def test_a_company_without_a_vote_has_none(self, service: RequestVoteService, decline: Decliner) -> None:
        await decline(101)

        assert await service.get((101, CompanyId(value="Beta SA"))) is None

    async def test_a_second_vote_of_the_same_company_is_refused(
        self, service: RequestVoteService, decline: Decliner
    ) -> None:
        await decline(101)
        await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))

        with pytest.raises(SERequestVoteDuplicateError):
            await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))

    async def test_a_vote_on_an_unknown_request_is_refused(self, service: RequestVoteService) -> None:
        with pytest.raises(SERequestVoteNotPublicError):
            await service.create(VoteCasting(request=999, company=CompanyId(value="Beta SA")))

    async def test_a_vote_on_a_request_that_is_not_declined_is_refused(
        self, service: RequestVoteService, statuses: RequestStatusService, decline: Decliner
    ) -> None:
        await decline(101)
        await statuses.study_again(101)

        with pytest.raises(SERequestVoteNotPublicError):
            await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))
        last = await statuses.get(101)
        assert last is not None
        assert last.status == RequestState.STUDIED
