from __future__ import annotations


class SEInvalidMaskingCatalogException(Exception):
    """Exception raised when an invalid MaskingCatalog is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEMaskingCatalogInvalidCountries(SEInvalidMaskingCatalogException):
    """Exception raised when an invalid ``countries`` is provided."""


class SEMaskingCatalogInvalidMask(SEInvalidMaskingCatalogException):
    """Exception raised when an invalid ``mask`` is provided."""


class SEMaskingCatalogUnreadable(SEInvalidMaskingCatalogException):
    """Exception raised when the MaskingCatalog file cannot be read."""
