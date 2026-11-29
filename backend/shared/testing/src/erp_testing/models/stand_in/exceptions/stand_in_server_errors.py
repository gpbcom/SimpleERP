from __future__ import annotations


class SEStandInServerError(Exception):
    """Base class for every error raised by a stand-in server."""


class SEStandInServerNoEmptyValueError(SEStandInServerError):
    """Raised when a model has no valid empty value to answer with."""


class SEStandInServerNotStartedError(SEStandInServerError):
    """Raised when a stand-in server is used before it has started."""


class SEStandInServerUnknownRouteError(SEStandInServerError):
    """Raised when a request matches no registered route."""
