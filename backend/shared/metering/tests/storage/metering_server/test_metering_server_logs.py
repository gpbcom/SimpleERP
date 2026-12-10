from __future__ import annotations

import logging
from decimal import Decimal
from typing import Awaitable, Callable, Dict, List, Union

import httpx
import pytest

from backend.shared.metering.tests.stand_in.stand_in_metering_server import StandInMeteringServer
from erp_metering.storage.metering_server.metering_server import MeteringServerRepository
from erp_models.ids.record_id import RecordId
from erp_models.money.money import Money
from erp_models.schema.metering.budget_check import BudgetCheck
from erp_models.schema.metering.paid_call import PaidCall
from erp_models.schema.metering.reservation import Reservation
from erp_models.schema.metering.settlement import Settlement


class TestMeteringServerLogs:
    LOGGER_NAME = "test.metering_server_repository"

    @pytest.fixture
    def repository(self, metering_http: httpx.AsyncClient) -> MeteringServerRepository:
        return MeteringServerRepository(metering_http, logging.getLogger(self.LOGGER_NAME))

    def operations(
        self, repository: MeteringServerRepository, call: PaidCall, reservation_id: RecordId
    ) -> Dict[str, Callable[[], Awaitable[Union[BudgetCheck, Reservation, Settlement, None]]]]:
        settlement = Settlement(
            reservation_id=reservation_id, actual_cost=Money(amount=Decimal("1.00"), currency="EUR")
        )
        return {
            "check_budget": lambda: repository.check_budget(call),
            "reserve": lambda: repository.reserve(call),
            "settle": lambda: repository.settle(settlement),
            "release": lambda: repository.release(reservation_id),
        }

    def own_records(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        return [record for record in caplog.records if record.name == self.LOGGER_NAME]

    @pytest.mark.parametrize("method", ["check_budget", "reserve", "settle", "release"])
    async def test_the_first_record_of_every_public_method_is_an_info_start_line(
        self,
        method: str,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        metering_server.remaining = Decimal("100.00")
        call = paid_call_factory()
        reservation = await repository.reserve(call)
        caplog.clear()
        operation = self.operations(repository, call, reservation.reservation_id)[method]
        with caplog.at_level(logging.DEBUG, logger=self.LOGGER_NAME):
            await operation()
        records = self.own_records(caplog)
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("method", ["check_budget", "reserve", "settle", "release"])
    async def test_no_log_line_holds_a_cost(
        self,
        method: str,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        metering_server.remaining = Decimal("100.00")
        call = paid_call_factory(amount=Decimal("12.34"))
        reservation = await repository.reserve(call)
        caplog.clear()
        operation = self.operations(repository, call, reservation.reservation_id)[method]
        with caplog.at_level(logging.DEBUG, logger=self.LOGGER_NAME):
            await operation()
        for record in self.own_records(caplog):
            assert "12.34" not in record.getMessage()
            assert "1.00" not in record.getMessage()
