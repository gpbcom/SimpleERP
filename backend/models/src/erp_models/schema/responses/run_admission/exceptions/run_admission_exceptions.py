from __future__ import annotations


class SEInvalidRunAdmissionException(Exception):
    """Exception raised when an invalid RunAdmission is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERunAdmissionInvalidDecision(SEInvalidRunAdmissionException):
    """Exception raised when an invalid ``decision`` is provided."""


class SERunAdmissionInvalidRequest(SEInvalidRunAdmissionException):
    """Exception raised when an invalid ``request`` is provided."""


class SERunAdmissionInvalidStatus(SEInvalidRunAdmissionException):
    """Exception raised when an invalid ``status`` is provided."""


class SERunAdmissionInvalidTurnLimit(SEInvalidRunAdmissionException):
    """Exception raised when an invalid ``turn_limit`` is provided."""


class SERunAdmissionInvalidWorkKind(SEInvalidRunAdmissionException):
    """Exception raised when an invalid ``work_kind`` is provided."""
