from __future__ import annotations


class SEInvalidIntakeRecordException(Exception):
    """Exception raised when an invalid IntakeRecord is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
