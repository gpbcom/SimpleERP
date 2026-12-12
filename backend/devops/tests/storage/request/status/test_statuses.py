from __future__ import annotations

from typing import Callable

from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.records.request.enums import RequestState
from erp_models.records.request.status import RequestStatus


class TestRequestStatuses:
    """The tests of the statuses that ``RequestStatusRepository`` stores and reads."""

    async def test_a_new_status_change_is_returned_as_given(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that a created status change is returned as given.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        assert await repository.create(a_status()) == a_status()

    async def test_the_last_change_of_a_request_is_read(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that reading a request gives its last status change.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(status=RequestState.RECEIVED, minute=0))
        await repository.create(a_status(status=RequestState.STUDIED, minute=1))

        assert await repository.read(7) == a_status(status=RequestState.STUDIED, minute=1)

    async def test_the_last_change_read_for_update_is_the_one_read(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that the status read for update in a transaction is the last change.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(status=RequestState.RECEIVED, minute=0))
        await repository.create(a_status(status=RequestState.STUDIED, minute=1))

        async with repository.database.transaction():
            locked = await repository.read(7, for_update=True)

        assert locked == await repository.read(7)

    async def test_a_request_without_change_reads_as_none(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that a request with no change reads as ``None``, whatever the other requests hold.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(request=8))

        assert await repository.read(7) is None

    async def test_a_request_without_change_has_no_history(self, repository: RequestStatusRepository) -> None:
        """Check that a request with no change has an empty history.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
        """
        assert await repository.list(7) == []

    async def test_the_history_of_a_request_is_listed_oldest_first(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that the history of a request is listed oldest first, the other requests left out.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(status=RequestState.RECEIVED, minute=0))
        await repository.create(a_status(request=8, minute=1))
        await repository.create(a_status(status=RequestState.STUDIED, minute=2))
        await repository.create(a_status(status=RequestState.PLANNED, release="1.0.0", minute=3))

        history = await repository.list(7)

        assert [item.status for item in history] == [RequestState.RECEIVED, RequestState.STUDIED, RequestState.PLANNED]

    async def test_the_current_status_is_the_last_row_of_the_history(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that the current status is the last row of the history, which keeps every release.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await repository.create(a_status(status=RequestState.RECEIVED, minute=0))
        await repository.create(a_status(status=RequestState.PLANNED, release="1.0.0", minute=1))
        await repository.create(a_status(status=RequestState.PLANNED, release="1.1.0", minute=2))

        history = await repository.list(7)

        assert await repository.read(7) == history[-1]
        assert [item.release for item in history] == [None, "1.0.0", "1.1.0"]
