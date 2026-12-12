from __future__ import annotations

from typing import Callable, Dict, List

import pytest

from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.paging.listing_counts import ListingCounts
from erp_models.paging.listing_query import ListingQuery
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.records.request.status import RequestStatus
from erp_models.schema.requests.github.read.enums import ReadView
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from tests.support.postgres.ticket_filer import TicketFiler


class TestCompanyItems:
    """The tests of the items and counts that ``RequestStatusRepository`` lists for a company.

    Attributes:
        COMPANY (CompanyId): The company whose items are listed.
    """

    COMPANY = CompanyId(value="company-secret-1")

    async def test_the_items_of_a_company_come_last_changed_first_and_without_status_as_received(
        self, repository: RequestStatusRepository
    ) -> None:
        """Check that a company's items come last changed first, and without a status they read as received.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
        """
        items = await repository.list(
            record=RequestStatusRecord.COMPANY_ITEM, listing=ListingQuery(company=self.COMPANY)
        )

        assert [item.request for item in items] == [8, 7]
        assert all(item.status is RequestState.RECEIVED for item in items)
        assert all(item.changed_at is None for item in items)
        assert [str(item.reference) for item in items] == ["sub-8", "sub-7"]
        assert all(item.kind is RequestKind.FEATURE for item in items)

    async def test_an_item_shows_its_current_status_release_and_date(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that an item shows its current status, its release and the date of its change.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(status=RequestState.PLANNED, release="1.2.0", minute=3))

        items = await repository.list(
            record=RequestStatusRecord.COMPANY_ITEM, listing=ListingQuery(company=self.COMPANY)
        )

        [planned] = [item for item in items if item.request == 7]
        assert (planned.status, planned.release) == (RequestState.PLANNED, "1.2.0")
        assert planned.changed_at == a_status(minute=3).changed_at

    async def test_the_recently_changed_view_sorts_by_status_change_with_unchanged_rows_last(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that the recently changed view sorts by status change, with unchanged rows last.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        query = ListingQuery(company=self.COMPANY, view=ReadView.RECENTLY_CHANGED)
        await repository.create(a_status(request=7, minute=1))
        assert [
            item.request for item in await repository.list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)
        ] == [7, 8]

        await repository.create(a_status(request=8, minute=9))

        assert [
            item.request for item in await repository.list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)
        ] == [8, 7]

    async def test_the_items_never_hold_the_requests_of_another_company_or_of_a_private_route(
        self, repository: RequestStatusRepository, tickets: TicketFiler
    ) -> None:
        """Check that the items hold no request of another company and none of a private route.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            tickets (TicketFiler): The filer of tickets and their submissions.
        """
        await tickets.file(
            number=11,
            company=self.COMPANY,
            reporter="reporter-secret-1",
            submission_id=RecordId(value="sub-11"),
            route=IntakeRoute.PRIVATE_ADVISORY,
            kind=RequestKind.BUG,
            feature=None,
        )

        items = await repository.list(
            record=RequestStatusRecord.COMPANY_ITEM, listing=ListingQuery(company=self.COMPANY)
        )

        assert sorted(item.request for item in items) == [7, 8]

    @pytest.mark.parametrize(
        ("filters", "requests"),
        [
            ({"status": "planned"}, [7]),
            ({"state": "received"}, [8]),
            ({"state": "shipped"}, []),
        ],
    )
    async def test_the_filters_keep_the_rows_with_that_text(
        self,
        repository: RequestStatusRepository,
        a_status: Callable[..., RequestStatus],
        filters: Dict[str, str],
        requests: List[int],
    ) -> None:
        """Check that a filter keeps only the rows with that text, in the items and in the total.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
            filters (Dict[str, str]): The filters of the listing.
            requests (List[int]): The request numbers expected.
        """
        await repository.create(a_status(status=RequestState.PLANNED, release="1.2.0", minute=1))
        query = ListingQuery(company=self.COMPANY, filters=filters)

        items = await repository.list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)
        counts = await repository.read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)

        assert [item.request for item in items] == requests
        assert counts.total == len(requests)

    async def test_the_counts_hold_the_total_and_the_facets_of_the_filtered_rows(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that the counts hold the total and the facets of the filtered rows.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(status=RequestState.PLANNED, release="1.2.0", minute=1))

        counts = await repository.read(
            record=RequestStatusRecord.COMPANY_COUNTS, listing=ListingQuery(company=self.COMPANY)
        )

        assert counts == ListingCounts(
            total=2,
            facets={
                "state": {"planned": 1, "received": 1},
                "status": {"planned": 1, "received": 1},
            },
        )

    async def test_a_page_holds_only_its_rows_and_the_total_stays_whole(
        self, repository: RequestStatusRepository
    ) -> None:
        """Check that a page holds only its rows while the total stays whole.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
        """
        query = ListingQuery(company=self.COMPANY, offset=1, limit=1)

        items = await repository.list(record=RequestStatusRecord.COMPANY_ITEM, listing=query)
        counts = await repository.read(record=RequestStatusRecord.COMPANY_COUNTS, listing=query)

        assert [item.request for item in items] == [7]
        assert counts.total == 2
