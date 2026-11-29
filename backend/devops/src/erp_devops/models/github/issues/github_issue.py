from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_devops.models.github.issues.exceptions import (
    SEGithubIssueInvalidHtmlUrl,
    SEGithubIssueInvalidId,
    SEGithubIssueInvalidNumber,
)


class GithubIssue(BaseModel):
    """The part of GitHub's answer to an issue creation that the intake keeps.

    Attributes:
        id (int): The global id of the issue, 0 when not known.
        number (int): The number of the issue in its repository, 0 when not known.
        html_url (str): The address of the issue's page, empty when not known.

    Notes:
        Every field has a default so that a stand-in server can answer the empty value.
    """

    model_config = ConfigDict(extra="forbid", frozen=True, validate_default=True)

    id: int = Field(default=0, description="The global id of the issue.")
    number: int = Field(default=0, description="The number of the issue in its repository.")
    html_url: str = Field(default="", description="The address of the issue's page.")

    @field_validator("id", mode="before")
    def validate_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The id, or the default for ``None``.

        Raises:
            SEGithubIssueInvalidId: When it is not an integer of 0 or more.
        """
        if value is None:
            return cls.model_fields["id"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise SEGithubIssueInvalidId(
                f"Invalid id: {value!r}. "  # noqa: E501
                "Must be an integer of 0 or more."
            )
        return value

    @field_validator("number", mode="before")
    def validate_number(cls, value: JsonValue) -> JsonValue:
        """Validate ``number``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default for ``None``.

        Raises:
            SEGithubIssueInvalidNumber: When it is not an integer of 0 or more.
        """
        if value is None:
            return cls.model_fields["number"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise SEGithubIssueInvalidNumber(
                f"Invalid number: {value!r}. "  # noqa: E501
                "Must be an integer of 0 or more."
            )
        return value

    @field_validator("html_url", mode="before")
    def validate_html_url(cls, value: JsonValue) -> JsonValue:
        """Validate ``html_url``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The address, or the default for ``None``.

        Raises:
            SEGithubIssueInvalidHtmlUrl: When it is not a string.
        """
        if value is None:
            return cls.model_fields["html_url"].get_default(call_default_factory=True)
        if not isinstance(value, str):
            raise SEGithubIssueInvalidHtmlUrl(
                f"Invalid html_url: {value!r}. "  # noqa: E501
                "Must be a string."
            )
        return value.strip()
