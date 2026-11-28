from __future__ import annotations

from erp_devops.models.intake.exceptions.masked_screenshot.se_invalid_masked_screenshot_exception import (
    SEInvalidMaskedScreenshotException,
)


class SEMaskedScreenshotInvalidPngBase64(SEInvalidMaskedScreenshotException):
    """Exception raised when an invalid ``png_base64`` is provided."""
