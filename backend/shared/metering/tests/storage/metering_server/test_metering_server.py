from __future__ import annotations

import logging
from decimal import Decimal
from typing import Awaitable, Callable, Dict, Union

import httpx
import pytest

from backend.shared.metering.tests.stand_in.stand_in_metering_server import StandInMeteringServer
from erp_entities.storage.base import BaseRepository
from erp_metering.storage.metering_server.metering_server import MeteringServerRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import (
    SEMeteringReservationRefusedError,
    SEMeteringServerUnavailableError,
    SEOperationNotSupportedError,
)
from erp_models.ids.record_id import RecordId
from erp_models.money.money import Money
from erp_models.schema.metering.budget_check import BudgetCheck
from erp_models.schema.metering.paid_call import PaidCall
from erp_models.schema.metering.reservation import Reservation
from erp_models.schema.metering.settlement import Settlement


class TestMeteringServerRepository:
    """The tests of ``MeteringServerRepository`` against the stand-in metering server."""

    @pytest.fixture
    def repository(self, metering_http: httpx.AsyncClient) -> MeteringServerRepository:
        """Build the repository on the stand-in server's client.

        Args:
            metering_http (httpx.AsyncClient): The client of the stand-in server.

        Returns:
            MeteringServerRepository: The repository under test.
        """
        return MeteringServerRepository(metering_http)

    def test_the_repository_is_a_base_repository(self) -> None:
        """Check that the repository subclasses the ``BaseRepository`` of ``erp_entities``."""
        assert issubclass(MeteringServerRepository, BaseRepository)

    async def test_a_call_within_the_remaining_budget_is_within_budget(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that a call within the remaining budget is within budget.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.remaining = Decimal("100.00")
        check = await repository.read(paid_call=paid_call_factory(amount=Decimal("100.00")))
        assert check.within_budget is True
        assert metering_server.requests == [("POST", "/v1/budget-checks")]

    async def test_a_call_with_the_budget_spent_is_not_within_budget(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that a call with the budget spent is not within budget.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.remaining = Decimal("0")
        check = await repository.read(paid_call=paid_call_factory(amount=Decimal("10.00")))
        assert check.within_budget is False

    async def test_a_reservation_returns_an_id_that_the_server_recorded(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that a reservation returns an id that the server recorded.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.remaining = Decimal("50.00")
        call = paid_call_factory(amount=Decimal("10.00"))
        reservation = await repository.create(call)
        assert str(reservation.reservation_id) in metering_server.reservations
        assert metering_server.reservations[str(reservation.reservation_id)] == call
        assert metering_server.requests == [("POST", "/v1/reservations")]

    async def test_a_reservation_over_budget_without_a_legal_duty_is_refused(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that a reservation over budget without a legal duty is refused.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.remaining = Decimal("5.00")
        with pytest.raises(SEMeteringReservationRefusedError):
            await repository.create(paid_call_factory(amount=Decimal("10.00")))
        assert metering_server.reservations == {}

    async def test_a_reservation_over_budget_with_a_legal_duty_succeeds(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that a reservation over budget with a legal duty succeeds.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.remaining = Decimal("0")
        reservation = await repository.create(paid_call_factory(amount=Decimal("10.00"), legal_duty=True))
        assert str(reservation.reservation_id) in metering_server.reservations

    async def test_a_settlement_is_recorded_by_the_server(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that a settlement is recorded by the server.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.remaining = Decimal("50.00")
        reservation = await repository.create(paid_call_factory(amount=Decimal("10.00")))
        settlement = Settlement(
            reservation_id=reservation.reservation_id, actual_cost=Money(amount=Decimal("8.00"), currency="EUR")
        )
        settled = await repository.update(settlement.reservation_id, settlement)
        assert settled == settlement
        assert metering_server.settlements == [settlement]

    async def test_a_settlement_of_an_unknown_reservation_is_unavailable(
        self, repository: MeteringServerRepository
    ) -> None:
        """Check that a settlement of an unknown reservation is unavailable.

        Args:
            repository (MeteringServerRepository): The repository under test.
        """
        settlement = Settlement(
            reservation_id=RecordId(value="unknown"), actual_cost=Money(amount=Decimal("1.00"), currency="EUR")
        )
        with pytest.raises(SEMeteringServerUnavailableError):
            await repository.update(settlement.reservation_id, settlement)

    async def test_a_release_of_an_unknown_reservation_is_unavailable(
        self, repository: MeteringServerRepository
    ) -> None:
        """Check that a release of an unknown reservation is unavailable.

        Args:
            repository (MeteringServerRepository): The repository under test.
        """
        with pytest.raises(SEMeteringServerUnavailableError):
            await repository.delete(RecordId(value="unknown"))

    async def test_a_release_is_recorded_by_the_server(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that a release is recorded by the server.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.remaining = Decimal("50.00")
        reservation = await repository.create(paid_call_factory(amount=Decimal("10.00")))
        await repository.delete(reservation.reservation_id)
        assert metering_server.released == [str(reservation.reservation_id)]

    @pytest.mark.parametrize("method", ["read", "create", "update", "delete"])
    async def test_an_unavailable_server_makes_every_method_fail(
        self,
        method: str,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that an unavailable server makes every method fail.

        Args:
            method (str): The name of the repository method under test.
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.available = False
        call = paid_call_factory()
        settlement = Settlement(
            reservation_id=RecordId(value="r1"), actual_cost=Money(amount=Decimal("1.00"), currency="EUR")
        )
        operations: Dict[str, Callable[[], Awaitable[Union[BudgetCheck, Reservation, Settlement, None]]]] = {
            "read": lambda: repository.read(paid_call=call),
            "create": lambda: repository.create(call),
            "update": lambda: repository.update(settlement.reservation_id, settlement),
            "delete": lambda: repository.delete(RecordId(value="r1")),
        }
        with pytest.raises(SEMeteringServerUnavailableError):
            await operations[method]()

    async def test_a_closed_server_makes_the_call_fail(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
    ) -> None:
        """Check that a closed server makes the call fail.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
        """
        metering_server.close()
        with pytest.raises(SEMeteringServerUnavailableError):
            await repository.read(paid_call=paid_call_factory())

    async def test_a_read_without_a_paid_call_returns_none_and_sends_no_request(
        self, repository: MeteringServerRepository, metering_server: StandInMeteringServer
    ) -> None:
        """Check that ``read()`` without ``paid_call`` returns ``None`` and sends no request.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
        """
        assert await repository.read() is None
        assert metering_server.requests == []

    async def test_a_list_is_not_supported(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Check that ``list`` raises ``SEOperationNotSupportedError`` after its INFO line.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            caplog (pytest.LogCaptureFixture): The log capture.
        """
        with caplog.at_level(logging.DEBUG), pytest.raises(SEOperationNotSupportedError):
            await repository.list(NoPayload())
        assert metering_server.requests == []
        start = [record for record in caplog.records if record.getMessage().startswith("Start ")]
        assert start
        assert start[0].levelno == logging.INFO

    async def test_a_failure_is_logged_as_a_warning_or_an_error(
        self,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Check that a failure is logged as a warning or an error.

        Args:
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
            caplog (pytest.LogCaptureFixture): The log capture.
        """
        metering_server.available = False
        with caplog.at_level(logging.DEBUG), pytest.raises(SEMeteringServerUnavailableError):
            await repository.read(paid_call=paid_call_factory())
        assert any(record.levelno >= logging.WARNING for record in caplog.records)
