from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.records.github.issue.enums import UserTicketLabel
from erp_models.schema.requests.github.read.enums import TicketState
from erp_models.schema.responses.github.user.ticket.item.exceptions import (
    SEUserTicketItemInvalidComponentLabel,
    SEUserTicketItemInvalidIssue,
    SEUserTicketItemInvalidReporters,
    SEUserTicketItemInvalidState,
)


class UserTicketItem(BaseModel):
    """One USER ticket of the list (E-F25-03).

    Attributes:
        ISSUE_MIN (int): The smallest ``issue``.
        REPORTERS_MIN (int): The smallest ``reporters``.
        issue (int): The number of the ticket issue, 1 or more.
        component_label (UserTicketLabel): The component label of the ticket.
        reporters (int): How many customers reported it, 1 or more.
        state (TicketState): The state of the ticket.

    Notes:
        The state comes from the labels of the issue, open when none says otherwise.
    """

    ISSUE_MIN: ClassVar[int] = 1
    REPORTERS_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid")

    issue: int = Field(description="The number of the ticket issue, 1 or more.")
    component_label: UserTicketLabel = Field(description="The component label of the ticket.")
    reporters: int = Field(description="How many customers reported it, 1 or more.")
    state: TicketState = Field(default=TicketState.OPEN, description="The state of the ticket.")

    ##############
    # Validators #
    ##############

    @field_validator("issue", mode="before")
    def validate_issue(cls, value: JsonValue) -> JsonValue:
        """Validate ``issue``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEUserTicketItemInvalidIssue: When it is not an integer of ``ISSUE_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.ISSUE_MIN:
            raise SEUserTicketItemInvalidIssue(
                f"Invalid issue: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.ISSUE_MIN} or more."
            )
        return value

    @field_validator("component_label", mode="before")
    def validate_component_label(cls, value: JsonValue) -> JsonValue:
        """Validate ``component_label``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``UserTicketLabel`` or its value.

        Raises:
            SEUserTicketItemInvalidComponentLabel: When it is not one of the members of ``UserTicketLabel``.
        """
        if isinstance(value, UserTicketLabel):
            return value
        if not isinstance(value, str) or value not in {member.value for member in UserTicketLabel}:
            raise SEUserTicketItemInvalidComponentLabel(
                f"Invalid component_label: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in UserTicketLabel)}."
            )
        return value

    @field_validator("reporters", mode="before")
    def validate_reporters(cls, value: JsonValue) -> JsonValue:
        """Validate ``reporters``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEUserTicketItemInvalidReporters: When it is not an integer of ``REPORTERS_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REPORTERS_MIN:
            raise SEUserTicketItemInvalidReporters(
                f"Invalid reporters: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REPORTERS_MIN} or more."
            )
        return value

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``TicketState`` or its value, or the default when ``None``.

        Raises:
            SEUserTicketItemInvalidState: When it is not one of the members of ``TicketState``.
        """
        if value is None:
            return cls.model_fields["state"].get_default(call_default_factory=True)
        if isinstance(value, TicketState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in TicketState}:
            raise SEUserTicketItemInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in TicketState)}."
            )
        return value
