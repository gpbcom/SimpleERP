from __future__ import annotations

from datetime import datetime
from typing import Callable

import pytest

from erp_devops.service.request.exceptions import (
    SERequestStatusFactoryOfferRefusedError,
    SERequestStatusTransitionError,
    SERequestStatusUnknownRequestError,
)
from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.catalogs.request.notice import RequestNoticeCatalog
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.notice.enums import NoticeChannel, NoticeKind
from erp_models.schema.requests.request.intake.enums import IntakeRoute


class TestFactoryOffer:
    """The tests of the offer to build a request in the feature factory."""

    async def test_a_request_of_one_company_is_declined_with_the_reason_of_the_catalogue(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        catalog: RequestNoticeCatalog,
        seed: Callable,
        now: datetime,
    ) -> None:
        """Check that offering the factory declines the request with the reason of the catalogue.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            catalog (RequestNoticeCatalog): The catalogue of the notice texts.
            seed (Callable): The filer of one reported request.
            now (datetime): The current time of the test.
        """
        await seed("sub-0001", 101)

        await service.offer_factory(101)

        [declined] = await statuses.list(101)
        assert declined.status is RequestState.DECLINED
        assert declined.reason == catalog.texts["factory-offer-reason"]
        assert declined.changed_at == now

    async def test_each_reporter_receives_the_offer_on_each_channel_without_a_link(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        catalog: RequestNoticeCatalog,
        seed: Callable,
        now: datetime,
    ) -> None:
        """Check that the offer gives one notice per channel with the catalogue text and no link, the app one stored.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            catalog (RequestNoticeCatalog): The catalogue of the notice texts.
            seed (Callable): The filer of one reported request.
            now (datetime): The current time of the test.
        """
        await seed("sub-0001", 101)

        notices = await service.offer_factory(101)

        assert sorted(item.channel for item in notices) == [NoticeChannel.APP, NoticeChannel.EMAIL]
        for notice in notices:
            assert notice.kind is NoticeKind.FACTORY_OFFER
            assert notice.request == 101
            assert str(notice.company) == "Acme SARL"
            assert notice.reporter == "Ada"
            assert notice.text == catalog.text("factory-offer")
            assert notice.factory_link is None
            assert notice.ai_disclosed is True
            assert notice.created_at == now
        stored = await statuses.list(
            record=RequestStatusRecord.NOTICE,
            company=CompanyId(value="Acme SARL"),
            channel=NoticeChannel.APP,
            offset=0,
            limit=50,
        )
        assert [item for item in stored if item.kind is NoticeKind.FACTORY_OFFER] == [
            item for item in notices if item.channel is NoticeChannel.APP
        ]

    async def test_a_voting_company_that_is_the_reporting_company_does_not_refuse_the_offer(
        self, service: RequestStatusService, seed: Callable, vote: Callable
    ) -> None:
        """Check that a vote of the reporting company itself does not refuse the offer.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            vote (Callable): The caster of one vote.
        """
        await seed("sub-0001", 101)
        await vote(101, "Acme SARL")

        notices = await service.offer_factory(101)

        assert len(notices) == 2

    async def test_a_request_of_two_reporting_companies_is_refused_and_writes_nothing(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable
    ) -> None:
        """Check that a request of two reporting companies raises ``SERequestStatusFactoryOfferRefusedError``.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
        """
        await seed("sub-0001", 101, company="Acme SARL")
        await seed("sub-0002", 101, company="Beta SA")

        with pytest.raises(SERequestStatusFactoryOfferRefusedError):
            await service.offer_factory(101)

        assert await statuses.list(101) == []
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
        assert await statuses.list(record=RequestStatusRecord.WEBHOOK, request=101) == []

    async def test_a_request_with_a_voting_company_other_than_its_reporter_is_refused(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, vote: Callable
    ) -> None:
        """Check that a vote of another company raises ``SERequestStatusFactoryOfferRefusedError`` and writes no status.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            vote (Callable): The caster of one vote.
        """
        await seed("sub-0001", 101)
        await vote(101, "Beta SA")

        with pytest.raises(SERequestStatusFactoryOfferRefusedError):
            await service.offer_factory(101)

        assert await statuses.list(101) == []

    @pytest.mark.parametrize("route", [IntakeRoute.PRIVATE_ADVISORY, IntakeRoute.PERSON])
    async def test_a_request_that_only_a_private_route_filed_is_unknown(
        self, service: RequestStatusService, seed: Callable, route: IntakeRoute
    ) -> None:
        """Check that a request filed through a private or person route raises ``SERequestStatusUnknownRequestError``.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            route (IntakeRoute): The route of the intake.
        """
        await seed("sub-0001", 101, route=route)

        with pytest.raises(SERequestStatusUnknownRequestError):
            await service.offer_factory(101)

    async def test_a_request_nobody_reported_is_unknown(self, service: RequestStatusService) -> None:
        """Check that offering a request nobody reported raises ``SERequestStatusUnknownRequestError``.

        Args:
            service (RequestStatusService): The status service under test.
        """
        with pytest.raises(SERequestStatusUnknownRequestError):
            await service.offer_factory(999)

    async def test_a_shipped_request_cannot_be_offered_to_the_factory(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable, change: Callable
    ) -> None:
        """Check that a shipped request raises ``SERequestStatusTransitionError`` and gets no new status.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
            change (Callable): The builder of one status change.
        """
        await seed("sub-0001", 101)
        await service.create(change(101, RequestState.PLANNED, release="1.2.0"))
        await service.create(change(101, RequestState.SHIPPED, release="1.2.0"))

        with pytest.raises(SERequestStatusTransitionError):
            await service.offer_factory(101)

        assert len(await statuses.list(101)) == 2

    async def test_offering_the_factory_twice_writes_one_set_of_notices(
        self, service: RequestStatusService, statuses: RequestStatusRepository, seed: Callable
    ) -> None:
        """Check that a second offer returns no notice and leaves one status and one offer notice.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            seed (Callable): The filer of one reported request.
        """
        await seed("sub-0001", 101)

        first = await service.offer_factory(101)
        second = await service.offer_factory(101)

        assert len(first) == 2
        assert second == []
        assert len(await statuses.list(101)) == 1
        stored = await statuses.list(
            record=RequestStatusRecord.NOTICE,
            company=CompanyId(value="Acme SARL"),
            channel=NoticeChannel.APP,
            offset=0,
            limit=50,
        )
        assert len([item for item in stored if item.kind is NoticeKind.FACTORY_OFFER]) == 1
