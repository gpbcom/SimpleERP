from __future__ import annotations

from datetime import UTC, datetime
from typing import Callable

from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from tests.support.postgres.statement_counter import StatementCounter


class TestNotificationStatements:
    """The tests that the statements run to notify the voters do not grow with their number.

    Attributes:
        VOTED_AT (datetime): The time of every vote.
    """

    VOTED_AT = datetime(2026, 11, 1, 8, 0, tzinfo=UTC)

    async def voted(self, votes: RequestVoteRepository, request: int, voters: int) -> None:
        """Store counted votes of companies on a request.

        Args:
            votes (RequestVoteRepository): The repository of the votes.
            request (int): The request voted for.
            voters (int): The number of voting companies.
        """
        for number in range(voters):
            await votes.create(
                RequestVote(
                    request=request,
                    company=CompanyId(value=f"Voter {number:04d}"),
                    voted_at=self.VOTED_AT,
                    state=VoteState.COUNTED,
                )
            )

    async def plan(self, service: RequestStatusService, change: Callable, request: int) -> None:
        """Plan a request for release 1.2.0, the step before it can ship.

        Args:
            service (RequestStatusService): The status service.
            change (Callable): The builder of one status change.
            request (int): The request planned.
        """
        await service.create(change(request, RequestState.PLANNED, release="1.2.0"))

    async def test_a_shipped_request_tells_10_and_1000_voters_with_the_same_number_of_statements(
        self,
        service: RequestStatusService,
        votes: RequestVoteRepository,
        statements: StatementCounter,
        seed: Callable,
        change: Callable,
    ) -> None:
        """Check that shipping a request runs as many statements for 1000 voters as for 10.

        Args:
            service (RequestStatusService): The status service under test.
            votes (RequestVoteRepository): The repository of the votes.
            statements (StatementCounter): The counter of the statements run.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await seed("sub-0002", 102)
        await self.voted(votes, 101, 10)
        await self.voted(votes, 102, 1_000)
        await self.plan(service, change, 101)
        await self.plan(service, change, 102)

        statements.reset()
        await service.create(change(101, RequestState.SHIPPED, release="1.2.0"))
        few = statements.count
        statements.reset()
        await service.create(change(102, RequestState.SHIPPED, release="1.2.0"))
        many = statements.count

        assert few > 0
        assert many == few

    async def test_a_declined_request_studied_again_tells_10_and_1000_voters_with_the_same_number_of_statements(
        self,
        service: RequestStatusService,
        votes: RequestVoteRepository,
        statements: StatementCounter,
        seed: Callable,
        change: Callable,
    ) -> None:
        """Check that studying a declined request again runs as many statements for 1000 voters as for 10.

        Args:
            service (RequestStatusService): The status service under test.
            votes (RequestVoteRepository): The repository of the votes.
            statements (StatementCounter): The counter of the statements run.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await seed("sub-0002", 102)
        await self.voted(votes, 101, 10)
        await self.voted(votes, 102, 1_000)
        await service.create(change(101, RequestState.DECLINED, reason="Out of scope."))
        await service.create(change(102, RequestState.DECLINED, reason="Out of scope."))

        statements.reset()
        await service.study_again(101)
        few = statements.count
        statements.reset()
        await service.study_again(102)
        many = statements.count

        assert few > 0
        assert many == few
