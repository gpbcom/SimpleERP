from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.triage.enums import Severity
from erp_models.schema.requests.request.request.exceptions import (
    SETriageCreationInvalidPriority,
    SETriageCreationInvalidSeverity,
    SETriageCreationInvalidTicket,
)


class TriageCreation(FrozenErpModel):
    """What ``TriageService.create`` takes to triage one user ticket.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        TICKET_MIN (int): The smallest ticket number.
        PRIORITY_MIN (int): The smallest priority.
        ticket (int): The number of the user ticket to triage.
        severity (Severity): How severe the request is.
        priority (int): The rank of the request among the others, one being the first.

    Notes:
        The target times and the stage are not given: the service derives them from the severity.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    TICKET_MIN: ClassVar[int] = 1
    PRIORITY_MIN: ClassVar[int] = 1

    ticket: int = Field(description="The number of the user ticket to triage.")
    severity: Severity = Field(default=Severity.NORMAL, description="How severe the request is.")
    priority: int = Field(description="The rank of the request among the others, one being the first.")

    ##############
    # Validators #
    ##############

    @field_validator("ticket", mode="before")
    def validate_ticket(cls, value: JsonValue) -> JsonValue:
        """Validate ``ticket``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The ticket number.

        Raises:
            SETriageCreationInvalidTicket: When it is not an integer of at least the minimum.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TICKET_MIN:
            raise SETriageCreationInvalidTicket(
                f"Invalid ticket: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.TICKET_MIN}."
            )
        return value

    @field_validator("severity", mode="before")
    def validate_severity(cls, value: JsonValue) -> JsonValue:
        """Validate ``severity``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The severity, or its default for ``None``.

        Raises:
            SETriageCreationInvalidSeverity: When it is not a severity.
        """
        if value is None:
            return cls.model_fields["severity"].get_default(call_default_factory=True)
        if not isinstance(value, str) or value not in {member.value for member in Severity}:
            raise SETriageCreationInvalidSeverity(
                f"Invalid severity: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in Severity]}."
            )
        return value

    @field_validator("priority", mode="before")
    def validate_priority(cls, value: JsonValue) -> JsonValue:
        """Validate ``priority``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The priority.

        Raises:
            SETriageCreationInvalidPriority: When it is not an integer of at least the minimum.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.PRIORITY_MIN:
            raise SETriageCreationInvalidPriority(
                f"Invalid priority: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.PRIORITY_MIN}."
            )
        return value
