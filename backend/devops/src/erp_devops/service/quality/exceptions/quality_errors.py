from __future__ import annotations


class SEQualityError(Exception):
    """Base class for every error raised while measuring the quality of the agents' work."""


class SEQualityInvalidPeriodError(SEQualityError):
    """Raised when the period of a quality report ends before it starts."""
