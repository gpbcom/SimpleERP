from __future__ import annotations

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.github.exceptions import (
    SEGithubInstallationTokenInvalidExpiresAt,
    SEGithubInstallationTokenInvalidToken,
)


class GithubInstallationToken(FrozenErpModel):
    """The installation access token that GitHub answers to the App's request.

    Attributes:
        token (str): The token, a secret, empty when not known.
        expires_at (str): When the token expires, as GitHub writes it, empty when not known.

    Notes:
        - **The token is a secret**: its field is left out of ``repr``, and no message quotes a value.
        - Every field has a default so that a stand-in server can answer the empty value.
    """

    model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)

    token: str = Field(default="", repr=False, description="The installation access token, a secret.")
    expires_at: str = Field(default="", description="When the token expires, as GitHub writes it.")

    @field_validator("token", mode="before")
    def validate_token(cls, value: JsonValue) -> JsonValue:
        """Validate ``token``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The token, or the default for ``None``.

        Raises:
            SEGithubInstallationTokenInvalidToken: When it is not a string.
        """
        if value is None:
            return cls.model_fields["token"].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise SEGithubInstallationTokenInvalidToken(
                f"Invalid token of type {type(value).__name__}. "  # noqa: E501
                "Must be a string."
            )
        return value.strip()

    @field_validator("expires_at", mode="before")
    def validate_expires_at(cls, value: JsonValue) -> JsonValue:
        """Validate ``expires_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The date, or the default for ``None``.

        Raises:
            SEGithubInstallationTokenInvalidExpiresAt: When it is not a string.
        """
        if value is None:
            return cls.model_fields["expires_at"].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise SEGithubInstallationTokenInvalidExpiresAt(
                f"Invalid expires_at: {value!r}. "  # noqa: E501
                "Must be a string."
            )
        return value.strip()
