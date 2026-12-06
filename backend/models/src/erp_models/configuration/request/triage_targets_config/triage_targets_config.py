from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.request.triage_target.triage_target import TriageTarget
from erp_models.configuration.request.triage_targets_config.exceptions.triage_targets_config_exceptions import (
    SETriageTargetsConfigInvalidCritical,
    SETriageTargetsConfigInvalidHigh,
    SETriageTargetsConfigInvalidLow,
    SETriageTargetsConfigInvalidNormal,
)


class TriageTargetsConfig(BaseModel):
    """The target times of every severity level, read from ``conf/app.yaml``.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the model is frozen.
        critical (TriageTarget): Targets of a critical request, 4 hours to acknowledge and 2 days to resolve.
        high (TriageTarget): Targets of a high request, 1 day to acknowledge and 10 days to resolve.
        normal (TriageTarget): Targets of a normal request, 5 days to acknowledge and the next release to resolve.
        low (TriageTarget): Targets of a low request, none to acknowledge and the next release to resolve.

    Notes:
        - **A plain Pydantic model, not the AGPL ``ConfigSection``**: the closed devops service never links AGPL code
          (D388), as ``DevOpsConfig`` does. These targets hold no ``_key`` field, so nothing of it is lost.
        - The defaults are those of BR-F25-14 ("Configurable") and a company may change each of them.
        - A level is a mapping or a ``TriageTarget``, and ``None`` gives its default.
    """

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    critical: TriageTarget = Field(
        default_factory=lambda: TriageTarget(
            acknowledge_within_h=4, resolve_within_h=48, resolve_at_next_release=False
        ),
        description="The target times of a critical request.",
    )
    high: TriageTarget = Field(
        default_factory=lambda: TriageTarget(
            acknowledge_within_h=24, resolve_within_h=240, resolve_at_next_release=False
        ),
        description="The target times of a high request.",
    )
    normal: TriageTarget = Field(
        default_factory=lambda: TriageTarget(
            acknowledge_within_h=120, resolve_within_h=None, resolve_at_next_release=True
        ),
        description="The target times of a normal request.",
    )
    low: TriageTarget = Field(
        default_factory=lambda: TriageTarget(
            acknowledge_within_h=None, resolve_within_h=None, resolve_at_next_release=True
        ),
        description="The target times of a low request.",
    )

    @field_validator("critical", mode="before")
    def validate_critical(cls, value: JsonValue) -> JsonValue:
        """Validate ``critical``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping, or the target itself.

        Raises:
            SETriageTargetsConfigInvalidCritical: When it is neither a mapping nor a ``TriageTarget``.
        """
        if value is None:
            return cls.model_fields["critical"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, (dict, TriageTarget)):
            raise SETriageTargetsConfigInvalidCritical(
                f"Invalid critical: {value!r}. "  # noqa: E501
                "Must be a mapping of target times."
            )
        return value

    @field_validator("high", mode="before")
    def validate_high(cls, value: JsonValue) -> JsonValue:
        """Validate ``high``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping, or the target itself.

        Raises:
            SETriageTargetsConfigInvalidHigh: When it is neither a mapping nor a ``TriageTarget``.
        """
        if value is None:
            return cls.model_fields["high"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, (dict, TriageTarget)):
            raise SETriageTargetsConfigInvalidHigh(
                f"Invalid high: {value!r}. "  # noqa: E501
                "Must be a mapping of target times."
            )
        return value

    @field_validator("normal", mode="before")
    def validate_normal(cls, value: JsonValue) -> JsonValue:
        """Validate ``normal``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping, or the target itself.

        Raises:
            SETriageTargetsConfigInvalidNormal: When it is neither a mapping nor a ``TriageTarget``.
        """
        if value is None:
            return cls.model_fields["normal"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, (dict, TriageTarget)):
            raise SETriageTargetsConfigInvalidNormal(
                f"Invalid normal: {value!r}. "  # noqa: E501
                "Must be a mapping of target times."
            )
        return value

    @field_validator("low", mode="before")
    def validate_low(cls, value: JsonValue) -> JsonValue:
        """Validate ``low``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The mapping, or the target itself.

        Raises:
            SETriageTargetsConfigInvalidLow: When it is neither a mapping nor a ``TriageTarget``.
        """
        if value is None:
            return cls.model_fields["low"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, (dict, TriageTarget)):
            raise SETriageTargetsConfigInvalidLow(
                f"Invalid low: {value!r}. "  # noqa: E501
                "Must be a mapping of target times."
            )
        return value
