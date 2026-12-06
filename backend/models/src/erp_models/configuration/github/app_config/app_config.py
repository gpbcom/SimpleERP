from __future__ import annotations

# Standard library imports
from typing import ClassVar, Optional

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.github.app_config.exceptions.github_app_config_exceptions import (
    SEGithubAppConfigInvalidApiUrl,
    SEGithubAppConfigInvalidAppId,
    SEGithubAppConfigInvalidInstallationId,
    SEGithubAppConfigInvalidOwner,
    SEGithubAppConfigInvalidPrivateKeyKey,
    SEGithubAppConfigInvalidRepository,
    SEGithubAppConfigInvalidTimeoutS,
)


class GithubAppConfig(BaseModel):
    """How the intake reaches GitHub as its App (D435).

    Attributes:
        TIMEOUT_S_MIN (float): The smallest timeout of a call to GitHub, in seconds.
        TIMEOUT_S_MAX (float): The largest timeout of a call to GitHub, in seconds.
        model_config (ConfigDict): Unknown keys are refused, and defaults are validated.
        api_url (str): The base address of the GitHub API, without a trailing slash.
        owner (str): The owner of the repository the issues are created in.
        repository (str): The repository the issues are created in.
        app_id (Optional[int]): The identifier of the GitHub App, set by the deployment.
        installation_id (Optional[int]): The identifier of the App's installation, set by the deployment.
        private_key_key (str): The name of the secret store entry that holds the App's private key.
        timeout_s (float): The timeout of a call to GitHub, in seconds.

    Notes:
        - **``private_key_key`` names a secret entry and never holds the key itself**: a value that looks like a
          PEM block is refused.
        - ``app_id`` and ``installation_id`` are ``None`` in ``conf/app.yaml``, and the deployment sets them through
          the ``ERP_`` environment overrides.
    """

    TIMEOUT_S_MIN: ClassVar[float] = 0.1
    TIMEOUT_S_MAX: ClassVar[float] = 60

    model_config = ConfigDict(extra="forbid", validate_default=True)

    api_url: str = Field(default="https://api.github.com", description="The base address of the GitHub API.")
    owner: str = Field(default="gpbcom", description="The owner of the repository the issues are created in.")
    repository: str = Field(default="SimpleERP", description="The repository the issues are created in.")
    app_id: Optional[int] = Field(default=None, description="The identifier of the GitHub App.")
    installation_id: Optional[int] = Field(default=None, description="The identifier of the App's installation.")
    private_key_key: str = Field(
        default="devops-intake-app-private-key",
        description="The name of the secret store entry that holds the App's private key.",
    )
    timeout_s: float = Field(default=10.0, description="The timeout of a call to GitHub, in seconds.")

    @field_validator("api_url", mode="before")
    def validate_api_url(cls, value: JsonValue) -> JsonValue:
        """Validate ``api_url``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The address without its trailing slash, or the default when it is ``None``.

        Raises:
            SEGithubAppConfigInvalidApiUrl: When it is not an ``http://`` or ``https://`` address.
        """
        if value is None:
            return cls.model_fields["api_url"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip().startswith(("http://", "https://")):
            raise SEGithubAppConfigInvalidApiUrl(
                f"Invalid api_url: {value!r}. "  # noqa: E501
                "Must be an http:// or https:// address."
            )
        return value.strip().rstrip("/")

    @field_validator("owner", mode="before")
    def validate_owner(cls, value: JsonValue) -> JsonValue:
        """Validate ``owner``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped owner, or the default when it is ``None``.

        Raises:
            SEGithubAppConfigInvalidOwner: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["owner"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEGithubAppConfigInvalidOwner(
                f"Invalid owner: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("repository", mode="before")
    def validate_repository(cls, value: JsonValue) -> JsonValue:
        """Validate ``repository``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped repository, or the default when it is ``None``.

        Raises:
            SEGithubAppConfigInvalidRepository: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["repository"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEGithubAppConfigInvalidRepository(
                f"Invalid repository: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("app_id", mode="before")
    def validate_app_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``app_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The identifier, or ``None`` when none is set.

        Raises:
            SEGithubAppConfigInvalidAppId: When it is not a positive integer.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise SEGithubAppConfigInvalidAppId(
                f"Invalid app_id: {value!r}. "  # noqa: E501
                "Must be a positive integer."
            )
        return value

    @field_validator("installation_id", mode="before")
    def validate_installation_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``installation_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The identifier, or ``None`` when none is set.

        Raises:
            SEGithubAppConfigInvalidInstallationId: When it is not a positive integer.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise SEGithubAppConfigInvalidInstallationId(
                f"Invalid installation_id: {value!r}. "  # noqa: E501
                "Must be a positive integer."
            )
        return value

    @field_validator("private_key_key", mode="before")
    def validate_private_key_key(cls, value: JsonValue) -> JsonValue:
        """Validate ``private_key_key``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped entry name, or the default when it is ``None``.

        Raises:
            SEGithubAppConfigInvalidPrivateKeyKey: When it is not a single-line, non-empty entry name.
        """
        if value is None:
            return cls.model_fields["private_key_key"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip() or "\n" in value or "-----" in value:
            raise SEGithubAppConfigInvalidPrivateKeyKey(
                "Invalid private_key_key. "  # noqa: E501
                "Must be the name of a secret store entry on one line, never the key itself."
            )
        return value.strip()

    @field_validator("timeout_s", mode="before")
    def validate_timeout_s(cls, value: JsonValue) -> JsonValue:
        """Validate ``timeout_s``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The timeout, or the default when it is ``None``.

        Raises:
            SEGithubAppConfigInvalidTimeoutS: When it is not a number in the bounds.
        """
        if value is None:
            return cls.model_fields["timeout_s"].get_default(call_default_factory=True)
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not cls.TIMEOUT_S_MIN <= value <= cls.TIMEOUT_S_MAX
        ):
            raise SEGithubAppConfigInvalidTimeoutS(
                f"Invalid timeout_s: {value!r}. "  # noqa: E501
                f"Must be in [{cls.TIMEOUT_S_MIN}, {cls.TIMEOUT_S_MAX}]."
            )
        return value
