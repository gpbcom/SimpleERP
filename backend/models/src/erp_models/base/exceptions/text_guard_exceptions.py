from __future__ import annotations


class SEInvalidTextGuardException(Exception):
    """Exception raised when a text is refused by the TextGuard.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SETextGuardNulCharacter(SEInvalidTextGuardException):
    """Exception raised when a text holds the NUL character, which PostgreSQL cannot store."""
