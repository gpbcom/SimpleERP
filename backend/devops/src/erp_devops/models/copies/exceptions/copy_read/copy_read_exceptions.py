from __future__ import annotations


class SEInvalidCopyReadException(Exception):
    """Exception raised when an invalid CopyRead is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SECopyReadInvalidCompanyId(SEInvalidCopyReadException):
    """Exception raised when an invalid ``company_id`` is provided."""


class SECopyReadInvalidOutcome(SEInvalidCopyReadException):
    """Exception raised when an invalid ``outcome`` is provided."""


class SECopyReadInvalidReadAt(SEInvalidCopyReadException):
    """Exception raised when an invalid ``read_at`` is provided."""


class SECopyReadInvalidReason(SEInvalidCopyReadException):
    """Exception raised when an invalid ``reason`` is provided."""


class SECopyReadInvalidRunId(SEInvalidCopyReadException):
    """Exception raised when an invalid ``run_id`` is provided."""


class SECopyReadInvalidTool(SEInvalidCopyReadException):
    """Exception raised when an invalid ``tool`` is provided."""


class SECopyReadRefusalWithoutReason(SEInvalidCopyReadException):
    """Exception raised when a refused read has no ``reason``."""
