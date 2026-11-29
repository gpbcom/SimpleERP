from __future__ import annotations


class SEInvalidStandInRouteException(Exception):
    """Exception raised when an invalid StandInRoute is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEStandInRouteInvalidMany(SEInvalidStandInRouteException):
    """Exception raised when an invalid ``many`` is provided."""


class SEStandInRouteInvalidMethod(SEInvalidStandInRouteException):
    """Exception raised when an invalid ``method`` is provided."""


class SEStandInRouteInvalidModel(SEInvalidStandInRouteException):
    """Exception raised when an invalid ``model`` is provided."""


class SEStandInRouteInvalidPath(SEInvalidStandInRouteException):
    """Exception raised when an invalid ``path`` is provided."""
