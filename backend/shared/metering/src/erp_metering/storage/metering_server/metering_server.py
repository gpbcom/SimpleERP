from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Set, Union, Unpack, overload, override

# Third-party imports
import httpx
from pydantic import BaseModel, ValidationError

# First-party imports
from erp_entities.storage.base import BaseRepository
from erp_logging.context.log_context import LogContext
from erp_metering.storage.metering_server.internals.metering_server.read import MeteringServerReadOptions
from erp_models.base.no_payload import NoPayload
from erp_models.exceptions import SEInvalidModelException
from erp_models.exceptions.errors import (
    SEMeteringReservationRefusedError,
    SEMeteringServerUnavailableError,
)
from erp_models.ids.record_id import RecordId
from erp_models.schema.metering.budget_check import BudgetCheck
from erp_models.schema.metering.paid_call import PaidCall
from erp_models.schema.metering.reservation import Reservation
from erp_models.schema.metering.settlement import Settlement


class MeteringServerRepository(
    BaseRepository[Union[BudgetCheck, Reservation, Settlement], RecordId, PaidCall, Settlement, NoPayload]
):
    """Reads and writes the budget counters of the metering server over its HTTP API.

    Attributes:
        BUDGET_CHECKS_PATH (str): The route of budget checks.
        RESERVATIONS_PATH (str): The route of reservations.
        CONFLICT_STATUS (int): The status that means a reservation is refused.
        REQUEST_HEADER (str): The header that forwards the request id.
        http (httpx.AsyncClient): The client the caller owns, and closes.
        logger (Logger): Logger instance.

    Notes:
        - **A body that carries a cost is never logged in full**: only ids and outcomes are.
        - A transport error, an unexpected status or an answer that fails validation all raise
          ``SEMeteringServerUnavailableError``, so that the caller handles one failure.
    """

    BUDGET_CHECKS_PATH: ClassVar[str] = "/v1/budget-checks"
    RESERVATIONS_PATH: ClassVar[str] = "/v1/reservations"
    CONFLICT_STATUS: ClassVar[int] = 409
    REQUEST_HEADER: ClassVar[str] = "X-Request-ID"

    def __init__(self, http: httpx.AsyncClient, logger: Optional[Logger] = None) -> None:
        """Create the repository.

        Args:
            http (httpx.AsyncClient): The client the caller owns, and closes.
            logger (Optional[Logger]): Logger instance.
        """
        self.http = http
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _failure(self, message: str, error: Optional[Exception] = None) -> SEMeteringServerUnavailableError:
        """Build the exception to raise, and log it at ERROR.

        Args:
            message (str): The message of the exception.
            error (Optional[Exception]): The cause, logged by its type only.

        Returns:
            SEMeteringServerUnavailableError: The exception to raise.
        """
        self.logger.debug("Building the failure %r.", message)
        return SEMeteringServerUnavailableError(message)

    async def _send(
        self, method: str, path: str, expected: Set[int], body: Optional[BaseModel] = None
    ) -> httpx.Response:
        """Send one request and check its status.

        Args:
            method (str): The HTTP method.
            path (str): The path of the route.
            expected (Set[int]): The statuses that are not a failure.
            body (Optional[BaseModel]): The model sent as the request body, if any.

        Returns:
            httpx.Response: The answer.

        Raises:
            SEMeteringServerUnavailableError: When the call fails or the status is not expected.
        """
        self.logger.debug("Sending %s %s to the metering server.", method, path)
        headers: Dict[str, str] = {}
        if body is not None:
            headers["Content-Type"] = "application/json"
        request = LogContext.request()
        if request is not None:
            headers[self.REQUEST_HEADER] = str(request)
        try:
            response = await self.http.request(
                method, path, json=body.model_dump(mode="json") if body is not None else None, headers=headers or None
            )
        except httpx.HTTPError as error:
            self.logger.error("The metering server cannot be reached: %s.", type(error).__name__)
            raise self._failure(f"The metering server cannot be reached for {method} {path}.", error) from error
        if response.status_code not in expected:
            self.logger.error("Unexpected status %d from the metering server.", response.status_code)
            raise self._failure(
                f"Unexpected status {response.status_code} "  # noqa: E501
                f"for {method} {path}."
            )
        return response

    ############################
    # Publicly Exposed Methods #
    ############################

    async def create(self, payload: PaidCall) -> Reservation:
        """Reserve the estimated cost of a paid call.

        Args:
            payload (PaidCall): The call to reserve.

        Returns:
            Reservation: The reservation granted.

        Raises:
            SEMeteringReservationRefusedError: When the server refuses with a 409.
            SEMeteringServerUnavailableError: When the server fails or answers something unusable.
        """
        self.logger.info("Start reserving for company %s.", payload.company_id)
        response = await self._send("POST", self.RESERVATIONS_PATH, {200, 201, self.CONFLICT_STATUS}, payload)
        if response.status_code == self.CONFLICT_STATUS:
            self.logger.error("The metering server refused a reservation.")
            raise SEMeteringReservationRefusedError(
                "The metering server refused the reservation. "  # noqa: E501
                "The budget is spent."
            )
        try:
            reservation = Reservation.model_validate_json(response.content)
        except (ValidationError, SEInvalidModelException) as error:
            self.logger.error("The metering server answer is invalid: %s.", type(error).__name__)
            raise self._failure("The reservation answer is invalid.", error) from error
        self.logger.info("Reserved %s.", reservation.reservation_id)
        return reservation

    @overload
    async def read(self, key: Optional[RecordId] = None) -> Optional[BudgetCheck]:
        """Read no budget check, since no paid call is given.

        Args:
            key (Optional[RecordId]): Unused, the server has no route that reads one reservation.

        Returns:
            Optional[BudgetCheck]: Always ``None``.
        """

    @overload
    async def read(self, key: None = None, *, paid_call: PaidCall) -> BudgetCheck:
        """Ask whether a paid call fits in its budgets.

        Args:
            key (None): Not used, left at ``None``.
            paid_call (PaidCall): The paid call to check.

        Returns:
            BudgetCheck: The answer of the server.
        """

    @override
    async def read(
        self, key: Optional[RecordId] = None, **kwargs: Unpack[MeteringServerReadOptions]
    ) -> Optional[BudgetCheck]:
        """Ask whether a paid call fits in its budgets.

        Args:
            key (Optional[RecordId]): Unused, the server has no route that reads one reservation.
            **kwargs (Unpack[MeteringServerReadOptions]): The ``paid_call`` to check.

        Returns:
            Optional[BudgetCheck]: The answer of the server, or None when no ``paid_call`` is given.

        Raises:
            SEMeteringServerUnavailableError: When the server fails or answers something unusable.
        """
        self.logger.info("Start reading a budget check.")
        paid_call = kwargs.get("paid_call")
        if paid_call is None:
            self.logger.debug("No paid call is given, so no request is sent.")
            return None
        response = await self._send("POST", self.BUDGET_CHECKS_PATH, {200}, paid_call)
        try:
            check = BudgetCheck.model_validate_json(response.content)
        except (ValidationError, SEInvalidModelException) as error:
            self.logger.error("The metering server answer is invalid: %s.", type(error).__name__)
            raise self._failure("The budget check answer is invalid.", error) from error
        self.logger.info("Checked a budget: within_budget=%s.", check.within_budget)
        return check

    async def update(self, key: RecordId, change: Settlement) -> Settlement:
        """Settle a reservation with the real cost of the call.

        Args:
            key (RecordId): The reservation to settle.
            change (Settlement): The real cost of the call.

        Returns:
            Settlement: The settlement as the server recorded it.

        Raises:
            SEMeteringServerUnavailableError: When the server fails or answers something unusable.
        """
        self.logger.info("Start settling %s.", key)
        path = f"{self.RESERVATIONS_PATH}/{key}/settlement"
        response = await self._send("POST", path, {200}, change)
        try:
            settled = Settlement.model_validate_json(response.content)
        except (ValidationError, SEInvalidModelException) as error:
            self.logger.error("The metering server answer is invalid: %s.", type(error).__name__)
            raise self._failure("The settlement answer is invalid.", error) from error
        self.logger.info("Settled %s.", settled.reservation_id)
        return settled

    async def delete(self, key: RecordId) -> None:
        """Release a reservation without settling it.

        Args:
            key (RecordId): The reservation to release.

        Raises:
            SEMeteringServerUnavailableError: When the server fails or the reservation is unknown.
        """
        self.logger.info("Start releasing %s.", key)
        await self._send("DELETE", f"{self.RESERVATIONS_PATH}/{key}", {200, 204})
        self.logger.info("Released %s.", key)

    async def list(self, query: Optional[NoPayload] = None) -> List[Union[BudgetCheck, Reservation, Settlement]]:
        """List records, which the metering server does not offer.

        Args:
            query (Optional[NoPayload]): Nothing.

        Returns:
            List[Union[BudgetCheck, Reservation, Settlement]]: Never returned.

        Raises:
            SEOperationNotSupportedError: Always.
        """
        self.logger.info("Start listing metering records.")
        raise self._unsupported("list")
