from __future__ import annotations

# Standard library imports
from typing import ClassVar, Optional

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.configuration.request.triage_target.exceptions.triage_target_exceptions import (
    SETriageTargetAcknowledgeAfterResolve,
    SETriageTargetAmbiguousResolution,
    SETriageTargetInvalidAcknowledgeWithinH,
    SETriageTargetInvalidResolveAtNextRelease,
    SETriageTargetInvalidResolveWithinH,
)


class TriageTarget(BaseModel):
    """The target times of one severity level.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the model is frozen.
        ACKNOWLEDGE_WITHIN_H_MIN (int): The smallest acknowledgement target, in hours.
        RESOLVE_WITHIN_H_MIN (int): The smallest resolution target, in hours.
        acknowledge_within_h (Optional[int]): Hours allowed to acknowledge a request, ``None`` for no target.
        resolve_within_h (Optional[int]): Hours allowed to resolve a request, ``None`` for no such target.
        resolve_at_next_release (bool): Whether the request is resolved in the next release.

    Notes:
        - **A plain Pydantic model, not the AGPL ``ConfigSection``**: the closed devops service never links AGPL code
          (D388), as ``DevOpsConfig`` does. These targets hold no ``_key`` field, so nothing of it is lost.
        - A target names exactly one resolution: ``resolve_within_h`` or ``resolve_at_next_release`` (BR-F25-14).
        - **The default of ``resolve_at_next_release`` is derived**: ``False`` when ``resolve_within_h`` is given,
          ``True`` otherwise. ``{"resolve_within_h": 24}`` is then a 24-hour target, and only a mapping that names
          both resolutions explicitly is ambiguous (the person's decision, recorded in T1.11's events).
        - **Acknowledging later than resolving is refused**, as the order of the two times would make no sense.
    """

    ACKNOWLEDGE_WITHIN_H_MIN: ClassVar[int] = 1
    RESOLVE_WITHIN_H_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    acknowledge_within_h: Optional[int] = Field(
        default=None, description="Hours allowed to acknowledge a request, none for no target."
    )
    resolve_within_h: Optional[int] = Field(default=None, description="Hours allowed to resolve a request.")
    resolve_at_next_release: bool = Field(
        default=True, description="Whether the request is resolved in the next release."
    )

    @model_validator(mode="before")
    @classmethod
    def validate_derived_resolution(cls, value: JsonValue) -> JsonValue:
        """Derive the default of ``resolve_at_next_release`` from ``resolve_within_h``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The input, with ``resolve_at_next_release`` set when a mapping leaves it out or gives ``None``.

        Notes:
            The field keeps its static default ``True`` for a target built with no resolution at all; this validator
            only fills the flag a mapping leaves unset, so that naming ``resolve_within_h`` alone is unambiguous.
        """
        if isinstance(value, dict) and value.get("resolve_at_next_release") is None:
            return {**value, "resolve_at_next_release": value.get("resolve_within_h") is None}
        return value

    @field_validator("acknowledge_within_h", mode="before")
    def validate_acknowledge_within_h(cls, value: JsonValue) -> JsonValue:
        """Validate ``acknowledge_within_h``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The hours, or ``None``.

        Raises:
            SETriageTargetInvalidAcknowledgeWithinH: When it is not an integer of at least the minimum.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.ACKNOWLEDGE_WITHIN_H_MIN:
            raise SETriageTargetInvalidAcknowledgeWithinH(
                f"Invalid acknowledge_within_h: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.ACKNOWLEDGE_WITHIN_H_MIN}."
            )
        return value

    @field_validator("resolve_within_h", mode="before")
    def validate_resolve_within_h(cls, value: JsonValue) -> JsonValue:
        """Validate ``resolve_within_h``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The hours, or ``None``.

        Raises:
            SETriageTargetInvalidResolveWithinH: When it is not an integer of at least the minimum.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.RESOLVE_WITHIN_H_MIN:
            raise SETriageTargetInvalidResolveWithinH(
                f"Invalid resolve_within_h: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.RESOLVE_WITHIN_H_MIN}."
            )
        return value

    @field_validator("resolve_at_next_release", mode="before")
    def validate_resolve_at_next_release(cls, value: JsonValue) -> JsonValue:
        """Validate ``resolve_at_next_release``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag.

        Raises:
            SETriageTargetInvalidResolveAtNextRelease: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["resolve_at_next_release"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SETriageTargetInvalidResolveAtNextRelease(
                f"Invalid resolve_at_next_release: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value

    @model_validator(mode="after")
    def validate_targets(self) -> TriageTarget:
        """Validate the fields together.

        Returns:
            TriageTarget: The target itself.

        Raises:
            SETriageTargetAmbiguousResolution: When it names both resolutions, or none.
            SETriageTargetAcknowledgeAfterResolve: When it acknowledges after it resolves.
        """
        if (self.resolve_within_h is not None) == self.resolve_at_next_release:
            raise SETriageTargetAmbiguousResolution(
                "Invalid resolution target. "  # noqa: E501
                "Must name exactly one of resolve_within_h and resolve_at_next_release."
            )
        if (
            self.acknowledge_within_h is not None
            and self.resolve_within_h is not None
            and self.acknowledge_within_h > self.resolve_within_h
        ):
            raise SETriageTargetAcknowledgeAfterResolve(
                f"Invalid acknowledge_within_h: {self.acknowledge_within_h!r}. "  # noqa: E501
                f"Must not exceed resolve_within_h: {self.resolve_within_h!r}."
            )
        return self
