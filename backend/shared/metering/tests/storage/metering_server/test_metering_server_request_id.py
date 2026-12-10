from __future__ import annotations

from decimal import Decimal
from typing import Callable

import httpx
import pytest

from backend.shared.metering.tests.stand_in.stand_in_metering_server import StandInMeteringServer
from erp_logging.context.log_context import LogContext
from erp_metering.storage.metering_server.metering_server import MeteringServerRepository
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.ids.request_id import RequestId
from erp_models.money.money import Money
from erp_models.schema.metering.paid_call import PaidCall
from erp_models.schema.metering.settlement import Settlement


class TestMeteringServerRequestId:
    @pytest.fixture
    def repository(self, metering_http: httpx.AsyncClient) -> MeteringServerRepository:
        return MeteringServerRepository(metering_http)

    def test_the_header_name_is_x_request_id(self) -> None:
        assert MeteringServerRepository.REQUEST_HEADER == "X-Request-ID"

    async def run_every_call(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        metering_server.remaining = Decimal("100.00")
        call = paid_call_factory()
        await repository.check_budget(call)
        reservation = await repository.reserve(call)
        await repository.settle(
            Settlement(
                reservation_id=reservation.reservation_id, actual_cost=Money(amount=Decimal("5.00"), currency="EUR")
            )
        )
        second = await repository.reserve(call)
        await repository.release(second.reservation_id)

    async def test_every_call_carries_the_request_id_of_the_log_context(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        LogContext.bind(CompanyId(value="C-TEST-1"), RequestId(value="req-42"))
        await self.run_every_call(repository, metering_server, paid_call_factory)
        assert metering_server.request_ids == ["req-42"] * 5

    async def test_no_header_is_sent_when_the_log_context_holds_no_request(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        LogContext.bind(CompanyId(value="C-TEST-1"), None)
        await self.run_every_call(repository, metering_server, paid_call_factory)
        assert metering_server.request_ids == [None] * 5

    async def test_the_paths_and_bodies_hold_the_ids_as_plain_texts(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        metering_server.remaining = Decimal("100.00")
        reservation = await repository.reserve(paid_call_factory(user_id="U-7"))
        await repository.settle(
            Settlement(
                reservation_id=reservation.reservation_id, actual_cost=Money(amount=Decimal("5.00"), currency="EUR")
            )
        )
        reserve_body, settle_body = metering_server.bodies
        assert '"company_id":"C-TEST-1"' in reserve_body
        assert '"user_id":"U-7"' in reserve_body
        assert f'"reservation_id":"{reservation.reservation_id}"' in settle_body
        assert metering_server.requests[1] == ("POST", f"/v1/reservations/{reservation.reservation_id}/settlement")

    async def test_a_reservation_holds_a_record_id(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        metering_server.remaining = Decimal("100.00")
        reservation = await repository.reserve(paid_call_factory())
        assert isinstance(reservation.reservation_id, RecordId)
