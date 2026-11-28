from __future__ import annotations

from erp_devops.service.screenshots.exceptions.se_screenshot_error import SEScreenshotError


class SEScreenshotUnreadableError(SEScreenshotError):
    """Raised when the bytes of a screenshot cannot be decoded as an image."""
