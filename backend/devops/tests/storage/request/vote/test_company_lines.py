from __future__ import annotations

from datetime import timedelta
from typing import Callable, Dict, List

import pytest

from erp_devops.storage.request.internals.enums import RequestVoteRecord
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.ids.company_id import CompanyId
from erp_models.paging.listing_counts import ListingCounts
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from erp_models.schema.requests.github.read.enums import ReadView
from tests.storage.request.vote.conftest import START


class TestCompanyLines:
    """The tests of the vote lines that ``RequestVoteRepository`` lists for a company.

    Attributes:
        COMPANY (CompanyId): The company whose lines are listed.
    """

    COMPANY = CompanyId(value="company-secret-1")

    async def seed(self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]) -> None:
        """Store a counted vote of request 7, one of request 8 and then a withdrawal of request 7.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote(request=7, minute=0))
        await repository.create(a_vote(request=8, minute=1))
        await repository.create(a_vote(request=7, minute=2, state=VoteState.WITHDRAWN))

    async def test_the_vote_of_each_request_is_listed_as_it_stands_oldest_first(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that each request is listed with its current vote, ordered by the date of that vote.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await self.seed(repository, a_vote)

        lines = await repository.list(record=RequestVoteRecord.LINE, listing=ListingQuery(company=self.COMPANY))

        assert [(line.request, line.state) for line in lines] == [
            (8, VoteState.COUNTED),
            (7, VoteState.WITHDRAWN),
        ]

    async def test_the_recently_changed_view_lists_the_newest_line_first(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that the recently changed view lists the line changed last first.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await self.seed(repository, a_vote)

        lines = await repository.list(
            record=RequestVoteRecord.LINE, listing=ListingQuery(company=self.COMPANY, view=ReadView.RECENTLY_CHANGED)
        )

        assert [line.request for line in lines] == [7, 8]

    async def test_the_open_counted_view_keeps_only_the_counted_lines(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that the open and counted view keeps only the counted lines.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await self.seed(repository, a_vote)

        lines = await repository.list(
            record=RequestVoteRecord.LINE, listing=ListingQuery(company=self.COMPANY, view=ReadView.OPEN_COUNTED)
        )

        assert [line.request for line in lines] == [8]

    async def test_nothing_of_another_company_is_listed(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that the lines and counts of a company hold nothing of another company.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await repository.create(a_vote(company="company-secret-2"))

        assert await repository.list(record=RequestVoteRecord.LINE, listing=ListingQuery(company=self.COMPANY)) == []
        assert await repository.read(
            record=RequestVoteRecord.LINE_COUNTS, listing=ListingQuery(company=self.COMPANY)
        ) == ListingCounts(total=0)

    async def test_a_listing_without_a_company_holds_no_line(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that a query without a company never gives the votes of every company.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await self.seed(repository, a_vote)

        assert await repository.list(record=RequestVoteRecord.LINE, listing=ListingQuery()) == []
        assert await repository.read(record=RequestVoteRecord.LINE_COUNTS, listing=ListingQuery()) == ListingCounts(
            total=0
        )

    @pytest.mark.parametrize(
        ("filters", "requests"),
        [
            ({"state": "withdrawn"}, [7]),
            ({"state": "counted"}, [8]),
            ({"request": "8"}, [8]),
            ({"request": "999"}, []),
            ({"company": "company-secret-1"}, [8, 7]),
            ({"state": "counted", "request": "7"}, []),
        ],
    )
    async def test_the_filters_are_compared_as_text(
        self,
        repository: RequestVoteRepository,
        a_vote: Callable[..., RequestVote],
        filters: Dict[str, str],
        requests: List[int],
    ) -> None:
        """Check that a filter is compared as text, and keeps only the matching lines in the list and the total.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
            filters (Dict[str, str]): The filters of the listing.
            requests (List[int]): The request numbers expected.
        """
        await self.seed(repository, a_vote)
        query = ListingQuery(company=self.COMPANY, filters=filters)

        lines = await repository.list(record=RequestVoteRecord.LINE, listing=query)
        counts = await repository.read(record=RequestVoteRecord.LINE_COUNTS, listing=query)

        assert [line.request for line in lines] == requests
        assert counts.total == len(requests)

    async def test_the_counts_hold_the_facets_of_the_filtered_rows(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that the counts hold the facets of the filtered rows, and follow a filter.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await self.seed(repository, a_vote)

        everything = await repository.read(
            record=RequestVoteRecord.LINE_COUNTS, listing=ListingQuery(company=self.COMPANY)
        )
        counted = await repository.read(
            record=RequestVoteRecord.LINE_COUNTS,
            listing=ListingQuery(company=self.COMPANY, filters={"state": "counted"}),
        )

        assert everything == ListingCounts(
            total=2,
            facets={
                "state": {"counted": 1, "withdrawn": 1},
                "request": {"7": 1, "8": 1},
                "company": {"company-secret-1": 2},
            },
        )
        assert counted == ListingCounts(
            total=1,
            facets={"state": {"counted": 1}, "request": {"8": 1}, "company": {"company-secret-1": 1}},
        )

    async def test_a_page_holds_only_its_rows_and_the_total_stays_whole(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that a page holds only its rows while the total stays whole.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await self.seed(repository, a_vote)
        query = ListingQuery(company=self.COMPANY, offset=1, limit=1)

        lines = await repository.list(record=RequestVoteRecord.LINE, listing=query)
        counts = await repository.read(record=RequestVoteRecord.LINE_COUNTS, listing=query)

        assert [line.request for line in lines] == [7]
        assert counts.total == 2

    async def test_the_lines_between_two_dates_are_counted_on_the_filtered_rows(
        self, repository: RequestVoteRepository, a_vote: Callable[..., RequestVote]
    ) -> None:
        """Check that the lines between two dates are counted on the filtered rows.

        Args:
            repository (RequestVoteRepository): The vote repository of the test.
            a_vote (Callable[..., RequestVote]): The builder of request votes.
        """
        await self.seed(repository, a_vote)
        since = START - timedelta(minutes=30)
        until = START + timedelta(minutes=90)

        everything = await repository.read(
            record=RequestVoteRecord.DATED_COUNT, listing=ListingQuery(company=self.COMPANY), since=since, until=until
        )
        counted = await repository.read(
            record=RequestVoteRecord.DATED_COUNT,
            listing=ListingQuery(company=self.COMPANY, filters={"state": "counted"}),
            since=since,
            until=until,
        )
        later = await repository.read(
            record=RequestVoteRecord.DATED_COUNT,
            listing=ListingQuery(company=self.COMPANY),
            since=START + timedelta(hours=5),
            until=START + timedelta(hours=6),
        )

        assert (everything, counted, later) == (2, 1, 0)
