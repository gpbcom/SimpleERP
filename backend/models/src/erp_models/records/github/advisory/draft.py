from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.github.advisory.exceptions import (
    SEGithubAdvisoryDraftInvalidDescription,
    SEGithubAdvisoryDraftInvalidSummary,
)


class GithubAdvisoryDraft(FrozenErpModel):
    """What the intake sends to open a private security advisory (BR-F25-12).

    Attributes:
        SUMMARY_MAX (int): The longest summary GitHub accepts, in characters.
        DESCRIPTION_MAX (int): The longest description GitHub accepts, in characters.
        summary (str): The one-line summary of the report.
        description (str): The full description of the report.

    Notes:
        **No message quotes a value**: the text of a security report stays private.
    """

    SUMMARY_MAX: ClassVar[int] = 1024
    DESCRIPTION_MAX: ClassVar[int] = 65536

    model_config = ConfigDict(extra="forbid", frozen=True)

    summary: str = Field(description="The one-line summary of the report.")
    description: str = Field(description="The full description of the report.")

    @field_validator("summary", mode="before")
    def validate_summary(cls, value: JsonValue) -> JsonValue:
        """Validate ``summary``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped summary.

        Raises:
            SEGithubAdvisoryDraftInvalidSummary: When it is not a string, is empty or is too long.
        """
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > cls.SUMMARY_MAX:
            raise SEGithubAdvisoryDraftInvalidSummary(
                f"Invalid summary of type {type(value).__name__}. "  # noqa: E501
                f"Must be a non-empty string of at most {cls.SUMMARY_MAX} characters."
            )
        return value.strip()

    @field_validator("description", mode="before")
    def validate_description(cls, value: JsonValue) -> JsonValue:
        """Validate ``description``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped description.

        Raises:
            SEGithubAdvisoryDraftInvalidDescription: When it is not a string, is empty or is too long.
        """
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > cls.DESCRIPTION_MAX:
            raise SEGithubAdvisoryDraftInvalidDescription(
                f"Invalid description of type {type(value).__name__}. "  # noqa: E501
                f"Must be a non-empty string of at most {cls.DESCRIPTION_MAX} characters."
            )
        return value.strip()
