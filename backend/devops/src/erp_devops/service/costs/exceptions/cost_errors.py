from __future__ import annotations


class SECostError(Exception):
    """Base class for every error raised while computing what the agents' runs cost."""


class SECostRequestUnknownError(SECostError):
    """Raised when a request is not a request number."""


class SECostRunUnknownError(SECostError):
    """Raised when a run is not recorded."""
