from __future__ import annotations

from erp_models.exceptions import SEInvalidModelException


class SEInvalidReservationException(SEInvalidModelException):
    """Exception raised when an invalid Reservation is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEReservationInvalidReservationId(SEInvalidReservationException):
    """Exception raised when an invalid ``reservation_id`` is provided."""
