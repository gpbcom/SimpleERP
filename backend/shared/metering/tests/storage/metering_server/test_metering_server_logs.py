from __future__ import annotations

import logging
from decimal import Decimal
from typing import Awaitable, Callable, Dict, List, Union

import httpx
import pytest

from backend.shared.metering.tests.stand_in.stand_in_metering_server import StandInMeteringServer
from erp_metering.storage.metering_server.metering_server import MeteringServerRepository
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions.errors import SEOperationNotSupportedError
from erp_models.ids.record_id import RecordId
from erp_models.money.money import Money
from erp_models.schema.metering.budget_check import BudgetCheck
from erp_models.schema.metering.paid_call import PaidCall
from erp_models.schema.metering.reservation import Reservation
from erp_models.schema.metering.settlement import Settlement


class TestMeteringServerLogs:
    """The tests of the log lines of ``MeteringServerRepository``.

    Attributes:
        LOGGER_NAME (str): The name of the logger given to the repository.
    """

    LOGGER_NAME = "test.metering_server_repository"

    @pytest.fixture
    def repository(self, metering_http: httpx.AsyncClient) -> MeteringServerRepository:
        """Build the repository on the stand-in server's client.

        Args:
            metering_http (httpx.AsyncClient): The client of the stand-in server.

        Returns:
            MeteringServerRepository: The result.
        """
        return MeteringServerRepository(metering_http, logging.getLogger(self.LOGGER_NAME))

    def operations(
        self, repository: MeteringServerRepository, call: PaidCall, reservation_id: RecordId
    ) -> Dict[str, Callable[[], Awaitable[Union[BudgetCheck, Reservation, Settlement, None]]]]:
        """Map each method name to a call of the repository.

        Args:
            repository (MeteringServerRepository): The repository under test.
            call (PaidCall): The paid call.
            reservation_id (RecordId): The reservation id.

        Returns:
            Dict[str, Callable[[], Awaitable[Union[BudgetCheck, Reservation, Settlement, None]]]]: The result.
        """
        settlement = Settlement(
            reservation_id=reservation_id, actual_cost=Money(amount=Decimal("1.00"), currency="EUR")
        )
        return {
            "read": lambda: repository.read(paid_call=call),
            "create": lambda: repository.create(call),
            "update": lambda: repository.update(reservation_id, settlement),
            "delete": lambda: repository.delete(reservation_id),
        }

    def own_records(self, caplog: pytest.LogCaptureFixture) -> List[logging.LogRecord]:
        """Select the records of the repository's own logger.

        Args:
            caplog (pytest.LogCaptureFixture): The log capture.

        Returns:
            List[logging.LogRecord]: The result.
        """
        return [record for record in caplog.records if record.name == self.LOGGER_NAME]

    @pytest.mark.parametrize("method", ["read", "create", "update", "delete"])
    async def test_the_first_record_of_every_public_method_is_an_info_start_line(
        self,
        method: str,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Check that the first record of every public method is an info start line.

        Args:
            method (str): The name of the repository method under test.
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
            caplog (pytest.LogCaptureFixture): The log capture.
        """
        metering_server.remaining = Decimal("100.00")
        call = paid_call_factory()
        reservation = await repository.create(call)
        caplog.clear()
        operation = self.operations(repository, call, reservation.reservation_id)[method]
        with caplog.at_level(logging.DEBUG, logger=self.LOGGER_NAME):
            await operation()
        records = self.own_records(caplog)
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")

    @pytest.mark.parametrize("method", ["read", "create", "update", "delete"])
    async def test_no_log_line_holds_a_cost(
        self,
        method: str,
        repository: MeteringServerRepository,
        metering_server: StandInMeteringServer,
        paid_call_factory: Callable[..., PaidCall],
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        """Check that no log line holds a cost.

        Args:
            method (str): The name of the repository method under test.
            repository (MeteringServerRepository): The repository under test.
            metering_server (StandInMeteringServer): The stand-in server.
            paid_call_factory (Callable[..., PaidCall]): The factory of paid calls.
            caplog (pytest.LogCaptureFixture): The log capture.
        """
        metering_server.remaining = Decimal("100.00")
        call = paid_call_factory(amount=Decimal("12.34"))
        reservation = await repository.create(call)
        caplog.clear()
        operation = self.operations(repository, call, reservation.reservation_id)[method]
        with caplog.at_level(logging.DEBUG, logger=self.LOGGER_NAME):
            await operation()
        for record in self.own_records(caplog):
            assert "12.34" not in record.getMessage()
            assert "1.00" not in record.getMessage()

    async def test_the_first_record_of_a_list_is_an_info_start_line(
        self, repository: MeteringServerRepository, caplog: pytest.LogCaptureFixture
    ) -> None:
        """Check that ``list`` logs its INFO start line before it raises.

        Args:
            repository (MeteringServerRepository): The repository under test.
            caplog (pytest.LogCaptureFixture): The log capture.
        """
        with caplog.at_level(logging.DEBUG, logger=self.LOGGER_NAME), pytest.raises(SEOperationNotSupportedError):
            await repository.list(NoPayload())
        records = self.own_records(caplog)
        assert records[0].levelno == logging.INFO
        assert records[0].getMessage().startswith("Start ")
