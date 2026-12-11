from __future__ import annotations

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.github.advisory.exceptions import SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl


class GithubAdvisory(FrozenErpModel):
    """The part of GitHub's answer to a private advisory creation that the intake keeps (BR-F25-12).

    Attributes:
        ghsa_id (str): The GHSA identifier of the advisory, empty when not known.
        html_url (str): The address of the advisory's page, empty when not known.

    Notes:
        Every field has a default so that a stand-in server can answer the empty value.
    """

    model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)

    ghsa_id: str = Field(default="", description="The GHSA identifier of the advisory.")
    html_url: str = Field(default="", description="The address of the advisory's page.")

    @field_validator("ghsa_id", mode="before")
    def validate_ghsa_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``ghsa_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The identifier, or the default for ``None``.

        Raises:
            SEGithubAdvisoryInvalidGhsaId: When it is not a string.
        """
        if value is None:
            return cls.model_fields["ghsa_id"].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise SEGithubAdvisoryInvalidGhsaId(
                f"Invalid ghsa_id: {value!r}. "  # noqa: E501
                "Must be a string."
            )
        return value.strip()

    @field_validator("html_url", mode="before")
    def validate_html_url(cls, value: JsonValue) -> JsonValue:
        """Validate ``html_url``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The address, or the default for ``None``.

        Raises:
            SEGithubAdvisoryInvalidHtmlUrl: When it is not a string.
        """
        if value is None:
            return cls.model_fields["html_url"].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise SEGithubAdvisoryInvalidHtmlUrl(
                f"Invalid html_url: {value!r}. "  # noqa: E501
                "Must be a string."
            )
        return value.strip()
