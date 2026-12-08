from __future__ import annotations


class SERequestStatusError(Exception):
    """Base class for every error raised while following the status of a request."""


class SERequestStatusFactoryOfferRefusedError(SERequestStatusError):
    """Raised when a request that several companies need is offered to the feature factory."""


class SERequestStatusReasonMissingError(SERequestStatusError):
    """Raised when a request is closed as not planned without a reason."""


class SERequestStatusTransitionError(SERequestStatusError):
    """Raised when a request cannot move to the status asked for."""


class SERequestStatusUnknownRequestError(SERequestStatusError):
    """Raised when no public reporter filed the request."""
