from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.records.request.triage.enums import TriageState
from erp_models.schema.requests.github.read.enums import TriageSeverity
from erp_models.schema.responses.request.triage_summary.exceptions import (
    SETriageSummaryInvalidPriority,
    SETriageSummaryInvalidSeverity,
    SETriageSummaryInvalidState,
)


class TriageSummary(BaseModel):
    """The triage of a USER ticket, as S-F25-03 shows it (E-F25-11, BR-F25-14).

    Attributes:
        PRIORITY_MIN (int): The smallest ``priority``.
        severity (TriageSeverity): How severe the ticket is.
        priority (int): The priority of the ticket, 1 or more.
        state (TriageState): Whether the target times are kept.

    Notes:
        A ticket the maintainers did not triage has the default triage.
    """

    PRIORITY_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid")

    severity: TriageSeverity = Field(default=TriageSeverity.NORMAL, description="How severe the ticket is.")
    priority: int = Field(default=1, description="The priority of the ticket, 1 or more.")
    state: TriageState = Field(default=TriageState.ON_TIME, description="Whether the target times are kept.")

    ##############
    # Validators #
    ##############

    @field_validator("severity", mode="before")
    def validate_severity(cls, value: JsonValue) -> JsonValue:
        """Validate ``severity``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``TriageSeverity`` or its value, or the default when ``None``.

        Raises:
            SETriageSummaryInvalidSeverity: When it is not one of the members of ``TriageSeverity``.
        """
        if value is None:
            return cls.model_fields["severity"].get_default(call_default_factory=True)
        if isinstance(value, TriageSeverity):
            return value
        if not isinstance(value, str) or value not in {member.value for member in TriageSeverity}:
            raise SETriageSummaryInvalidSeverity(
                f"Invalid severity: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in TriageSeverity)}."
            )
        return value

    @field_validator("priority", mode="before")
    def validate_priority(cls, value: JsonValue) -> JsonValue:
        """Validate ``priority``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SETriageSummaryInvalidPriority: When it is not an integer of ``PRIORITY_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["priority"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.PRIORITY_MIN:
            raise SETriageSummaryInvalidPriority(
                f"Invalid priority: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.PRIORITY_MIN} or more."
            )
        return value

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member, as a ``TriageState`` or its value, or the default when ``None``.

        Raises:
            SETriageSummaryInvalidState: When it is not one of the members of ``TriageState``.
        """
        if value is None:
            return cls.model_fields["state"].get_default(call_default_factory=True)
        if isinstance(value, TriageState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in TriageState}:
            raise SETriageSummaryInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in TriageState)}."
            )
        return value
