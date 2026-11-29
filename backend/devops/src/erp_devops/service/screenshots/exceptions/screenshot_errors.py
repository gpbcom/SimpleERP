from __future__ import annotations


class SEScreenshotError(Exception):
    """Base class for every error raised while masking a screenshot."""


class SEScreenshotUnreadableError(SEScreenshotError):
    """Raised when the bytes of a screenshot cannot be decoded as an image."""
