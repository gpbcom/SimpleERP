from __future__ import annotations

# Standard library imports
from typing import ClassVar, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.intake.exceptions import (
    SEIntakeRecordInvalidAdvisoryId,
    SEIntakeRecordInvalidFeatureNumber,
    SEIntakeRecordInvalidFiled,
    SEIntakeRecordInvalidRoute,
    SEIntakeRecordInvalidSubIssueLinked,
    SEIntakeRecordInvalidTicketId,
    SEIntakeRecordInvalidTicketNumber,
)
from erp_models.schema.requests.request.intake.enums import IntakeRoute
from erp_models.schema.requests.request.intake.submission import IntakeSubmission


class IntakeRecord(FrozenErpModel):
    """The stored state of one submission: its route and what was filed so far (UC-F25-01, UC-F25-02).

    Attributes:
        NUMBER_MIN (int): The smallest issue number or identifier.
        submission (IntakeSubmission): The submission as received.
        route (IntakeRoute): Where it is filed.
        feature_number (Optional[int]): The number of the user feature issue, once created.
        ticket_number (Optional[int]): The number of the user ticket issue, once created.
        ticket_id (Optional[int]): The identifier of the user ticket issue, once created.
        sub_issue_linked (bool): Whether the ticket is linked as a sub-issue of the feature.
        advisory_id (Optional[str]): The identifier of the private advisory, once created.
        filed (bool): Whether every step of the route is done.

    Notes:
        - **It holds personal data, so no value of it is ever logged.**
        - Each step is recorded as it is done, so that a retry resumes without filing anything twice.
    """

    NUMBER_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid", frozen=True)

    submission: IntakeSubmission = Field(description="The submission as received.")
    route: IntakeRoute = Field(description="Where the submission is filed.")
    feature_number: Optional[int] = Field(default=None, description="The number of the user feature issue.")
    ticket_number: Optional[int] = Field(default=None, description="The number of the user ticket issue.")
    ticket_id: Optional[int] = Field(default=None, description="The identifier of the user ticket issue.")
    sub_issue_linked: bool = Field(default=False, description="Whether the ticket is linked to the feature.")
    advisory_id: Optional[str] = Field(default=None, description="The identifier of the private advisory.")
    filed: bool = Field(default=False, description="Whether every step of the route is done.")

    ##############
    # Validators #
    ##############

    @field_validator("route", mode="before")
    def validate_route(cls, value: JsonValue) -> JsonValue:
        """Validate ``route``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The route, as an ``IntakeRoute`` or its value.

        Raises:
            SEIntakeRecordInvalidRoute: When it is not one of the routes.
        """
        if isinstance(value, IntakeRoute):
            return value
        if not isinstance(value, str) or value not in {route.value for route in IntakeRoute}:
            raise SEIntakeRecordInvalidRoute(
                f"Invalid route: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(route.value for route in IntakeRoute)}."
            )
        return value

    @field_validator("feature_number", mode="before")
    def validate_feature_number(cls, value: JsonValue) -> JsonValue:
        """Validate ``feature_number``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEIntakeRecordInvalidFeatureNumber: When it is not an integer of ``NUMBER_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["feature_number"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.NUMBER_MIN:
            raise SEIntakeRecordInvalidFeatureNumber(
                f"Invalid feature_number: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.NUMBER_MIN} or more."
            )
        return value

    @field_validator("ticket_number", mode="before")
    def validate_ticket_number(cls, value: JsonValue) -> JsonValue:
        """Validate ``ticket_number``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEIntakeRecordInvalidTicketNumber: When it is not an integer of ``NUMBER_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["ticket_number"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.NUMBER_MIN:
            raise SEIntakeRecordInvalidTicketNumber(
                f"Invalid ticket_number: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.NUMBER_MIN} or more."
            )
        return value

    @field_validator("ticket_id", mode="before")
    def validate_ticket_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``ticket_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The identifier, or the default when ``None``.

        Raises:
            SEIntakeRecordInvalidTicketId: When it is not an integer of ``NUMBER_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["ticket_id"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.NUMBER_MIN:
            raise SEIntakeRecordInvalidTicketId(
                f"Invalid ticket_id: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.NUMBER_MIN} or more."
            )
        return value

    @field_validator("sub_issue_linked", mode="before")
    def validate_sub_issue_linked(cls, value: JsonValue) -> JsonValue:
        """Validate ``sub_issue_linked``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or the default when ``None``.

        Raises:
            SEIntakeRecordInvalidSubIssueLinked: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["sub_issue_linked"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEIntakeRecordInvalidSubIssueLinked(
                f"Invalid sub_issue_linked: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value

    @field_validator("advisory_id", mode="before")
    def validate_advisory_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``advisory_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped identifier, or the default when ``None``.

        Raises:
            SEIntakeRecordInvalidAdvisoryId: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["advisory_id"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEIntakeRecordInvalidAdvisoryId(
                f"Invalid advisory_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("filed", mode="before")
    def validate_filed(cls, value: JsonValue) -> JsonValue:
        """Validate ``filed``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or the default when ``None``.

        Raises:
            SEIntakeRecordInvalidFiled: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["filed"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEIntakeRecordInvalidFiled(
                f"Invalid filed: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value
