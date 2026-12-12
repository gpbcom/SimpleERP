from __future__ import annotations

import asyncio
from typing import Callable

import pytest

from common_storage_lib.database.exceptions import SEDatabaseRefusedError
from erp_devops.service.request.exceptions import SERequestStatusTransitionError
from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.bases.database import Database
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.request import RequestRepository
from erp_devops.storage.request.status import RequestStatusRepository
from erp_devops.storage.request.vote import RequestVoteRepository
from erp_models.catalogs.request.notice import RequestNoticeCatalog
from erp_models.configuration.request.intake import IntakeConfig
from erp_models.configuration.request.status import RequestStatusConfig
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel
from tests.service.request.status.transactions.failing_notices import FailingNoticeRepository
from tests.support.triage.fixed_clock import FixedClock


class TestAtomicChanges:
    """The tests of the atomicity of the status changes: concurrent changes and failures of the notices."""

    async def test_two_changes_of_status_at_once_are_both_applied_or_the_second_is_refused_by_the_transitions(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, change: Callable
    ) -> None:
        """Check that two concurrent changes are both stored or the second is refused, with a coherent history.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.STUDIED))

        outcomes = await asyncio.gather(
            service.create(change(101, RequestState.PLANNED, release="1.2.0")),
            service.create(change(101, RequestState.DECLINED, reason="Out of scope.")),
            return_exceptions=True,
        )

        history = [item.status for item in await statuses.list(101)]
        refused = [outcome for outcome in outcomes if isinstance(outcome, BaseException)]
        if refused:
            assert all(isinstance(outcome, SERequestStatusTransitionError) for outcome in refused)
            assert history == [RequestState.STUDIED, RequestState.DECLINED]
        else:
            assert history == [RequestState.STUDIED, RequestState.PLANNED, RequestState.DECLINED]
        current = await statuses.read(101)
        assert current is not None
        assert current.status is history[-1]

    async def test_the_current_status_always_matches_the_last_row_of_the_history(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, change: Callable
    ) -> None:
        """Check that the current status of a request equals the last row of its history.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))
        await service.create(change(101, RequestState.PLANNED, release="1.3.0"))

        history = await statuses.list(101)

        assert await statuses.read(101) == history[-1]
        assert [item.release for item in history] == ["1.2.0", "1.3.0"]

    async def test_a_status_change_whose_notices_fail_leaves_nothing_behind(
        self,
        config: RequestStatusConfig,
        intake_config: IntakeConfig,
        database: Database,
        statuses: RequestStatusRepository,
        votes: RequestVoteRepository,
        requests: RequestRepository,
        catalog: RequestNoticeCatalog,
        clock: FixedClock,
        seed: Callable,
        change: Callable,
    ) -> None:
        """Check that a change whose notices are refused raises ``SEDatabaseRefusedError`` and leaves nothing behind.

        Args:
            config (RequestStatusConfig): The configuration of the status service.
            intake_config (IntakeConfig): The intake configuration.
            database (Database): The open database of the test.
            statuses (RequestStatusRepository): The repository of the statuses.
            votes (RequestVoteRepository): The repository of the votes.
            requests (RequestRepository): The repository of the requests.
            catalog (RequestNoticeCatalog): The catalogue of the notice texts.
            clock (FixedClock): The clock the service reads.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        failing = RequestStatusService(
            config,
            intake_config,
            database,
            statuses=FailingNoticeRepository(database),
            votes=votes,
            requests=requests,
            catalog=catalog,
            clock=clock.now,
        )
        await seed("sub-0001", 101)

        with pytest.raises(SEDatabaseRefusedError):
            await failing.create(change(101, RequestState.STUDIED))

        assert await statuses.list(101) == []
        assert await statuses.read(101) is None
        assert await statuses.list(record=RequestStatusRecord.WEBHOOK, request=101) == []
        assert (
            await statuses.list(
                record=RequestStatusRecord.NOTICE,
                company=CompanyId(value="Acme SARL"),
                channel=NoticeChannel.APP,
                offset=0,
                limit=50,
            )
            == []
        )

    async def test_a_study_again_whose_notices_fail_leaves_the_request_declined(
        self,
        config: RequestStatusConfig,
        intake_config: IntakeConfig,
        database: Database,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        votes: RequestVoteRepository,
        requests: RequestRepository,
        catalog: RequestNoticeCatalog,
        clock: FixedClock,
        seed: Callable,
        change: Callable,
    ) -> None:
        """Check that a study again whose notices are refused raises ``SEDatabaseRefusedError`` and keeps the decline.

        Args:
            config (RequestStatusConfig): The configuration of the status service.
            intake_config (IntakeConfig): The intake configuration.
            database (Database): The open database of the test.
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            votes (RequestVoteRepository): The repository of the votes.
            requests (RequestRepository): The repository of the requests.
            catalog (RequestNoticeCatalog): The catalogue of the notice texts.
            clock (FixedClock): The clock the service reads.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.DECLINED, reason="Out of scope."))
        failing = RequestStatusService(
            config,
            intake_config,
            database,
            statuses=FailingNoticeRepository(database),
            votes=votes,
            requests=requests,
            catalog=catalog,
            clock=clock.now,
        )

        with pytest.raises(SEDatabaseRefusedError):
            await failing.study_again(101)

        current = await statuses.read(101)
        assert current is not None
        assert current.status is RequestState.DECLINED
        assert [item.status for item in await statuses.list(101)] == [RequestState.DECLINED]

    async def test_the_declined_requests_are_counted_and_paged(
        self, service: RequestStatusService, seed: Callable, change: Callable
    ) -> None:
        """Check that three declined requests are counted and listed two then one, and a studied request is left out.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        for number in (101, 102, 103):
            await seed(f"sub-{number}", number)
            await service.create(change(number, RequestState.DECLINED, reason="Out of scope."))
        await seed("sub-104", 104)
        await service.create(change(104, RequestState.STUDIED))

        first = await service.list_declined(0, 2)
        second = await service.list_declined(2, 2)

        assert await service.count_declined() == 3
        assert len(first) == 2
        assert len(second) == 1
        assert {item.request for item in first + second} == {101, 102, 103}
