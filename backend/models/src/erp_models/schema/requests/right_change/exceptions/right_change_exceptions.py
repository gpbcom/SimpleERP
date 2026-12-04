from __future__ import annotations


class SEInvalidRightChangeException(Exception):
    """Exception raised when an invalid RightChange is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SERightChangeInvalidAction(SEInvalidRightChangeException):
    """Exception raised when an invalid ``action`` is provided."""


class SERightChangeInvalidActor(SEInvalidRightChangeException):
    """Exception raised when an invalid ``actor`` is provided."""


class SERightChangeInvalidPermission(SEInvalidRightChangeException):
    """Exception raised when an invalid ``permission`` is provided."""


class SERightChangeInvalidRepository(SEInvalidRightChangeException):
    """Exception raised when an invalid ``repository`` is provided."""
