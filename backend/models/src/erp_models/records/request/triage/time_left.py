from __future__ import annotations

# Standard library imports
from typing import Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.triage.exceptions import (
    SETriageTimeLeftInvalidAcknowledgeLeftS,
    SETriageTimeLeftInvalidResolveLeftS,
)


class TriageTimeLeft(FrozenErpModel):
    """The seconds left before each target time of a triage.

    Attributes:
        acknowledge_left_s (Optional[int]): Seconds left to acknowledge, ``None`` for no target.
        resolve_left_s (Optional[int]): Seconds left to resolve, ``None`` for no target.

    Notes:
        - A negative value means the target time has passed, and zero means it falls now (E-F25-11, BR-F25-14).
        - **A boolean is refused**, because Python treats it as an integer.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    acknowledge_left_s: Optional[int] = Field(default=None, description="Seconds left to acknowledge the request.")
    resolve_left_s: Optional[int] = Field(default=None, description="Seconds left to resolve the request.")

    ##############
    # Validators #
    ##############

    @field_validator("acknowledge_left_s", mode="before")
    def validate_acknowledge_left_s(cls, value: JsonValue) -> JsonValue:
        """Validate ``acknowledge_left_s``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The seconds, or ``None``.

        Raises:
            SETriageTimeLeftInvalidAcknowledgeLeftS: When it is not an integer.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, int):
            raise SETriageTimeLeftInvalidAcknowledgeLeftS(
                f"Invalid acknowledge_left_s: {value!r}. "  # noqa: E501
                "Must be an integer."
            )
        return value

    @field_validator("resolve_left_s", mode="before")
    def validate_resolve_left_s(cls, value: JsonValue) -> JsonValue:
        """Validate ``resolve_left_s``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The seconds, or ``None``.

        Raises:
            SETriageTimeLeftInvalidResolveLeftS: When it is not an integer.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, int):
            raise SETriageTimeLeftInvalidResolveLeftS(
                f"Invalid resolve_left_s: {value!r}. "  # noqa: E501
                "Must be an integer."
            )
        return value
