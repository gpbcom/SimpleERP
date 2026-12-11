from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Optional, Union

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.configuration.request.triage.target import TriageTarget
from erp_models.records.request.triage.enums import Severity, TriageStage, TriageState
from erp_models.records.request.triage.exceptions import (
    SETriageAcknowledgeAfterResolve,
    SETriageAmbiguousResolution,
    SETriageInvalidAcknowledgeBy,
    SETriageInvalidPriority,
    SETriageInvalidResolveAtNextRelease,
    SETriageInvalidResolveBy,
    SETriageInvalidSeverity,
    SETriageInvalidStage,
    SETriageInvalidState,
    SETriageInvalidTarget,
    SETriageInvalidTicket,
    SETriageInvalidTimeLeft,
)
from erp_models.records.request.triage.time_left import TriageTimeLeft


class Triage(FrozenErpModel):
    """The triage of one user ticket: its severity, priority and target times (E-F25-11).

    Attributes:
        TICKET_MIN (int): The smallest ticket number.
        PRIORITY_MIN (int): The smallest priority.
        ticket (int): The number of the triaged user ticket.
        severity (Severity): How severe the request is.
        priority (int): The rank of the request among the others, one being the first.
        acknowledge_by (Optional[datetime]): When the request must be acknowledged, timezone-aware.
        resolve_by (Optional[datetime]): When the request must be resolved, timezone-aware.
        resolve_at_next_release (bool): Whether the request is resolved in the next release.
        stage (TriageStage): The stage the triage has reached.
        state (TriageState): Whether the target time is met.
        target (Optional[TriageTarget]): The target times of the severity, ``None`` when none applies.
        time_left (TriageTimeLeft): The seconds left before each target time.

    Notes:
        - A triage names exactly one resolution: ``resolve_by`` or ``resolve_at_next_release`` (BR-F25-14).
        - **Acknowledging after the resolve date is refused**, as the order of the two dates would make no sense.
        - A date is accepted as a timezone-aware ``datetime`` or as ISO 8601 text with its offset.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    TICKET_MIN: ClassVar[int] = 1
    PRIORITY_MIN: ClassVar[int] = 1

    ticket: int = Field(description="The number of the triaged user ticket.")
    severity: Severity = Field(default=Severity.NORMAL, description="How severe the request is.")
    priority: int = Field(description="The rank of the request among the others, one being the first.")
    acknowledge_by: Optional[datetime] = Field(default=None, description="When the request must be acknowledged.")
    resolve_by: Optional[datetime] = Field(default=None, description="When the request must be resolved.")
    resolve_at_next_release: bool = Field(
        default=True, description="Whether the request is resolved in the next release."
    )
    stage: TriageStage = Field(default=TriageStage.TRIAGED, description="The stage the triage has reached.")
    state: TriageState = Field(default=TriageState.ON_TIME, description="Whether the target time is met.")
    target: Optional[TriageTarget] = Field(default=None, description="The target times of the severity.")
    time_left: TriageTimeLeft = Field(
        default_factory=TriageTimeLeft, description="The seconds left before each target time."
    )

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
            SETriageInvalidTicket: When it is not an integer of at least the minimum.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TICKET_MIN:
            raise SETriageInvalidTicket(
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
            SETriageInvalidSeverity: When it is not a severity.
        """
        if value is None:
            return cls.model_fields["severity"].get_default(call_default_factory=True)
        if not isinstance(value, str) or value not in {member.value for member in Severity}:
            raise SETriageInvalidSeverity(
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
            SETriageInvalidPriority: When it is not an integer of at least the minimum.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.PRIORITY_MIN:
            raise SETriageInvalidPriority(
                f"Invalid priority: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.PRIORITY_MIN}."
            )
        return value

    @field_validator("acknowledge_by", mode="before")
    def validate_acknowledge_by(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``acknowledge_by``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date, or ``None``.

        Raises:
            SETriageInvalidAcknowledgeBy: When it is not a timezone-aware date.
        """
        if value is None:
            return None
        parsed = cls.aware_date(value)
        if parsed is None:
            raise SETriageInvalidAcknowledgeBy(
                f"Invalid acknowledge_by: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    @field_validator("resolve_by", mode="before")
    def validate_resolve_by(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``resolve_by``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The timezone-aware date, or ``None``.

        Raises:
            SETriageInvalidResolveBy: When it is not a timezone-aware date.
        """
        if value is None:
            return None
        parsed = cls.aware_date(value)
        if parsed is None:
            raise SETriageInvalidResolveBy(
                f"Invalid resolve_by: {value!r}. "  # noqa: E501
                "Must be a timezone-aware ISO 8601 date."
            )
        return parsed

    @field_validator("resolve_at_next_release", mode="before")
    def validate_resolve_at_next_release(cls, value: JsonValue) -> JsonValue:
        """Validate ``resolve_at_next_release``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or its default for ``None``.

        Raises:
            SETriageInvalidResolveAtNextRelease: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["resolve_at_next_release"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SETriageInvalidResolveAtNextRelease(
                f"Invalid resolve_at_next_release: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value

    @field_validator("stage", mode="before")
    def validate_stage(cls, value: JsonValue) -> JsonValue:
        """Validate ``stage``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stage, or its default for ``None``.

        Raises:
            SETriageInvalidStage: When it is not a triage stage.
        """
        if value is None:
            return cls.model_fields["stage"].get_default(call_default_factory=True)
        if not isinstance(value, str) or value not in {member.value for member in TriageStage}:
            raise SETriageInvalidStage(
                f"Invalid stage: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in TriageStage]}."
            )
        return value

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The state, or its default for ``None``.

        Raises:
            SETriageInvalidState: When it is not a triage state.
        """
        if value is None:
            return cls.model_fields["state"].get_default(call_default_factory=True)
        if not isinstance(value, str) or value not in {member.value for member in TriageState}:
            raise SETriageInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in TriageState]}."
            )
        return value

    @field_validator("target", mode="before")
    def validate_target(cls, value: JsonValue) -> JsonValue:
        """Validate ``target``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The target, or ``None``.

        Raises:
            SETriageInvalidTarget: When it is neither a target nor a mapping.
        """
        if value is None or isinstance(value, (TriageTarget, dict)):
            return value
        raise SETriageInvalidTarget(
            f"Invalid target: {value!r}. "  # noqa: E501
            "Must be a target or a mapping of one."
        )

    @field_validator("time_left", mode="before")
    def validate_time_left(cls, value: JsonValue) -> JsonValue:
        """Validate ``time_left``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The time left, or its default for ``None``.

        Raises:
            SETriageInvalidTimeLeft: When it is neither a time left nor a mapping.
        """
        if value is None:
            return cls.model_fields["time_left"].get_default(call_default_factory=True)
        if isinstance(value, (TriageTimeLeft, dict)):
            return value
        raise SETriageInvalidTimeLeft(
            f"Invalid time_left: {value!r}. "  # noqa: E501
            "Must be a time left or a mapping of one."
        )

    @model_validator(mode="after")
    def validate_targets(self) -> Triage:
        """Validate the fields together.

        Returns:
            Triage: The triage itself.

        Raises:
            SETriageAmbiguousResolution: When it names both resolutions, or none.
            SETriageAcknowledgeAfterResolve: When it must be acknowledged after it is resolved.
        """
        if (self.resolve_by is not None) == self.resolve_at_next_release:
            raise SETriageAmbiguousResolution(
                "Invalid resolution target. "  # noqa: E501
                "Must name exactly one of resolve_by and resolve_at_next_release."
            )
        if self.acknowledge_by is not None and self.resolve_by is not None and self.acknowledge_by > self.resolve_by:
            raise SETriageAcknowledgeAfterResolve(
                f"Invalid acknowledge_by: {self.acknowledge_by.isoformat()!r}. "  # noqa: E501
                f"Must not be after resolve_by: {self.resolve_by.isoformat()!r}."
            )
        return self

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def aware_date(cls, value: JsonValue) -> Optional[datetime]:
        """Read a timezone-aware date.

        Args:
            value (JsonValue): A ``datetime`` or ISO 8601 text.

        Returns:
            Optional[datetime]: The date, or ``None`` when the input is no timezone-aware date.
        """
        parsed: Optional[datetime] = None
        if isinstance(value, datetime):
            parsed = value
        elif isinstance(value, str) and value.strip():
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError:
                parsed = None
        if parsed is None or parsed.utcoffset() is None:
            return None
        return parsed
