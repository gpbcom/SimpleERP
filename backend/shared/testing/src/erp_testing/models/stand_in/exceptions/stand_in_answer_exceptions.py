from __future__ import annotations


class SEInvalidStandInAnswerException(Exception):
    """Exception raised when an invalid StandInAnswer is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEStandInAnswerInvalidBody(SEInvalidStandInAnswerException):
    """Exception raised when an invalid ``body`` is provided."""


class SEStandInAnswerInvalidHeaders(SEInvalidStandInAnswerException):
    """Exception raised when an invalid ``headers`` is provided."""


class SEStandInAnswerInvalidStatus(SEInvalidStandInAnswerException):
    """Exception raised when an invalid ``status`` is provided."""
