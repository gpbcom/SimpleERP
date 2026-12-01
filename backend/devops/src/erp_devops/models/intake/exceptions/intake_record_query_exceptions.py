from __future__ import annotations


class SEInvalidIntakeRecordQueryException(Exception):
    """Exception raised when an invalid IntakeRecordQuery is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEIntakeRecordQueryInvalidRecentlyChangedFirst(SEInvalidIntakeRecordQueryException):
    """Exception raised when an invalid ``recently_changed_first`` is provided."""
