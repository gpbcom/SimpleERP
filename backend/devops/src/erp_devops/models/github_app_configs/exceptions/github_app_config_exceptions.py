from __future__ import annotations


class SEInvalidGithubAppConfigException(Exception):
    """Exception raised when an invalid GithubAppConfig is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEGithubAppConfigInvalidApiUrl(SEInvalidGithubAppConfigException):
    """Exception raised when an invalid ``api_url`` is provided."""


class SEGithubAppConfigInvalidAppId(SEInvalidGithubAppConfigException):
    """Exception raised when an invalid ``app_id`` is provided."""


class SEGithubAppConfigInvalidInstallationId(SEInvalidGithubAppConfigException):
    """Exception raised when an invalid ``installation_id`` is provided."""


class SEGithubAppConfigInvalidOwner(SEInvalidGithubAppConfigException):
    """Exception raised when an invalid ``owner`` is provided."""


class SEGithubAppConfigInvalidPrivateKeyKey(SEInvalidGithubAppConfigException):
    """Exception raised when an invalid ``private_key_key`` is provided."""


class SEGithubAppConfigInvalidRepository(SEInvalidGithubAppConfigException):
    """Exception raised when an invalid ``repository`` is provided."""


class SEGithubAppConfigInvalidTimeoutS(SEInvalidGithubAppConfigException):
    """Exception raised when an invalid ``timeout_s`` is provided."""
