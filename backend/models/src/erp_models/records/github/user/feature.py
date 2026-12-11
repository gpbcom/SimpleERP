from __future__ import annotations

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.erp_model import ErpModel
from erp_models.records.github.issue.enums import UserFeatureLabel
from erp_models.records.github.user.exceptions import (
    SEUserFeatureInvalidIssue,
    SEUserFeatureInvalidLabel,
    SEUserFeatureInvalidTicket,
)


class UserFeature(ErpModel):
    """The link between a customer's feature request and the one ticket that carries it (E-F25-02).

    Attributes:
        issue (int): The number of the customer's issue.
        label (UserFeatureLabel): The family label of the issue.
        ticket (int): The number of the ticket the issue is bound to.

    Notes:
        BR-F25-02 gives one user feature one ticket, so ``ticket`` is a single number and never a list.
    """

    model_config = ConfigDict(extra="forbid")

    issue: int = Field(description="The number of the customer's issue, 1 or more.")
    label: UserFeatureLabel = Field(description="The family label of the issue.")
    ticket: int = Field(description="The number of the one ticket the issue is bound to, 1 or more.")

    @field_validator("issue", mode="before")
    def validate_issue(cls, value: JsonValue) -> JsonValue:
        """Validate ``issue``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEUserFeatureInvalidIssue: When it is missing, not an integer or below 1.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise SEUserFeatureInvalidIssue(
                f"Invalid issue: {value!r}. "  # noqa: E501
                "Must be an integer of 1 or more."
            )
        return value

    @field_validator("label", mode="before")
    def validate_label(cls, value: JsonValue) -> JsonValue:
        """Validate ``label``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The label, unchanged.

        Raises:
            SEUserFeatureInvalidLabel: When it is not a known user feature label.
        """
        if isinstance(value, UserFeatureLabel):
            return value
        if not isinstance(value, str) or value not in {member.value for member in UserFeatureLabel}:
            raise SEUserFeatureInvalidLabel(
                f"Invalid label: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in UserFeatureLabel]}."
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
            SEUserFeatureInvalidTicket: When it is missing, not an integer or below 1.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise SEUserFeatureInvalidTicket(
                f"Invalid ticket: {value!r}. "  # noqa: E501
                "Must be an integer of 1 or more."
            )
        return value
