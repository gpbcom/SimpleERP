from __future__ import annotations

from erp_devops.service.request.status import RequestStatusService
from erp_devops.service.request.vote import RequestVoteService
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.schema.requests.request.vote.casting import VoteCasting
from tests.service.request.vote.conftest import THRESHOLD, Decliner


class TestThreshold:
    """The tests of the vote threshold above which a declined request is studied again."""

    async def vote(self, service: RequestVoteService, request: int, count: int) -> None:
        """Cast the votes of several companies on a request.

        Args:
            service (RequestVoteService): The vote service.
            request (int): The request voted for.
            count (int): The number of voting companies.
        """
        for number in range(1, count + 1):
            await service.create(VoteCasting(request=request, company=CompanyId(value=f"Voter {number:02d}")))

    async def state_of(self, statuses: RequestStatusService, request: int) -> RequestState:
        """Read the current status of a request.

        Args:
            statuses (RequestStatusService): The status service.
            request (int): The request read.

        Returns:
            RequestState: The status of its last change.
        """
        last = await statuses.get(request)
        assert last is not None
        return last.status

    async def test_votes_at_the_threshold_leave_the_request_declined(
        self, service: RequestVoteService, statuses: RequestStatusService, decline: Decliner
    ) -> None:
        """Check that as many votes as the threshold leave the request declined.

        Args:
            service (RequestVoteService): The vote service under test.
            statuses (RequestStatusService): The status service.
            decline (Decliner): The filer of one declined request.
        """
        await decline(101)

        await self.vote(service, 101, THRESHOLD)

        assert await self.state_of(statuses, 101) == RequestState.DECLINED

    async def test_votes_above_the_threshold_make_the_request_studied_again(
        self, service: RequestVoteService, statuses: RequestStatusService, decline: Decliner
    ) -> None:
        """Check that one more vote than the threshold makes the request ``studied``.

        Args:
            service (RequestVoteService): The vote service under test.
            statuses (RequestStatusService): The status service.
            decline (Decliner): The filer of one declined request.
        """
        await decline(101)

        await self.vote(service, 101, THRESHOLD + 1)

        assert await self.state_of(statuses, 101) == RequestState.STUDIED

    async def test_the_voters_get_a_studied_again_notice(
        self,
        service: RequestVoteService,
        notices: RequestStatusRepository,
        decline: Decliner,
    ) -> None:
        """Check that the first and the last voter each get one studied-again notice in the app.

        Args:
            service (RequestVoteService): The vote service under test.
            notices (RequestStatusRepository): The repository that reads the notices.
            decline (Decliner): The filer of one declined request.
        """
        await decline(101)

        await self.vote(service, 101, THRESHOLD + 1)

        for company in ("Voter 01", f"Voter {THRESHOLD + 1}"):
            found = await notices.list(
                record=RequestStatusRecord.NOTICE,
                company=CompanyId(value=company),
                channel=NoticeChannel.APP,
                offset=0,
                limit=50,
            )
            assert [notice.kind for notice in found] == [NoticeKind.STUDIED_AGAIN]

    async def test_votes_on_another_request_are_not_added_up(
        self, service: RequestVoteService, statuses: RequestStatusService, decline: Decliner
    ) -> None:
        """Check that votes on one request are not added to those of another, so both stay declined.

        Args:
            service (RequestVoteService): The vote service under test.
            statuses (RequestStatusService): The status service.
            decline (Decliner): The filer of one declined request.
        """
        await decline(101)
        await decline(102)

        await self.vote(service, 101, THRESHOLD)
        await service.create(VoteCasting(request=102, company=CompanyId(value="Voter 01")))

        assert await self.state_of(statuses, 101) == RequestState.DECLINED
        assert await self.state_of(statuses, 102) == RequestState.DECLINED
