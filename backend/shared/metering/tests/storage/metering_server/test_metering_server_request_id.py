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
    """The tests of the request id and the plain-text ids sent by ``MeteringServerRepository``."""

    @pytest.fixture
    def repository(self, metering_http: httpx.AsyncClient) -> MeteringServerRepository:
        """Build the repository on the stand-in server's client.

        Args:
            metering_http (httpx.AsyncClient): The client of the stand-in server.

        Returns:
            MeteringServerRepository: The result.
        """
        return MeteringServerRepository(metering_http)

    def test_the_header_name_is_x_request_id(self) -> None:
        """Check that the header name is x request id."""
        assert MeteringServerRepository.REQUEST_HEADER == "X-Request-ID"

    async def run_every_call(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Run every repository operation once.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.remaining = Decimal("100.00")
        call = paid_call_factory()
        await repository.read(paid_call=call)
        reservation = await repository.create(call)
        await repository.update(
            reservation.reservation_id,
            Settlement(
                reservation_id=reservation.reservation_id, actual_cost=Money(amount=Decimal("5.00"), currency="EUR")
            ),
        )
        second = await repository.create(call)
        await repository.delete(second.reservation_id)

    async def test_every_call_carries_the_request_id_of_the_log_context(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that every call carries the request id of the log context.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        LogContext.bind(CompanyId(value="C-TEST-1"), RequestId(value="req-42"))
        await self.run_every_call(repository, metering_server, paid_call_factory)
        assert metering_server.request_ids == ["req-42"] * 5

    async def test_no_header_is_sent_when_the_log_context_holds_no_request(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that no header is sent when the log context holds no request.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        LogContext.bind(CompanyId(value="C-TEST-1"), None)
        await self.run_every_call(repository, metering_server, paid_call_factory)
        assert metering_server.request_ids == [None] * 5

    async def test_the_paths_and_bodies_hold_the_ids_as_plain_texts(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that the paths and bodies hold the ids as plain texts.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.remaining = Decimal("100.00")
        reservation = await repository.create(paid_call_factory(user_id="U-7"))
        await repository.update(
            reservation.reservation_id,
            Settlement(
                reservation_id=reservation.reservation_id, actual_cost=Money(amount=Decimal("5.00"), currency="EUR")
            ),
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
        """Check that a reservation holds a record id.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.remaining = Decimal("100.00")
        reservation = await repository.create(paid_call_factory())
        assert isinstance(reservation.reservation_id, RecordId)
