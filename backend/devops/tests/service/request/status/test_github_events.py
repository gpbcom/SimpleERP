from __future__ import annotations

import logging
from datetime import datetime
from typing import Callable, Optional, Union

import pytest

from erp_devops.service.request.exceptions import SERequestStatusReasonMissingError
from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel
from erp_models.schema.requests.request.intake.enums import GithubEventAction, GithubStateReason, IntakeRoute
from erp_models.schema.requests.request.intake.github_event import GithubRequestEvent


class TestGithubEvents:
    def event(
        self,
        occurred_at: datetime,
        action: GithubEventAction,
        request: Optional[int] = 101,
        **fields: Optional[Union[str, GithubStateReason]],
    ) -> GithubRequestEvent:
        return GithubRequestEvent(action=action, request=request, occurred_at=occurred_at, **fields)

    async def test_an_opened_issue_gives_a_received_change_with_its_title_and_date(
        self, service: RequestStatusService, seed: Callable, changed_at: datetime
    ) -> None:
        await seed("sub-0001", 101)

        changes = await service.record(self.event(changed_at, GithubEventAction.OPENED, title="Export fails"))

        assert [(item.request, item.status, item.title, item.changed_at) for item in changes] == [
            (101, RequestState.RECEIVED, "Export fails", changed_at)
        ]

    async def test_the_studied_label_gives_a_studied_change(
        self, service: RequestStatusService, seed: Callable, changed_at: datetime
    ) -> None:
        await seed("sub-0001", 101)

        changes = await service.record(self.event(changed_at, GithubEventAction.LABELED, label="studied"))

        assert [item.status for item in changes] == [RequestState.STUDIED]

    @pytest.mark.parametrize("label", ["bug", "good first issue", "Studied-later"])
    async def test_any_other_label_gives_nothing(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        changed_at: datetime,
        label: str,
    ) -> None:
        await seed("sub-0001", 101)

        changes = await service.record(self.event(changed_at, GithubEventAction.LABELED, label=label))

        assert changes == []
        assert await statuses.list(101) == []

    @pytest.mark.parametrize("milestone", ["1.2.0", "v1.2.0"])
    async def test_a_release_milestone_gives_a_planned_change_with_its_release(
        self, service: RequestStatusService, seed: Callable, changed_at: datetime, milestone: str
    ) -> None:
        await seed("sub-0001", 101)

        changes = await service.record(self.event(changed_at, GithubEventAction.MILESTONED, milestone=milestone))

        assert [(item.status, item.release) for item in changes] == [(RequestState.PLANNED, "1.2.0")]

    @pytest.mark.parametrize("milestone", ["Backlog", "v1.2", "vv1.2.0", "next release"])
    async def test_a_milestone_that_is_not_a_release_gives_nothing(
        self, service: RequestStatusService, seed: Callable, changed_at: datetime, milestone: str
    ) -> None:
        await seed("sub-0001", 101)

        changes = await service.record(self.event(changed_at, GithubEventAction.MILESTONED, milestone=milestone))

        assert changes == []

    async def test_an_issue_closed_as_not_planned_gives_a_declined_change_with_its_reason(
        self, service: RequestStatusService, seed: Callable, changed_at: datetime
    ) -> None:
        await seed("sub-0001", 101)

        changes = await service.record(
            self.event(
                changed_at, GithubEventAction.CLOSED, state_reason=GithubStateReason.NOT_PLANNED, reason="Out of scope."
            )
        )

        assert [(item.status, item.reason) for item in changes] == [(RequestState.DECLINED, "Out of scope.")]

    async def test_an_issue_closed_as_not_planned_without_a_reason_is_refused(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, changed_at: datetime
    ) -> None:
        await seed("sub-0001", 101)

        with pytest.raises(SERequestStatusReasonMissingError):
            await service.record(
                self.event(changed_at, GithubEventAction.CLOSED, state_reason=GithubStateReason.NOT_PLANNED)
            )

        assert await statuses.list(101) == []

    @pytest.mark.parametrize("state_reason", [GithubStateReason.COMPLETED, None])
    async def test_any_other_closing_gives_nothing(
        self,
        service: RequestStatusService,
        seed: Callable,
        changed_at: datetime,
        state_reason: Optional[GithubStateReason],
    ) -> None:
        await seed("sub-0001", 101)

        changes = await service.record(
            self.event(changed_at, GithubEventAction.CLOSED, state_reason=state_reason, reason="Done elsewhere.")
        )

        assert changes == []

    async def test_a_published_release_ships_every_request_planned_for_it(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, changed_at: datetime
    ) -> None:
        for number in range(101, 105):
            await seed(f"sub-{number}", number)
        for number, release in ((101, "1.2.0"), (102, "1.3.0"), (103, "1.2.0")):
            await service.record(self.event(changed_at, GithubEventAction.MILESTONED, number, milestone=release))
        await service.record(self.event(changed_at, GithubEventAction.OPENED, 104))

        changes = await service.record(self.event(changed_at, GithubEventAction.PUBLISHED, None, release="v1.2.0"))

        assert sorted((item.request, item.status, item.release) for item in changes) == [
            (101, RequestState.SHIPPED, "1.2.0"),
            (103, RequestState.SHIPPED, "1.2.0"),
        ]
        assert (await service.get(102)).status is RequestState.PLANNED
        assert (await service.get(104)).status is RequestState.RECEIVED
        assert [item.status for item in await statuses.list(101)] == [RequestState.PLANNED, RequestState.SHIPPED]

    async def test_a_published_release_that_no_request_waits_for_gives_nothing(
        self, service: RequestStatusService, seed: Callable, changed_at: datetime
    ) -> None:
        await seed("sub-0001", 101)

        assert await service.record(self.event(changed_at, GithubEventAction.PUBLISHED, None, release="9.9.9")) == []

    async def test_the_same_event_sent_twice_writes_nothing_the_second_time(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, changed_at: datetime
    ) -> None:
        await seed("sub-0001", 101)
        event = self.event(changed_at, GithubEventAction.MILESTONED, milestone="1.2.0")
        await service.record(event)
        written = await statuses.list(101)
        notices = await statuses.list_notices(CompanyId(value="Acme SARL"), NoticeChannel.APP)

        await service.record(event)

        assert await statuses.list(101) == written
        assert await statuses.list_notices(CompanyId(value="Acme SARL"), NoticeChannel.APP) == notices
        assert len(await statuses.list_webhooks(101)) == 1

    async def test_an_issue_that_no_reporter_filed_is_skipped_with_a_debug_log(
        self, service: RequestStatusService, changed_at: datetime, caplog: pytest.LogCaptureFixture
    ) -> None:
        with caplog.at_level(logging.DEBUG):
            changes = await service.record(self.event(changed_at, GithubEventAction.OPENED, 999))

        assert changes == []
        assert any(item.levelno == logging.DEBUG and "999" in item.getMessage() for item in caplog.records)
        assert not any(item.levelno >= logging.WARNING for item in caplog.records)

    @pytest.mark.parametrize("route", [IntakeRoute.PRIVATE_ADVISORY, IntakeRoute.PERSON])
    async def test_an_issue_of_a_private_route_is_never_read(
        self, service: RequestStatusService, seed: Callable, changed_at: datetime, route: IntakeRoute
    ) -> None:
        await seed("sub-0001", 101, route=route)

        assert await service.record(self.event(changed_at, GithubEventAction.OPENED)) == []
        assert await service.get(101) is None

    async def test_a_change_outside_the_table_is_skipped_with_a_warning_and_never_raises(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        changed_at: datetime,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        await seed("sub-0001", 101)
        await service.record(self.event(changed_at, GithubEventAction.MILESTONED, milestone="1.2.0"))
        await service.record(self.event(changed_at, GithubEventAction.PUBLISHED, None, release="1.2.0"))

        with caplog.at_level(logging.DEBUG):
            changes = await service.record(self.event(changed_at, GithubEventAction.OPENED))

        assert changes == []
        assert any(item.levelno == logging.WARNING for item in caplog.records)
        assert [item.status for item in await statuses.list(101)] == [RequestState.PLANNED, RequestState.SHIPPED]
