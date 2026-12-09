from __future__ import annotations


class SEInvalidCopiesConfigException(Exception):
    """Exception raised when an invalid CopiesConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SECopiesConfigInvalidAuditPath(SEInvalidCopiesConfigException):
    """Exception raised when an invalid ``audit_path`` is provided."""


class SECopiesConfigInvalidCopiesDir(SEInvalidCopiesConfigException):
    """Exception raised when an invalid ``copies_dir`` is provided."""


class SECopiesConfigInvalidHdsCertifiedPath(SEInvalidCopiesConfigException):
    """Exception raised when an invalid ``hds_certified_path`` is provided."""


class SECopiesConfigInvalidHealthDataSectors(SEInvalidCopiesConfigException):
    """Exception raised when an invalid ``health_data_sectors`` is provided."""


class SECopiesConfigInvalidMaskingCatalogPath(SEInvalidCopiesConfigException):
    """Exception raised when an invalid ``masking_catalog_path`` is provided."""


class SECopiesConfigInvalidSourceDir(SEInvalidCopiesConfigException):
    """Exception raised when an invalid ``source_dir`` is provided."""
