from __future__ import annotations


class SEInvalidMaskRegionException(Exception):
    """Exception raised when an invalid MaskRegion is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEMaskRegionInvalidHeightPx(SEInvalidMaskRegionException):
    """Exception raised when an invalid ``height_px`` is provided."""


class SEMaskRegionInvalidWidthPx(SEInvalidMaskRegionException):
    """Exception raised when an invalid ``width_px`` is provided."""


class SEMaskRegionInvalidXPx(SEInvalidMaskRegionException):
    """Exception raised when an invalid ``x_px`` is provided."""


class SEMaskRegionInvalidYPx(SEInvalidMaskRegionException):
    """Exception raised when an invalid ``y_px`` is provided."""
