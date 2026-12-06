from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.records.github.issue.enums import UserFeatureLabel
from erp_models.schema.requests.github.read.enums import FeatureState
from erp_models.schema.responses.github.user.feature.item.exceptions import (
    SEUserFeatureItemInvalidIssue,
    SEUserFeatureItemInvalidLabel,
    SEUserFeatureItemInvalidState,
    SEUserFeatureItemInvalidTicket,
)


class UserFeatureItem(BaseModel):
    """One USER feature of the list (E-F25-02).

    Attributes:
        ISSUE_MIN (int): The smallest ``issue``.
        TICKET_MIN (int): The smallest ``ticket``.
        issue (int): The number of the feature issue, 1 or more.
        label (UserFeatureLabel): The family label of the feature.
        ticket (int): The number of the ticket issue of the feature, 1 or more.
        state (FeatureState): The state of the feature.

    Notes:
        The state is always active: the entity has no other state.
    """

    ISSUE_MIN: ClassVar[int] = 1
    TICKET_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid")

    issue: int = Field(description="The number of the feature issue, 1 or more.")
    label: UserFeatureLabel = Field(description="The family label of the feature.")
    ticket: int = Field(description="The number of the ticket issue of the feature, 1 or more.")
    state: FeatureState = Field(default=FeatureState.ACTIVE, description="The state of the feature.")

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
            SEUserFeatureItemInvalidIssue: When it is not an integer of ``ISSUE_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.ISSUE_MIN:
            raise SEUserFeatureItemInvalidIssue(
                f"Invalid issue: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.ISSUE_MIN} or more."
            )
        return value

    @field_validator("label", mode="before")
    def validate_label(cls, value: JsonValue) -> JsonValue:
        """Validate ``label``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``UserFeatureLabel`` or its value.

        Raises:
            SEUserFeatureItemInvalidLabel: When it is not one of the members of ``UserFeatureLabel``.
        """
        if isinstance(value, UserFeatureLabel):
            return value
        if not isinstance(value, str) or value not in {member.value for member in UserFeatureLabel}:
            raise SEUserFeatureItemInvalidLabel(
                f"Invalid label: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in UserFeatureLabel)}."
            )
        return value

    @field_validator("ticket", mode="before")
    def validate_ticket(cls, value: JsonValue) -> JsonValue:
        """Validate ``ticket``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEUserFeatureItemInvalidTicket: When it is not an integer of ``TICKET_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TICKET_MIN:
            raise SEUserFeatureItemInvalidTicket(
                f"Invalid ticket: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.TICKET_MIN} or more."
            )
        return value

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``FeatureState`` or its value, or the default when ``None``.

        Raises:
            SEUserFeatureItemInvalidState: When it is not one of the members of ``FeatureState``.
        """
        if value is None:
            return cls.model_fields["state"].get_default(call_default_factory=True)
        if isinstance(value, FeatureState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in FeatureState}:
            raise SEUserFeatureItemInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in FeatureState)}."
            )
        return value
