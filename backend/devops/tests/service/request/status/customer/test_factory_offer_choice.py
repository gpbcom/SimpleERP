from __future__ import annotations

from datetime import datetime, timedelta
from typing import Callable

import pytest

from erp_devops.service.exceptions import SEReadNotFoundError
from erp_devops.service.request.exceptions import SERequestStatusOfferChoiceMadeError
from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.catalogs.request.notice import RequestNoticeCatalog
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.offer.enums import OfferChoice
from erp_models.schema.requests.request.request.offer_choosing import OfferChoosing
from tests.support.triage.fixed_clock import FixedClock


class TestFactoryOfferChoice:
    """The tests of the reading of the factory offer by a company, and of the choice it makes on it."""

    async def test_the_offer_reads_back_from_the_notice_with_no_price_and_no_link(
        self, service: RequestStatusService, catalog: RequestNoticeCatalog, offered: int, now: datetime
    ) -> None:
        """Check that the offer reads back with the catalogue text and time, and no choice, link or price.

        Args:
            service (RequestStatusService): The status service under test.
            catalog (RequestNoticeCatalog): The catalogue of the notice texts.
            offered (int): The request that holds an offer.
            now (datetime): The current time of the test.
        """
        offer = await service.get_factory_offer(CompanyId(value="Acme SARL"), offered)

        assert offer.request == offered
        assert offer.text == catalog.text("factory-offer")
        assert offer.offered_at == now
        assert offer.factory_link is None
        assert offer.choice is None
        assert offer.chosen_at is None
        assert "price" not in offer.model_dump(mode="json")

    @pytest.mark.parametrize("choice", [OfferChoice.ACCEPTED, OfferChoice.DECLINED])
    async def test_a_choice_is_recorded_and_the_offer_reads_back_with_it(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        clock: FixedClock,
        offered: int,
        choice: OfferChoice,
    ) -> None:
        """Check that an accepted or declined choice is returned, stored with the clock time and read back.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            clock (FixedClock): The clock the service reads.
            offered (int): The request that holds an offer.
            choice (OfferChoice): The choice made.
        """
        clock.moment = clock.moment + timedelta(hours=2)

        chosen = await service.choose_factory_offer(CompanyId(value="Acme SARL"), offered, OfferChoosing(choice=choice))

        assert chosen.choice is choice
        assert chosen.chosen_at == clock.moment
        assert chosen.factory_link is None
        assert await service.get_factory_offer(CompanyId(value="Acme SARL"), offered) == chosen
        stored = await statuses.read(
            record=RequestStatusRecord.OFFER_CHOICE, request=offered, company=CompanyId(value="Acme SARL")
        )
        assert stored is not None
        assert stored.choice is choice
        assert stored.chosen_at == clock.moment

    @pytest.mark.parametrize("second", [OfferChoice.ACCEPTED, OfferChoice.DECLINED])
    async def test_a_second_choice_is_refused_and_the_first_one_stays(
        self, service: RequestStatusService, offered: int, second: OfferChoice
    ) -> None:
        """Check that a second choice raises ``SERequestStatusOfferChoiceMadeError`` and the first one stays.

        Args:
            service (RequestStatusService): The status service under test.
            offered (int): The request that holds an offer.
            second (OfferChoice): The second choice tried.
        """
        first = await service.choose_factory_offer(
            CompanyId(value="Acme SARL"), offered, OfferChoosing(choice=OfferChoice.ACCEPTED)
        )

        with pytest.raises(SERequestStatusOfferChoiceMadeError):
            await service.choose_factory_offer(CompanyId(value="Acme SARL"), offered, OfferChoosing(choice=second))

        assert await service.get_factory_offer(CompanyId(value="Acme SARL"), offered) == first

    @pytest.mark.parametrize("choice", [OfferChoice.ACCEPTED, OfferChoice.DECLINED])
    async def test_a_choice_changes_no_status_and_the_request_stays_declined_and_public(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        offered: int,
        choice: OfferChoice,
    ) -> None:
        """Check that a choice adds no status, so the request stays declined and in the declined list.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            offered (int): The request that holds an offer.
            choice (OfferChoice): The choice made.
        """
        await service.choose_factory_offer(CompanyId(value="Acme SARL"), offered, OfferChoosing(choice=choice))

        [last] = await statuses.list(offered)
        assert last.status is RequestState.DECLINED
        assert [item.request for item in await service.list_declined(0, 50)] == [offered]

    async def test_a_request_without_an_offer_has_no_offer_to_read_or_to_choose(
        self, service: RequestStatusService, statuses: RequestStatusRepository, reported: int
    ) -> None:
        """Check that a request without an offer raises ``SEReadNotFoundError`` on read and on choice.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            reported (int): A reported request with no offer.
        """
        with pytest.raises(SEReadNotFoundError):
            await service.get_factory_offer(CompanyId(value="Acme SARL"), reported)
        with pytest.raises(SEReadNotFoundError):
            await service.choose_factory_offer(
                CompanyId(value="Acme SARL"), reported, OfferChoosing(choice=OfferChoice.ACCEPTED)
            )

        assert (
            await statuses.read(
                record=RequestStatusRecord.OFFER_CHOICE, request=reported, company=CompanyId(value="Acme SARL")
            )
            is None
        )

    async def test_another_company_cannot_read_or_choose_the_offer(
        self, service: RequestStatusService, statuses: RequestStatusRepository, offered: int
    ) -> None:
        """Check that another company gets ``SEReadNotFoundError`` on read and on choice, and nothing is stored.

        Args:
            service (RequestStatusService): The status service under test.
            statuses (RequestStatusRepository): The repository of the statuses.
            offered (int): The request that holds an offer.
        """
        with pytest.raises(SEReadNotFoundError):
            await service.get_factory_offer(CompanyId(value="Beta SA"), offered)
        with pytest.raises(SEReadNotFoundError):
            await service.choose_factory_offer(
                CompanyId(value="Beta SA"), offered, OfferChoosing(choice=OfferChoice.DECLINED)
            )

        assert (
            await statuses.read(
                record=RequestStatusRecord.OFFER_CHOICE, request=offered, company=CompanyId(value="Beta SA")
            )
            is None
        )
        assert (
            await statuses.read(
                record=RequestStatusRecord.OFFER_CHOICE, request=offered, company=CompanyId(value="Acme SARL")
            )
            is None
        )

    async def test_a_request_nobody_reported_has_no_offer(self, service: RequestStatusService) -> None:
        """Check that reading the offer of an unknown request raises ``SEReadNotFoundError``.

        Args:
            service (RequestStatusService): The status service under test.
        """
        with pytest.raises(SEReadNotFoundError):
            await service.get_factory_offer(CompanyId(value="Acme SARL"), 999)

    async def test_the_choice_on_one_request_does_not_close_the_offer_of_another(
        self, service: RequestStatusService, seed: Callable, offered: int
    ) -> None:
        """Check that choosing on one offer leaves the offer of another request open to a choice.

        Args:
            service (RequestStatusService): The status service under test.
            seed (Callable): The filer of one reported request.
            offered (int): The request that holds an offer.
        """
        await seed("sub-0002", 102)
        await service.offer_factory(102)
        await service.choose_factory_offer(
            CompanyId(value="Acme SARL"), offered, OfferChoosing(choice=OfferChoice.DECLINED)
        )

        other = await service.choose_factory_offer(
            CompanyId(value="Acme SARL"), 102, OfferChoosing(choice=OfferChoice.ACCEPTED)
        )

        assert other.choice is OfferChoice.ACCEPTED
