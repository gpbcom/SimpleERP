from __future__ import annotations


class SEInvalidMaskRegionException(Exception):
    """Exception raised when an invalid MaskRegion is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """
