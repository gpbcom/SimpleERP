from __future__ import annotations

from datetime import datetime
from typing import Callable, Dict, List, Tuple

import pytest

from erp_devops.service.request.exceptions import (
    SERequestStatusTransitionError,
    SERequestStatusUnknownRequestError,
)
from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel
from erp_models.records.request.status import RequestStatus
from erp_models.schema.requests.request.intake.enums import IntakeRoute


class TestChanges:
    HISTORIES: Dict[RequestState, List[Tuple[RequestState, str, str]]] = {
        RequestState.RECEIVED: [],
        RequestState.STUDIED: [(RequestState.STUDIED, "", "")],
        RequestState.PLANNED: [(RequestState.PLANNED, "1.2.0", "")],
        RequestState.DECLINED: [(RequestState.DECLINED, "", "Not for now.")],
        RequestState.SHIPPED: [(RequestState.PLANNED, "1.2.0", ""), (RequestState.SHIPPED, "1.2.0", "")],
    }

    def target(self, change: Callable[..., RequestStatus], status: RequestState) -> RequestStatus:
        match status:
            case RequestState.PLANNED:
                return change(101, status, release="1.3.0")
            case RequestState.SHIPPED:
                return change(101, status, release="1.2.0")
            case RequestState.DECLINED:
                return change(101, status, reason="Out of scope.")
            case _:
                return change(101, status)

    def test_the_transitions_table_is_the_one_of_the_specification(self) -> None:
        assert RequestStatusService.TRANSITIONS == {
            RequestState.RECEIVED: (RequestState.STUDIED, RequestState.PLANNED, RequestState.DECLINED),
            RequestState.STUDIED: (RequestState.PLANNED, RequestState.DECLINED),
            RequestState.PLANNED: (RequestState.PLANNED, RequestState.SHIPPED, RequestState.DECLINED),
            RequestState.DECLINED: (RequestState.STUDIED,),
            RequestState.SHIPPED: (),
        }

    async def reach(
        self, statuses: RequestStatusRepository, change: Callable[..., RequestStatus], current: RequestState
    ) -> None:
        for status, release, reason in self.HISTORIES[current]:
            await statuses.create(change(101, status, release=release or None, reason=reason or None))

    async def test_a_first_received_change_is_recorded_for_a_reported_request(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, change: Callable
    ) -> None:
        await seed("sub-0001", 101)

        stored = await service.create(change(101, RequestState.RECEIVED))

        assert stored.status is RequestState.RECEIVED
        assert await statuses.list(101) == [stored]
        assert await service.get(101) == stored

    @pytest.mark.parametrize("route", [IntakeRoute.PRIVATE_ADVISORY, IntakeRoute.PERSON])
    async def test_a_request_that_no_public_reporter_filed_is_unknown(
        self, service: RequestStatusService, seed: Callable, change: Callable, route: IntakeRoute
    ) -> None:
        await seed("sub-0001", 101, route=route)

        with pytest.raises(SERequestStatusUnknownRequestError):
            await service.create(change(101, RequestState.RECEIVED))

    async def test_a_request_without_any_record_is_unknown(
        self, service: RequestStatusService, change: Callable
    ) -> None:
        with pytest.raises(SERequestStatusUnknownRequestError):
            await service.create(change(999, RequestState.RECEIVED))

    @pytest.mark.parametrize(
        ("current", "wanted"),
        [
            (RequestState.RECEIVED, RequestState.STUDIED),
            (RequestState.RECEIVED, RequestState.PLANNED),
            (RequestState.RECEIVED, RequestState.DECLINED),
            (RequestState.STUDIED, RequestState.PLANNED),
            (RequestState.STUDIED, RequestState.DECLINED),
            (RequestState.PLANNED, RequestState.PLANNED),
            (RequestState.PLANNED, RequestState.SHIPPED),
            (RequestState.PLANNED, RequestState.DECLINED),
            (RequestState.DECLINED, RequestState.STUDIED),
        ],
    )
    async def test_a_change_the_table_allows_is_recorded(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        change: Callable,
        current: RequestState,
        wanted: RequestState,
    ) -> None:
        await seed("sub-0001", 101)
        await self.reach(statuses, change, current)

        stored = await service.create(self.target(change, wanted))

        assert stored.status is wanted
        assert (await service.get(101)) == stored

    @pytest.mark.parametrize(
        ("current", "wanted"),
        [
            (RequestState.RECEIVED, RequestState.SHIPPED),
            (RequestState.STUDIED, RequestState.RECEIVED),
            (RequestState.STUDIED, RequestState.SHIPPED),
            (RequestState.PLANNED, RequestState.RECEIVED),
            (RequestState.PLANNED, RequestState.STUDIED),
            (RequestState.DECLINED, RequestState.PLANNED),
            (RequestState.DECLINED, RequestState.SHIPPED),
            (RequestState.SHIPPED, RequestState.RECEIVED),
            (RequestState.SHIPPED, RequestState.STUDIED),
            (RequestState.SHIPPED, RequestState.PLANNED),
            (RequestState.SHIPPED, RequestState.DECLINED),
        ],
    )
    async def test_a_jump_the_table_does_not_allow_is_refused_and_writes_nothing(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        change: Callable,
        current: RequestState,
        wanted: RequestState,
    ) -> None:
        await seed("sub-0001", 101)
        await self.reach(statuses, change, current)
        before = await statuses.list(101)

        with pytest.raises(SERequestStatusTransitionError):
            await service.create(self.target(change, wanted))

        assert await statuses.list(101) == before
        assert await statuses.list_webhooks(101) == []

    @pytest.mark.parametrize("wanted", [RequestState.PLANNED, RequestState.SHIPPED])
    async def test_the_same_status_and_release_again_returns_the_last_change_and_writes_nothing(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        change: Callable,
        wanted: RequestState,
    ) -> None:
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))
        if wanted is RequestState.SHIPPED:
            await service.create(change(101, RequestState.SHIPPED, release="1.2.0"))
        first = await service.get(101)
        changes = await statuses.list(101)
        notices = await statuses.list_notices(CompanyId(value="Acme SARL"), NoticeChannel.APP)
        webhooks = await statuses.list_webhooks(101)

        again = await service.create(change(101, wanted, release="1.2.0"))

        assert again == first
        assert await statuses.list(101) == changes
        assert await statuses.list_notices(CompanyId(value="Acme SARL"), NoticeChannel.APP) == notices
        assert await statuses.list_webhooks(101) == webhooks

    async def test_a_planned_change_with_another_release_is_a_new_change(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, change: Callable
    ) -> None:
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))

        await service.create(change(101, RequestState.PLANNED, release="1.3.0"))

        assert [item.release for item in await statuses.list(101)] == ["1.2.0", "1.3.0"]

    async def test_a_change_without_a_title_takes_the_title_of_the_last_change(
        self, service: RequestStatusService, seed: Callable, change: Callable
    ) -> None:
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.RECEIVED, title="Export fails"))

        stored = await service.create(change(101, RequestState.STUDIED, title=None))

        assert stored.title == "Export fails"

    async def test_a_request_without_a_change_has_no_status(self, service: RequestStatusService) -> None:
        assert await service.get(101) is None

    async def test_a_declined_request_is_studied_again(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        change: Callable,
        now: datetime,
    ) -> None:
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.DECLINED, reason="Out of scope."))

        stored = await service.study_again(101)

        assert stored.status is RequestState.STUDIED
        assert stored.changed_at == now
        assert [item.status for item in await statuses.list(101)] == [RequestState.DECLINED, RequestState.STUDIED]

    async def test_the_declined_requests_come_most_recently_changed_first(
        self, service: RequestStatusService, seed: Callable, change: Callable, changed_at: datetime
    ) -> None:
        await seed("sub-0001", 101)
        await seed("sub-0002", 102)
        await seed("sub-0003", 103)
        await service.create(change(101, RequestState.DECLINED, reason="Out of scope."))
        await service.create(
            RequestStatus(
                request=102,
                status=RequestState.DECLINED,
                reason="Too early.",
                title="Other",
                changed_at=changed_at.replace(day=29),
            )
        )
        await service.create(change(103, RequestState.STUDIED))

        declined = await service.list_declined()

        assert [item.request for item in declined] == [101, 102]
        assert all(item.status is RequestState.DECLINED for item in declined)

    async def test_a_study_that_is_declined_then_studied_again_leaves_no_declined_request(
        self, service: RequestStatusService, seed: Callable, change: Callable
    ) -> None:
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.DECLINED, reason="Out of scope."))
        await service.study_again(101)

        assert await service.list_declined() == []

    async def test_updating_a_status_is_not_supported(self, service: RequestStatusService) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await service.update(101, NoPayload())

    async def test_deleting_a_status_is_not_supported(self, service: RequestStatusService) -> None:
        with pytest.raises(SEOperationNotSupportedError):
            await service.delete(101)
