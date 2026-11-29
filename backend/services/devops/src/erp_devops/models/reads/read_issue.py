from __future__ import annotations

# Standard library imports
from typing import ClassVar, List

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_devops.models.reads.exceptions import (
    SEReadIssueInvalidLabels,
    SEReadIssueInvalidNumber,
    SEReadIssueInvalidUpdatedAt,
)


class ReadIssue(BaseModel):
    """What the service keeps of a GitHub issue it reads.

    Attributes:
        NUMBER_MIN (int): The smallest ``number``.
        number (int): The number of the issue, 1 or more.
        labels (List[str]): The names of the labels of the issue.
        updated_at (str): When the issue changed last, as GitHub writes it.

    Notes:
        GitHub sends many more fields, and every one the lists do not need is left out.
    """

    NUMBER_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid")

    number: int = Field(description="The number of the issue, 1 or more.")
    labels: List[str] = Field(default_factory=list, description="The names of the labels of the issue.")
    updated_at: str = Field(description="When the issue changed last, as GitHub writes it.")

    ##############
    # Validators #
    ##############

    @field_validator("number", mode="before")
    def validate_number(cls, value: JsonValue) -> JsonValue:
        """Validate ``number``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEReadIssueInvalidNumber: When it is not an integer of ``NUMBER_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.NUMBER_MIN:
            raise SEReadIssueInvalidNumber(
                f"Invalid number: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.NUMBER_MIN} or more."
            )
        return value

    @field_validator("labels", mode="before")
    def validate_labels(cls, value: JsonValue) -> JsonValue:
        """Validate ``labels``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped labels, or the default when ``None``.

        Raises:
            SEReadIssueInvalidLabels: When it is not a list of non-empty texts.
        """
        if value is None:
            return cls.model_fields["labels"].get_default(call_default_factory=True)
        if not isinstance(value, list) or not all(isinstance(label, str) and label.strip() for label in value):
            raise SEReadIssueInvalidLabels(
                f"Invalid labels: {value!r}. "  # noqa: E501
                "Must be a list of non-empty texts."
            )
        return [str(label).strip() for label in value]

    @field_validator("updated_at", mode="before")
    def validate_updated_at(cls, value: JsonValue) -> JsonValue:
        """Validate ``updated_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEReadIssueInvalidUpdatedAt: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEReadIssueInvalidUpdatedAt(
                f"Invalid updated_at: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()
