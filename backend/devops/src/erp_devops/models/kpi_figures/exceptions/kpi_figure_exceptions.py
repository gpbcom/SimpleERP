from __future__ import annotations


class SEInvalidKpiFigureException(Exception):
    """Exception raised when an invalid KpiFigure is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEKpiFigureInvalidEnough(SEInvalidKpiFigureException):
    """Exception raised when an invalid ``enough`` is provided."""


class SEKpiFigureInvalidName(SEInvalidKpiFigureException):
    """Exception raised when an invalid ``name`` is provided."""


class SEKpiFigureInvalidSampleSize(SEInvalidKpiFigureException):
    """Exception raised when an invalid ``sample_size`` is provided."""


class SEKpiFigureInvalidUnit(SEInvalidKpiFigureException):
    """Exception raised when an invalid ``unit`` is provided."""


class SEKpiFigureInvalidValue(SEInvalidKpiFigureException):
    """Exception raised when an invalid ``value`` is provided."""
