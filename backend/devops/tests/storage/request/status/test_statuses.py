from __future__ import annotations

from pathlib import Path
from typing import Callable

from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.records.request.enums import RequestState
from erp_models.records.request.status import RequestStatus


class TestRequestStatuses:
    async def test_a_new_status_change_is_returned_as_given(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        assert await repository.create(a_status()) == a_status()

    async def test_the_last_change_of_a_request_is_read(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        await repository.create(a_status(status=RequestState.RECEIVED, minute=0))
        await repository.create(a_status(status=RequestState.STUDIED, minute=1))

        assert await repository.read(7) == a_status(status=RequestState.STUDIED, minute=1)

    async def test_a_request_without_change_reads_as_none(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        await repository.create(a_status(request=8))

        assert await repository.read(7) is None

    async def test_a_missing_file_reads_as_empty(self, repository: RequestStatusRepository) -> None:
        assert await repository.list(7) == []
        assert await repository.list_latest() == []

    async def test_the_history_of_a_request_is_listed_oldest_first(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        await repository.create(a_status(status=RequestState.RECEIVED, minute=0))
        await repository.create(a_status(request=8, minute=1))
        await repository.create(a_status(status=RequestState.STUDIED, minute=2))
        await repository.create(a_status(status=RequestState.PLANNED, release="1.0.0", minute=3))

        history = await repository.list(7)

        assert [item.status for item in history] == [RequestState.RECEIVED, RequestState.STUDIED, RequestState.PLANNED]

    async def test_the_latest_changes_are_listed_most_recent_first_then_by_request_number(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        await repository.create(a_status(request=9, minute=0))
        await repository.create(a_status(request=7, minute=5))
        await repository.create(a_status(request=8, minute=5))
        await repository.create(a_status(request=9, status=RequestState.SHIPPED, release="1.0.0", minute=2))

        latest = await repository.list_latest()

        assert [(item.request, item.status) for item in latest] == [
            (7, RequestState.RECEIVED),
            (8, RequestState.RECEIVED),
            (9, RequestState.SHIPPED),
        ]

    async def test_every_change_is_appended_as_one_json_line(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus], statuses_path: Path
    ) -> None:
        await repository.create(a_status())
        await repository.create(a_status(minute=1))

        assert len(statuses_path.read_text(encoding="utf-8").splitlines()) == 2
