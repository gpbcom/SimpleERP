from __future__ import annotations

from typing import Callable

import pytest

from erp_devops.storage.request.exceptions import (
    SERequestOfferChoiceAlreadyStoredError,
    SERequestStatusTicketMissingError,
)
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.offer.choice import RequestOfferChoice
from erp_models.records.request.offer.enums import OfferChoice
from erp_models.records.request.status import RequestStatus
from tests.support.logs.log_capture import LogCapture


class TestRequestStatusFailures:
    """The tests of the writes that ``RequestStatusRepository`` refuses."""

    async def test_a_status_of_a_ticket_without_a_row_is_refused_and_writes_nothing(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that a status of a ticket without a row raises ``SERequestStatusTicketMissingError``, writing nothing.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        with pytest.raises(SERequestStatusTicketMissingError):
            await repository.create(a_status(request=999))

        assert await repository.read(999) is None
        assert await repository.list(999) == []

    async def test_a_second_offer_choice_is_refused_and_the_first_stays(
        self, repository: RequestStatusRepository, an_offer_choice: Callable[..., RequestOfferChoice]
    ) -> None:
        """Check that a second offer choice raises ``SERequestOfferChoiceAlreadyStoredError`` and the first stays.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            an_offer_choice (Callable[..., RequestOfferChoice]): The builder of request offer choices.
        """
        first = await repository.create(an_offer_choice(minute=0, choice=OfferChoice.ACCEPTED))

        with pytest.raises(SERequestOfferChoiceAlreadyStoredError):
            await repository.create(an_offer_choice(minute=1, choice=OfferChoice.DECLINED))

        assert (
            await repository.read(
                record=RequestStatusRecord.OFFER_CHOICE, request=7, company=CompanyId(value="company-secret-1")
            )
            == first
        )

    async def test_no_company_reaches_the_logs_of_a_refused_status(
        self, repository: RequestStatusRepository, a_status: Callable[..., RequestStatus]
    ) -> None:
        """Check that the logs of a refused status are written and hold no company.

        Args:
            repository (RequestStatusRepository): The status repository of the test.
            a_status (Callable[..., RequestStatus]): The builder of request statuses.
        """
        with LogCapture() as capture, pytest.raises(SERequestStatusTicketMissingError):
            await repository.create(a_status(request=999))

        assert capture.lines
        assert not capture.contains("company-secret")
