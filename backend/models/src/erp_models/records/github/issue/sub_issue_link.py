from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.github.issue.exceptions import SEGithubSubIssueLinkInvalidSubIssueId


class GithubSubIssueLink(FrozenErpModel):
    """What ``GithubIssueRepository.link`` takes: the sub-issue to attach to a parent issue.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        SUB_ISSUE_ID_MIN (int): The smallest sub-issue identifier.
        sub_issue_id (int): The GitHub identifier of the sub-issue, not its number.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    SUB_ISSUE_ID_MIN: ClassVar[int] = 1

    sub_issue_id: int = Field(description="The GitHub identifier of the sub-issue, not its number.")

    ##############
    # Validators #
    ##############

    @field_validator("sub_issue_id", mode="before")
    def validate_sub_issue_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``sub_issue_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The identifier.

        Raises:
            SEGithubSubIssueLinkInvalidSubIssueId: When it is not an integer of at least the minimum.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.SUB_ISSUE_ID_MIN:
            raise SEGithubSubIssueLinkInvalidSubIssueId(
                f"Invalid sub_issue_id: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.SUB_ISSUE_ID_MIN}."
            )
        return value
