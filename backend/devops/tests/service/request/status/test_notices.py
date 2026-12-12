from __future__ import annotations

import logging
from datetime import datetime
from pathlib import Path
from typing import Callable, List

import pytest

from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.catalogs.request.notice import RequestNoticeCatalog
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.records.request.notice.notice import RequestNotice
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.webhook.enums import WebhookEvent
from erp_models.schema.requests.request.intake.enums import IntakeRoute


class TestNotices:
    """The tests of the notices and webhooks that the status changes write for the reporters and the voters."""

    def test_the_catalogue_of_the_service_loads_as_a_request_notice_catalogue(self) -> None:
        """Check that the notice catalogue of the service loads with its eight texts and an AI disclosure."""
        path = Path(__file__).resolve().parents[4] / "conf" / "catalogs" / "request-notices.yaml"

        catalog = RequestNoticeCatalog.load(path)

        assert isinstance(catalog, RequestNoticeCatalog)
        assert set(catalog.texts) == {
            "received",
            "studied",
            "planned",
            "shipped",
            "declined",
            "studied-again",
            "factory-offer",
            "factory-offer-reason",
        }
        assert catalog.ai_disclosure

    async def notices_of(self, statuses: RequestStatusRepository, company: str) -> List[RequestNotice]:
        """Read the notices of a company on the app and email channels.

        Args:
            statuses (RequestStatusRepository): The repository of the statuses.
            company (str): The company read.

        Returns:
            List[RequestNotice]: The notices of both channels.
        """
        found: List[RequestNotice] = []
        for channel in (NoticeChannel.APP, NoticeChannel.EMAIL):
            found.extend(
                await statuses.list(
                    record=RequestStatusRecord.NOTICE,
                    company=CompanyId(value=company),
                    channel=channel,
                    offset=0,
                    limit=50,
                )
            )
        return found

    async def test_a_status_change_notifies_the_reporter_in_the_app_and_by_email_in_plain_words(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        catalog: RequestNoticeCatalog,
        seed: Callable,
        change: Callable,
        now: datetime,
    ) -> None:
        """Check that a change to planned gives the reporter one notice per channel with its text, release and AI flag.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            catalog (RequestNoticeCatalog): The catalogue of the notice texts.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
            now (datetime): The current time of the test.
        """
        await seed("sub-0001", 101)

        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))

        for channel in (NoticeChannel.APP, NoticeChannel.EMAIL):
            [notice] = await statuses.list(
                record=RequestStatusRecord.NOTICE,
                company=CompanyId(value="Acme SARL"),
                channel=channel,
                offset=0,
                limit=50,
            )
            assert notice.request == 101
            assert notice.reporter == "Ada"
            assert notice.kind is NoticeKind.STATUS_CHANGED
            assert notice.status is RequestState.PLANNED
            assert notice.release == "1.2.0"
            assert notice.text == catalog.text("planned", "1.2.0", None)
            assert notice.ai_disclosed is True
            assert notice.created_at == now

    async def test_a_planned_request_shows_its_release_in_the_notice(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, change: Callable
    ) -> None:
        """Check that the notice of a planned request names its release.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)

        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))

        [notice] = await statuses.list(
            record=RequestStatusRecord.NOTICE,
            company=CompanyId(value="Acme SARL"),
            channel=NoticeChannel.APP,
            offset=0,
            limit=50,
        )
        assert "1.2.0" in notice.text

    async def test_a_declined_request_shows_its_reason_in_the_notice(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        catalog: RequestNoticeCatalog,
        seed: Callable,
        change: Callable,
    ) -> None:
        """Check that the notice of a declined request holds its reason and the catalogue text.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            catalog (RequestNoticeCatalog): The catalogue of the notice texts.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)

        await service.create(change(101, RequestState.DECLINED, reason="Out of scope."))

        [notice] = await statuses.list(
            record=RequestStatusRecord.NOTICE,
            company=CompanyId(value="Acme SARL"),
            channel=NoticeChannel.EMAIL,
            offset=0,
            limit=50,
        )
        assert notice.reason == "Out of scope."
        assert notice.text == catalog.text("declined", None, "Out of scope.")
        assert "Out of scope." in notice.text

    async def test_the_notice_ends_with_the_disclosure_that_an_ai_wrote_it(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        catalog: RequestNoticeCatalog,
        seed: Callable,
        change: Callable,
    ) -> None:
        """Check that each notice ends with the AI disclosure of the catalogue.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            catalog (RequestNoticeCatalog): The catalogue of the notice texts.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)

        await service.create(change(101, RequestState.STUDIED))

        notices = await self.notices_of(statuses, "Acme SARL")
        assert len(notices) == 2
        assert all(notice.text.endswith(catalog.ai_disclosure) for notice in notices)

    async def test_every_reporter_of_the_request_is_told_on_each_channel(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, change: Callable
    ) -> None:
        """Check that every reporting company gets two notices and a company of another request gets none.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101, company="Acme SARL")
        await seed("sub-0002", 101, company="Beta SA")
        await seed("sub-0003", 102, company="Gamma SA")

        await service.create(change(101, RequestState.STUDIED))

        assert len(await self.notices_of(statuses, "Acme SARL")) == 2
        assert len(await self.notices_of(statuses, "Beta SA")) == 2
        assert await self.notices_of(statuses, "Gamma SA") == []

    @pytest.mark.parametrize("route", [IntakeRoute.PRIVATE_ADVISORY, IntakeRoute.PERSON])
    async def test_a_reporter_of_a_private_route_is_never_told(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        change: Callable,
        route: IntakeRoute,
    ) -> None:
        """Check that a reporter who filed through a private or person route gets no notice and no webhook.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
            route (IntakeRoute): The route of the intake.
        """
        await seed("sub-0001", 101)
        await seed("sub-0002", 101, company="Beta SA", route=route)

        await service.create(change(101, RequestState.STUDIED))

        assert await self.notices_of(statuses, "Beta SA") == []
        assert [str(item.company) for item in await statuses.list(record=RequestStatusRecord.WEBHOOK, request=101)] == [
            "Acme SARL"
        ]

    async def test_a_status_change_writes_one_webhook_for_each_reporting_company(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        change: Callable,
        changed_at: datetime,
    ) -> None:
        """Check that a change writes one webhook per reporting company with the event, status, reason and time.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
            changed_at (datetime): The time of the changes.
        """
        await seed("sub-0001", 101, company="Acme SARL")
        await seed("sub-0002", 101, company="Acme SARL")
        await seed("sub-0003", 101, company="Beta SA")

        await service.create(change(101, RequestState.DECLINED, reason="Out of scope."))

        webhooks = await statuses.list(record=RequestStatusRecord.WEBHOOK, request=101)
        assert sorted(str(item.company) for item in webhooks) == ["Acme SARL", "Beta SA"]
        for webhook in webhooks:
            assert webhook.event is WebhookEvent.REQUEST_STATUS_CHANGED
            assert webhook.request == 101
            assert webhook.status is RequestState.DECLINED
            assert webhook.reason == "Out of scope."
            assert webhook.occurred_at == changed_at

    async def test_a_shipped_request_tells_the_owner_as_shipped_and_the_voters_without_a_reporter(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        catalog: RequestNoticeCatalog,
        seed: Callable,
        vote: Callable,
        change: Callable,
        now: datetime,
    ) -> None:
        """Check that shipping tells the reporter and the voter on each channel, the voter without a reporter name.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            catalog (RequestNoticeCatalog): The catalogue of the notice texts.
            seed (Callable): The filer of one reported request.
            vote (Callable): The caster of one vote.
            change (Callable): The builder of one status change.
            now (datetime): The current time of the test.
        """
        await seed("sub-0001", 101)
        await vote(101, "Beta SA")
        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))

        await service.create(change(101, RequestState.SHIPPED, release="1.2.0"))

        owner = [item for item in await self.notices_of(statuses, "Acme SARL") if item.status is RequestState.SHIPPED]
        voter = await self.notices_of(statuses, "Beta SA")
        assert sorted(item.channel for item in owner) == [NoticeChannel.APP, NoticeChannel.EMAIL]
        assert all(item.kind is NoticeKind.SHIPPED and item.reporter == "Ada" for item in owner)
        assert sorted(item.channel for item in voter) == [NoticeChannel.APP, NoticeChannel.EMAIL]
        for notice in voter:
            assert notice.kind is NoticeKind.SHIPPED
            assert notice.reporter is None
            assert notice.release == "1.2.0"
            assert notice.text == catalog.text("shipped", "1.2.0")
            assert notice.ai_disclosed is True
            assert notice.created_at == now

    async def test_a_withdrawn_vote_is_not_told_that_the_request_shipped(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        vote: Callable,
        change: Callable,
    ) -> None:
        """Check that a company whose vote was withdrawn gets no notice when the request ships.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            vote (Callable): The caster of one vote.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await vote(101, "Beta SA", VoteState.WITHDRAWN)
        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))

        await service.create(change(101, RequestState.SHIPPED, release="1.2.0"))

        assert await self.notices_of(statuses, "Beta SA") == []

    async def test_a_request_that_is_not_shipped_does_not_tell_the_voters(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        vote: Callable,
        change: Callable,
    ) -> None:
        """Check that planning a request tells no voting company.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            vote (Callable): The caster of one vote.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await vote(101, "Beta SA")

        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))

        assert await self.notices_of(statuses, "Beta SA") == []

    async def test_a_declined_request_studied_again_tells_the_voters(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        catalog: RequestNoticeCatalog,
        seed: Callable,
        vote: Callable,
        change: Callable,
    ) -> None:
        """Check that studying a declined request again tells the voter on each channel with the studied-again text.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            catalog (RequestNoticeCatalog): The catalogue of the notice texts.
            seed (Callable): The filer of one reported request.
            vote (Callable): The caster of one vote.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await vote(101, "Beta SA")
        await service.create(change(101, RequestState.DECLINED, reason="Out of scope."))

        await service.create(change(101, RequestState.STUDIED))

        voter = await self.notices_of(statuses, "Beta SA")
        assert sorted(item.channel for item in voter) == [NoticeChannel.APP, NoticeChannel.EMAIL]
        for notice in voter:
            assert notice.kind is NoticeKind.STUDIED_AGAIN
            assert notice.reporter is None
            assert notice.text == catalog.text("studied-again")

    async def test_a_request_studied_for_the_first_time_does_not_tell_the_voters(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        vote: Callable,
        change: Callable,
    ) -> None:
        """Check that a first ``studied`` change tells no voting company.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            vote (Callable): The caster of one vote.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await vote(101, "Beta SA")

        await service.create(change(101, RequestState.STUDIED))

        assert await self.notices_of(statuses, "Beta SA") == []

    async def test_no_company_person_reason_or_title_is_logged(
        self,
        service: RequestStatusService,
        seed: Callable,
        vote: Callable,
        change: Callable,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Check that no log line holds a company, a reporter, a reason or a title.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            vote (Callable): The caster of one vote.
            change (Callable): The builder of one status change.
            caplog (pytest.LogCaptureFixture): The captured logs.
        """
        await seed("sub-0001", 101)
        await vote(101, "Beta SA")

        with caplog.at_level(logging.DEBUG):
            await service.create(change(101, RequestState.DECLINED, reason="Secret reason."))
            await service.create(change(101, RequestState.STUDIED))

        for private in ("Acme SARL", "Beta SA", "Ada", "Secret reason.", "Export fails"):
            assert private not in caplog.text
