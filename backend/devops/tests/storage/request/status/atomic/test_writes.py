from __future__ import annotations

import asyncio
from typing import Callable

import pytest

from common_storage_lib.database.exceptions import SEDatabaseRefusedError
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.status import RequestStatus


class TestAtomicWrites:
    """The tests of the status writes that run in one transaction."""

    async def stop_after(self, repository: RequestStatusRepository, status: RequestStatus) -> None:
        """Create a status in a transaction, then fail before the transaction ends.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            status (RequestStatus): The status to create.

        Raises:
            RuntimeError: Always, once the status is created.
        """
        async with repository.database.transaction():
            await repository.create(status)
            raise RuntimeError("The transaction stops here.")

    async def write_with_bad_notice(
        self, repository: RequestStatusRepository, status: RequestStatus, notice: RequestNotice
    ) -> None:
        """Create a status and then a notice of an unknown request in one transaction.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            status (RequestStatus): The status to create.
            notice (RequestNotice): The notice to create.
        """
        async with repository.database.transaction():
            await repository.create(status)
            await repository.create_notices([notice])

    async def test_the_current_status_and_its_history_are_written_together_or_not_at_all(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that a transaction that fails leaves neither the current status nor its history.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        with pytest.raises(RuntimeError):
            await self.stop_after(repository, a_status())

        assert await repository.read(7) is None
        assert await repository.list(7) == []

    async def test_a_committed_transaction_keeps_the_status_and_its_notices(
        self,
        repository: RequestStatusRepository,
        a_status: Callable[..., RequestStatus],
        a_notice: Callable[..., RequestNotice],
    ) -> None:
        """Check that a committed transaction keeps the status and one history entry.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
            a_notice (Callable[..., RequestNotice]): The builder of request notices.
        """
        async with repository.database.transaction():
            await repository.create(a_status(status=RequestState.STUDIED))
            await repository.create_notices([a_notice()])

        assert (await repository.read(7)) == a_status(status=RequestState.STUDIED)
        assert len(await repository.list(7)) == 1

    async def test_a_status_change_whose_notices_are_refused_leaves_nothing_behind(
        self,
        repository: RequestStatusRepository,
        a_status: Callable[..., RequestStatus],
        a_notice: Callable[..., RequestNotice],
    ) -> None:
        """Check that notices refused by the database roll the status back, leaving no status and no history.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
            a_notice (Callable[..., RequestNotice]): The builder of request notices.
        """
        with pytest.raises(SEDatabaseRefusedError):
            await self.write_with_bad_notice(repository, a_status(status=RequestState.STUDIED), a_notice(request=999))

        assert await repository.read(7) is None
        assert await repository.list(7) == []

    async def test_two_changes_at_once_are_both_stored_and_the_current_one_is_the_last_of_the_history(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that two changes made at once are both kept, and that the current status is the last of the history.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        await asyncio.gather(
            repository.create(a_status(status=RequestState.STUDIED, minute=1)),
            repository.create(a_status(status=RequestState.PLANNED, release="1.0.0", minute=2)),
        )

        history = await repository.list(7)

        assert len(history) == 2
        assert await repository.read(7) == history[-1]
