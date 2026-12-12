from __future__ import annotations


class SEInvalidDatabaseChoiceException(Exception):
    """Exception raised when an invalid DatabaseChoice is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEDatabaseChoiceInvalidHost(SEInvalidDatabaseChoiceException):
    """Exception raised when an invalid ``host`` is provided."""


class SEDatabaseChoiceInvalidName(SEInvalidDatabaseChoiceException):
    """Exception raised when an invalid ``name`` is provided."""
