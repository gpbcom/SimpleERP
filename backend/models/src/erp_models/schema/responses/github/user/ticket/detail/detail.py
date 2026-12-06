from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.records.github.issue.enums import UserTicketLabel
from erp_models.schema.requests.github.read.enums import TicketState
from erp_models.schema.responses.github.user.feature.item.item import UserFeatureItem
from erp_models.schema.responses.github.user.ticket.detail.exceptions import (
    SEUserTicketDetailFeatureMismatch,
    SEUserTicketDetailInvalidComponentLabel,
    SEUserTicketDetailInvalidFeature,
    SEUserTicketDetailInvalidIssue,
    SEUserTicketDetailInvalidReporters,
    SEUserTicketDetailInvalidState,
    SEUserTicketDetailInvalidTriage,
)
from erp_models.schema.responses.request.triage_summary.triage_summary import TriageSummary


class UserTicketDetail(BaseModel):
    """A filed USER ticket with its feature and its triage, as S-F25-03 shows it (E-F25-02, E-F25-03, E-F25-11).

    Attributes:
        ISSUE_MIN (int): The smallest ``issue``.
        REPORTERS_MIN (int): The smallest ``reporters``.
        issue (int): The number of the ticket issue, 1 or more.
        component_label (UserTicketLabel): The component label of the ticket.
        reporters (int): How many customers reported it, 1 or more.
        state (TicketState): The state of the ticket.
        feature (UserFeatureItem): The USER feature of the ticket.
        triage (TriageSummary): The triage of the ticket.

    Notes:
        **The feature belongs to the ticket**: ``feature.ticket`` is ``issue`` (BR-F25-02).
    """

    ISSUE_MIN: ClassVar[int] = 1
    REPORTERS_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid")

    issue: int = Field(description="The number of the ticket issue, 1 or more.")
    component_label: UserTicketLabel = Field(description="The component label of the ticket.")
    reporters: int = Field(description="How many customers reported it, 1 or more.")
    state: TicketState = Field(default=TicketState.OPEN, description="The state of the ticket.")
    feature: UserFeatureItem = Field(description="The USER feature of the ticket.")
    triage: TriageSummary = Field(description="The triage of the ticket.")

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
            SEUserTicketDetailInvalidIssue: When it is not an integer of ``ISSUE_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.ISSUE_MIN:
            raise SEUserTicketDetailInvalidIssue(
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
            SEUserTicketDetailInvalidComponentLabel: When it is not one of the members of ``UserTicketLabel``.
        """
        if isinstance(value, UserTicketLabel):
            return value
        if not isinstance(value, str) or value not in {member.value for member in UserTicketLabel}:
            raise SEUserTicketDetailInvalidComponentLabel(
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
            SEUserTicketDetailInvalidReporters: When it is not an integer of ``REPORTERS_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REPORTERS_MIN:
            raise SEUserTicketDetailInvalidReporters(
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
            SEUserTicketDetailInvalidState: When it is not one of the members of ``TicketState``.
        """
        if value is None:
            return cls.model_fields["state"].get_default(call_default_factory=True)
        if isinstance(value, TicketState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in TicketState}:
            raise SEUserTicketDetailInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in TicketState)}."
            )
        return value

    @field_validator("feature", mode="before")
    def validate_feature(cls, value: JsonValue) -> JsonValue:
        """Validate ``feature``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The ``UserFeatureItem``, or its fields.

        Raises:
            SEUserTicketDetailInvalidFeature: When it is not a ``UserFeatureItem`` or its fields.
        """
        if isinstance(value, (UserFeatureItem, dict)):
            return value
        raise SEUserTicketDetailInvalidFeature(
            f"Invalid feature: {value!r}. "  # noqa: E501
            "Must be a UserFeatureItem or its fields."
        )

    @field_validator("triage", mode="before")
    def validate_triage(cls, value: JsonValue) -> JsonValue:
        """Validate ``triage``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The ``TriageSummary``, or its fields.

        Raises:
            SEUserTicketDetailInvalidTriage: When it is not a ``TriageSummary`` or its fields.
        """
        if isinstance(value, (TriageSummary, dict)):
            return value
        raise SEUserTicketDetailInvalidTriage(
            f"Invalid triage: {value!r}. "  # noqa: E501
            "Must be a TriageSummary or its fields."
        )

    @model_validator(mode="after")
    def validate_feature_belongs_to_ticket(self) -> UserTicketDetail:
        """Check that the feature is the one of this ticket.

        Returns:
            UserTicketDetail: The same model.

        Raises:
            SEUserTicketDetailFeatureMismatch: When ``feature.ticket`` is not ``issue``.
        """
        if self.feature.ticket != self.issue:
            raise SEUserTicketDetailFeatureMismatch(
                f"Invalid feature: {self.feature.ticket!r}. "  # noqa: E501
                f"Must be a feature of the ticket {self.issue}."
            )
        return self
