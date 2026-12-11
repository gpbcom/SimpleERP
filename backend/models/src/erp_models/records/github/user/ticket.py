from __future__ import annotations

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.erp_model import ErpModel
from erp_models.records.github.issue.enums import UserTicketLabel
from erp_models.records.github.user.exceptions import (
    SEUserTicketInvalidComponentLabel,
    SEUserTicketInvalidIssue,
    SEUserTicketInvalidReporters,
)


class UserTicket(ErpModel):
    """The ticket that gathers the duplicate requests of several customers (E-F25-03).

    Attributes:
        issue (int): The number of the ticket's issue.
        component_label (UserTicketLabel): The component label that says what the ticket gathers.
        reporters (int): How many customers reported the same thing.

    Notes:
        BR-F25-03 merges duplicates into one ticket, so ``reporters`` counts every customer and is never below 1.
    """

    model_config = ConfigDict(extra="forbid")

    issue: int = Field(description="The number of the ticket's issue, 1 or more.")
    component_label: UserTicketLabel = Field(description="The component label of the ticket.")
    reporters: int = Field(description="The count of customers who reported it, 1 or more.")

    @field_validator("issue", mode="before")
    def validate_issue(cls, value: JsonValue) -> JsonValue:
        """Validate ``issue``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEUserTicketInvalidIssue: When it is missing, not an integer or below 1.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise SEUserTicketInvalidIssue(
                f"Invalid issue: {value!r}. "  # noqa: E501
                "Must be an integer of 1 or more."
            )
        return value

    @field_validator("component_label", mode="before")
    def validate_component_label(cls, value: JsonValue) -> JsonValue:
        """Validate ``component_label``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The label, unchanged.

        Raises:
            SEUserTicketInvalidComponentLabel: When it is not a known user ticket label.
        """
        if isinstance(value, UserTicketLabel):
            return value
        if not isinstance(value, str) or value not in {member.value for member in UserTicketLabel}:
            raise SEUserTicketInvalidComponentLabel(
                f"Invalid component_label: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in UserTicketLabel]}."
            )
        return value

    @field_validator("reporters", mode="before")
    def validate_reporters(cls, value: JsonValue) -> JsonValue:
        """Validate ``reporters``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The count, unchanged.

        Raises:
            SEUserTicketInvalidReporters: When it is missing, not an integer or below 1.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise SEUserTicketInvalidReporters(
                f"Invalid reporters: {value!r}. "  # noqa: E501
                "Must be an integer of 1 or more."
            )
        return value
