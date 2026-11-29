from __future__ import annotations


class SEInvalidIntakeConfigException(Exception):
    """Exception raised when an invalid IntakeConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
