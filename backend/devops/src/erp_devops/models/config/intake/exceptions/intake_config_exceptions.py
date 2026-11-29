from __future__ import annotations


class SEInvalidIntakeConfigException(Exception):
    """Exception raised when an invalid IntakeConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEIntakeConfigInvalidHdsCertifiedModelPath(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``hds_certified_model_path`` is provided."""


class SEIntakeConfigInvalidHealthSectors(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``health_sectors`` is provided."""


class SEIntakeConfigInvalidRecordsDir(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``records_dir`` is provided."""


class SEIntakeConfigInvalidRetryBaseWaitMs(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``retry_base_wait_ms`` is provided."""


class SEIntakeConfigInvalidSanitiserCatalogPath(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``sanitiser_catalog_path`` is provided."""


class SEIntakeConfigInvalidSecretsDir(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``secrets_dir`` is provided."""


class SEIntakeConfigInvalidSecurityTermsPath(SEInvalidIntakeConfigException):
    """Exception raised when an invalid ``security_terms_path`` is provided."""
