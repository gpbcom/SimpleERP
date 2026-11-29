from __future__ import annotations


class SEInvalidMaskedScreenshotException(Exception):
    """Exception raised when an invalid MaskedScreenshot is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEMaskedScreenshotInvalidPngBase64(SEInvalidMaskedScreenshotException):
    """Exception raised when an invalid ``png_base64`` is provided."""
