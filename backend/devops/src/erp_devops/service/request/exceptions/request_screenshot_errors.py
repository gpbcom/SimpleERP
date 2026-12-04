from __future__ import annotations


class SERequestScreenshotError(Exception):
    """Base class for every error raised while masking a screenshot."""


class SERequestScreenshotUnreadableError(SERequestScreenshotError):
    """Raised when the bytes of a screenshot cannot be decoded as an image."""
