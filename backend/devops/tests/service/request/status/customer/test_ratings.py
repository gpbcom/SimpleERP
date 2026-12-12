from __future__ import annotations

from datetime import datetime, timedelta
from typing import Callable, Optional

import pytest

from erp_devops.service.exceptions import SEReadNotFoundError
from erp_devops.service.request.exceptions import SERequestStatusNotShippedError
from erp_devops.service.request.status import RequestStatusService
from erp_devops.storage.request.internals.enums import RequestStatusRecord
from erp_devops.storage.request.status import RequestStatusRepository
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.schema.requests.request.request.rating_giving import RatingGiving
from tests.support.triage.fixed_clock import FixedClock


class TestRatings:
    async def test_a_rating_of_a_shipped_request_is_saved_with_the_time_of_the_clock(
        self, service: RequestStatusService, statuses: RequestStatusRepository, shipped: int, now: datetime
    ) -> None:
        rating = await service.rate(CompanyId(value="Acme SARL"), shipped, RatingGiving(rating=4))

        assert rating.request == shipped
        assert str(rating.company) == "Acme SARL"
        assert rating.rating == 4
        assert rating.rated_at == now
        assert (
            await statuses.read(
                record=RequestStatusRecord.RATING, request=shipped, company=CompanyId(value="Acme SARL")
            )
            == rating
        )

    async def test_a_later_rating_replaces_the_first_one(
        self, service: RequestStatusService, statuses: RequestStatusRepository, clock: FixedClock, shipped: int
    ) -> None:
        await service.rate(CompanyId(value="Acme SARL"), shipped, RatingGiving(rating=2))
        clock.moment = clock.moment + timedelta(days=1)

        later = await service.rate(CompanyId(value="Acme SARL"), shipped, RatingGiving(rating=5))

        assert later.rating == 5
        assert later.rated_at == clock.moment
        assert (
            await statuses.read(
                record=RequestStatusRecord.RATING, request=shipped, company=CompanyId(value="Acme SARL")
            )
            == later
        )

    @pytest.mark.parametrize(
        ("status", "release", "reason"),
        [
            (None, None, None),
            (RequestState.STUDIED, None, None),
            (RequestState.PLANNED, "1.2.0", None),
            (RequestState.DECLINED, None, "Out of scope."),
        ],
    )
    async def test_a_request_that_is_not_shipped_cannot_be_rated(
        self,
        service: RequestStatusService,
        statuses: RequestStatusRepository,
        seed: Callable,
        change: Callable,
        status: Optional[RequestState],
        release: Optional[str],
        reason: Optional[str],
    ) -> None:
        await seed("sub-0001", 101)
        if status is not None:
            await service.create(change(101, status, release=release, reason=reason))

        with pytest.raises(SERequestStatusNotShippedError):
            await service.rate(CompanyId(value="Acme SARL"), 101, RatingGiving(rating=3))

        assert (
            await statuses.read(record=RequestStatusRecord.RATING, request=101, company=CompanyId(value="Acme SARL"))
            is None
        )

    async def test_another_company_cannot_rate_a_shipped_request(
        self, service: RequestStatusService, statuses: RequestStatusRepository, shipped: int
    ) -> None:
        with pytest.raises(SEReadNotFoundError):
            await service.rate(CompanyId(value="Beta SA"), shipped, RatingGiving(rating=3))

        assert (
            await statuses.read(record=RequestStatusRecord.RATING, request=shipped, company=CompanyId(value="Beta SA"))
            is None
        )

    async def test_a_request_nobody_reported_cannot_be_rated(self, service: RequestStatusService) -> None:
        with pytest.raises(SEReadNotFoundError):
            await service.rate(CompanyId(value="Acme SARL"), 999, RatingGiving(rating=3))
