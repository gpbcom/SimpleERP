from __future__ import annotations

import pytest

from erp_devops.service.request.exceptions import SERequestVoteNotFoundError
from erp_devops.service.request.status import RequestStatusService
from erp_devops.service.request.vote import RequestVoteService
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.schema.requests.request.vote.casting import VoteCasting
from tests.service.request.vote.conftest import THRESHOLD, Decliner


class TestWithdrawal:
    async def test_a_withdrawn_vote_is_no_longer_found(self, service: RequestVoteService, decline: Decliner) -> None:
        await decline(101)
        await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))

        await service.delete((101, CompanyId(value="Beta SA")))

        assert await service.get((101, CompanyId(value="Beta SA"))) is None

    async def test_a_company_votes_again_after_withdrawing(
        self, service: RequestVoteService, decline: Decliner
    ) -> None:
        await decline(101)
        await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))
        await service.delete((101, CompanyId(value="Beta SA")))

        vote = await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))

        assert await service.get((101, CompanyId(value="Beta SA"))) == vote

    async def test_withdrawing_with_no_vote_is_refused(self, service: RequestVoteService, decline: Decliner) -> None:
        await decline(101)

        with pytest.raises(SERequestVoteNotFoundError):
            await service.delete((101, CompanyId(value="Beta SA")))

    async def test_withdrawing_twice_is_refused(self, service: RequestVoteService, decline: Decliner) -> None:
        await decline(101)
        await service.create(VoteCasting(request=101, company=CompanyId(value="Beta SA")))
        await service.delete((101, CompanyId(value="Beta SA")))

        with pytest.raises(SERequestVoteNotFoundError):
            await service.delete((101, CompanyId(value="Beta SA")))

    async def test_a_withdrawn_vote_is_not_counted_towards_the_threshold(
        self, service: RequestVoteService, statuses: RequestStatusService, decline: Decliner
    ) -> None:
        await decline(101)
        for number in range(1, THRESHOLD + 1):
            await service.create(VoteCasting(request=101, company=CompanyId(value=f"Voter {number:02d}")))
        await service.delete((101, CompanyId(value="Voter 01")))

        await service.create(VoteCasting(request=101, company=CompanyId(value="Late Voter")))

        last = await statuses.get(101)
        assert last is not None
        assert last.status == RequestState.DECLINED
