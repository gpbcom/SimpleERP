from __future__ import annotations

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.github.issue.exceptions import SEGithubIssueQueryInvalidLabel


class GithubIssueQuery(FrozenErpModel):
    """What ``GithubIssueRepository.list`` asks: the issues that carry one label.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        label (str): The label the issues must carry.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    label: str = Field(description="The label the issues must carry.")

    ##############
    # Validators #
    ##############

    @field_validator("label", mode="before")
    def validate_label(cls, value: JsonValue) -> JsonValue:
        """Validate ``label``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped label.

        Raises:
            SEGithubIssueQueryInvalidLabel: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEGithubIssueQueryInvalidLabel(
                f"Invalid label: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()
