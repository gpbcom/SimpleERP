from __future__ import annotations

# Standard library imports
from typing import ClassVar, List

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.github.issue.enums import UserLabel
from erp_models.records.github.issue.exceptions import (
    SEGithubIssueDraftInvalidBody,
    SEGithubIssueDraftInvalidLabels,
    SEGithubIssueDraftInvalidTitle,
)


class GithubIssueDraft(FrozenErpModel):
    """What the intake sends to open an issue, with the labels of a user issue (D433).

    Attributes:
        TITLE_MAX (int): The longest title, in characters.
        BODY_MAX (int): The longest body, in characters.
        title (str): The title of the issue.
        body (str): The body of the issue.
        labels (List[UserLabel]): The labels to put on it, with no duplicate and at most one component label.

    Notes:
        BR-F25-02 gives a draft one component label at most: ``USER-FEATURE-REQUEST`` and ``USER-REPORTED-BUG`` never
        go together.
    """

    TITLE_MAX: ClassVar[int] = 256
    BODY_MAX: ClassVar[int] = 65536

    model_config = ConfigDict(extra="forbid", frozen=True)

    title: str = Field(description="The title of the issue.")
    body: str = Field(description="The body of the issue.")
    labels: List[UserLabel] = Field(description="The labels to put on the issue.")

    @field_validator("title", mode="before")
    def validate_title(cls, value: JsonValue) -> JsonValue:
        """Validate ``title``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped title.

        Raises:
            SEGithubIssueDraftInvalidTitle: When it is not a string, is empty or is too long.
        """
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > cls.TITLE_MAX:
            raise SEGithubIssueDraftInvalidTitle(
                f"Invalid title: {value!r}. "  # noqa: E501
                f"Must be a non-empty string of at most {cls.TITLE_MAX} characters."
            )
        return value.strip()

    @field_validator("body", mode="before")
    def validate_body(cls, value: JsonValue) -> JsonValue:
        """Validate ``body``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped body.

        Raises:
            SEGithubIssueDraftInvalidBody: When it is not a string, is empty or is too long.
        """
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > cls.BODY_MAX:
            raise SEGithubIssueDraftInvalidBody(
                f"Invalid body of type {type(value).__name__}. "  # noqa: E501
                f"Must be a non-empty string of at most {cls.BODY_MAX} characters."
            )
        return value.strip()

    @field_validator("labels", mode="before")
    def validate_labels(cls, value: JsonValue) -> JsonValue:
        """Validate ``labels``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The labels, unchanged.

        Raises:
            SEGithubIssueDraftInvalidLabels: When it is not a non-empty list of known labels without duplicate.
        """
        known = {member.value for member in UserLabel}
        if not isinstance(value, (list, tuple)) or not value:
            raise SEGithubIssueDraftInvalidLabels(
                f"Invalid labels: {value!r}. "  # noqa: E501
                "Must be a non-empty list of labels."
            )
        names = [item.value if isinstance(item, UserLabel) else item for item in value]
        if any(not isinstance(name, str) or name not in known for name in names):
            raise SEGithubIssueDraftInvalidLabels(
                f"Invalid labels: {value!r}. "  # noqa: E501
                f"Each must be one of {sorted(known)}."
            )
        if len(set(names)) != len(names):
            raise SEGithubIssueDraftInvalidLabels(
                f"Invalid labels: {value!r}. "  # noqa: E501
                "Must hold no duplicate."
            )
        return value

    @model_validator(mode="after")
    def validate_one_component_label(self) -> GithubIssueDraft:
        """Refuse both component labels on one draft.

        Returns:
            GithubIssueDraft: The draft, unchanged.

        Raises:
            SEGithubIssueDraftInvalidLabels: When it holds ``USER-FEATURE-REQUEST`` and ``USER-REPORTED-BUG``.
        """
        if UserLabel.USER_FEATURE_REQUEST in self.labels and UserLabel.USER_REPORTED_BUG in self.labels:
            raise SEGithubIssueDraftInvalidLabels(
                f"Invalid labels: {[str(label) for label in self.labels]!r}. "  # noqa: E501
                "Must hold one component label at most."
            )
        return self
