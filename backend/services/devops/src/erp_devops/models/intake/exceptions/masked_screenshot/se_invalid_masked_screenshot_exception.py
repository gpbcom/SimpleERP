from __future__ import annotations


class SEInvalidMaskedScreenshotException(Exception):
    """Exception raised when an invalid MaskedScreenshot is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
