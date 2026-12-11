from __future__ import annotations

# Standard library imports
from typing import Optional

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.intake.exceptions import (
    SEIntakeFilingInvalidFeature,
    SEIntakeFilingInvalidReporters,
    SEIntakeFilingInvalidTicket,
)


class IntakeFiling(FrozenErpModel):
    """What was filed for one request: its tickets and how many people reported it.

    Attributes:
        ticket (Optional[int]): The number of the ticket, or ``None`` when there is none.
        feature (Optional[int]): The number of the feature, or ``None`` when there is none.
        reporters (int): How many people reported it.

    Notes:
        The database counts them, so that no row is read to build them (D593).
    """

    ticket: Optional[int] = Field(default=None, description="The number of the ticket, or ``None`` when there is none.")
    feature: Optional[int] = Field(
        default=None, description="The number of the feature, or ``None`` when there is none."
    )
    reporters: int = Field(default=0, description="How many people reported it.")

    ##############
    # Validators #
    ##############

    @field_validator("ticket", mode="before")
    def validate_ticket(cls, value: JsonValue) -> JsonValue:
        """Validate ``ticket``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEIntakeFilingInvalidTicket: When it is not an integer of 1 or more.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise SEIntakeFilingInvalidTicket(
                f"Invalid ticket: {value!r}. "  # noqa: E501
                "Must be an integer of 1 or more."
            )
        return value

    @field_validator("feature", mode="before")
    def validate_feature(cls, value: JsonValue) -> JsonValue:
        """Validate ``feature``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEIntakeFilingInvalidFeature: When it is not an integer of 1 or more.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise SEIntakeFilingInvalidFeature(
                f"Invalid feature: {value!r}. "  # noqa: E501
                "Must be an integer of 1 or more."
            )
        return value

    @field_validator("reporters", mode="before")
    def validate_reporters(cls, value: JsonValue) -> JsonValue:
        """Validate ``reporters``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SEIntakeFilingInvalidReporters: When it is not an integer of 0 or more.
        """
        if value is None:
            return cls.model_fields["reporters"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise SEIntakeFilingInvalidReporters(
                f"Invalid reporters: {value!r}. "  # noqa: E501
                "Must be an integer of 0 or more."
            )
        return value
