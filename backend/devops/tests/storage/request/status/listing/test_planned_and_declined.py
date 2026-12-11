from __future__ import annotations

from typing import Callable

from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.records.request.enums import RequestState
from erp_models.records.request.status import RequestStatus


class TestPlannedAndDeclined:
    """The tests of the planned and declined requests that ``RequestStatusRepository`` lists."""

    async def test_the_requests_planned_for_a_release_are_listed_by_number_above_the_given_one(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that the requests planned for a release are listed by number, above the number given, up to the limit.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(request=8, status=RequestState.PLANNED, release="1.0.0", minute=0))
        await repository.create(a_status(request=7, status=RequestState.PLANNED, release="1.0.0", minute=1))
        await repository.create(a_status(request=9, status=RequestState.PLANNED, release="2.0.0", minute=2))

        everything = await repository.list_planned("1.0.0", 0, 10)
        after = await repository.list_planned("1.0.0", 7, 10)
        first = await repository.list_planned("1.0.0", 0, 1)

        assert [item.request for item in everything] == [7, 8]
        assert [item.request for item in after] == [8]
        assert [item.request for item in first] == [7]

    async def test_a_request_shipped_is_no_longer_planned_for_its_release(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that a request that is now shipped is no longer planned for its release.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(status=RequestState.PLANNED, release="1.0.0", minute=0))
        await repository.create(a_status(status=RequestState.SHIPPED, release="1.0.0", minute=1))

        assert await repository.list_planned("1.0.0", 0, 10) == []

    async def test_the_declined_requests_come_last_declined_first_and_are_counted(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that the declined requests come last declined first, and that only they are counted.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(request=7, status=RequestState.DECLINED, reason="Out of scope.", minute=1))
        await repository.create(a_status(request=8, status=RequestState.DECLINED, reason="Too early.", minute=5))
        await repository.create(a_status(request=9, status=RequestState.STUDIED, minute=9))

        declined = await repository.list_declined(0, 10)

        assert [item.request for item in declined] == [8, 7]
        assert await repository.read_declined_count() == 2

    async def test_the_declined_requests_are_paged(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that the declined requests are listed page by page, and a page past the end is empty.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(request=7, status=RequestState.DECLINED, reason="Out of scope.", minute=1))
        await repository.create(a_status(request=8, status=RequestState.DECLINED, reason="Too early.", minute=5))

        assert [item.request for item in await repository.list_declined(0, 1)] == [8]
        assert [item.request for item in await repository.list_declined(1, 1)] == [7]
        assert await repository.list_declined(2, 1) == []

    async def test_a_declined_request_studied_again_is_no_longer_declined(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that a declined request studied again is neither listed as declined nor counted.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(status=RequestState.DECLINED, reason="Out of scope.", minute=1))
        await repository.create(a_status(status=RequestState.STUDIED, minute=2))

        assert await repository.list_declined(0, 10) == []
        assert await repository.read_declined_count() == 0
