from __future__ import annotations

# Standard library imports
from typing import ClassVar, Optional, Tuple

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.schema.responses.agent.kpi_figure.exceptions import (
    SEKpiFigureInvalidEnough,
    SEKpiFigureInvalidName,
    SEKpiFigureInvalidSampleSize,
    SEKpiFigureInvalidUnit,
    SEKpiFigureInvalidValue,
)
from erp_models.schema.responses.agent.quality_report.enums import KpiName


class KpiFigure(BaseModel):
    """One key figure of the quality report, with the size of the sample it rests on (UC-F25-19).

    Attributes:
        UNITS (Tuple[str, ...]): The units a figure is written in.
        SAMPLE_SIZE_MIN (int): The smallest sample size.
        name (KpiName): Which key figure it is.
        value (Optional[float]): The figure, or ``None`` when it could not be computed. A share is written as a
            number of 100, so 71 stands for 71 percent.
        unit (str): The unit of the value.
        sample_size (int): How many runs the figure rests on.
        enough (bool): Whether the sample is large enough for the figure to mean something.
    """

    UNITS: ClassVar[Tuple[str, ...]] = ("percent", "hours", "cycles_per_ticket")
    SAMPLE_SIZE_MIN: ClassVar[int] = 0

    model_config = ConfigDict(extra="forbid", frozen=True)

    name: KpiName = Field(description="Which key figure it is.")
    value: Optional[float] = Field(default=None, description="The figure, or None when it could not be computed.")
    unit: str = Field(description="The unit of the value.")
    sample_size: int = Field(default=0, description="How many runs the figure rests on.")
    enough: bool = Field(default=False, description="Whether the sample is large enough.")

    ##############
    # Validators #
    ##############

    @field_validator("name", mode="before")
    def validate_name(cls, value: JsonValue) -> JsonValue:
        """Validate ``name``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The name, as a ``KpiName`` or its value.

        Raises:
            SEKpiFigureInvalidName: When it is not one of the key figures.
        """
        if isinstance(value, KpiName):
            return value
        if not isinstance(value, str) or value not in {member.value for member in KpiName}:
            raise SEKpiFigureInvalidName(
                f"Invalid name: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in KpiName]}."
            )
        return value

    @field_validator("value", mode="before")
    def validate_value(cls, value: JsonValue) -> JsonValue:
        """Validate ``value``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default for ``None``.

        Raises:
            SEKpiFigureInvalidValue: When it is not a number.
        """
        if value is None:
            return cls.model_fields["value"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise SEKpiFigureInvalidValue(
                f"Invalid value: {value!r}. "  # noqa: E501
                "Must be a number."
            )
        return value

    @field_validator("unit", mode="before")
    def validate_unit(cls, value: JsonValue) -> JsonValue:
        """Validate ``unit``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The unit.

        Raises:
            SEKpiFigureInvalidUnit: When it is not one of ``UNITS``.
        """
        if not isinstance(value, str) or value not in cls.UNITS:
            raise SEKpiFigureInvalidUnit(
                f"Invalid unit: {value!r}. "  # noqa: E501
                f"Must be one of {list(cls.UNITS)}."
            )
        return value

    @field_validator("sample_size", mode="before")
    def validate_sample_size(cls, value: JsonValue) -> JsonValue:
        """Validate ``sample_size``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The size, or the default for ``None``.

        Raises:
            SEKpiFigureInvalidSampleSize: When it is not an integer of ``SAMPLE_SIZE_MIN`` or more.
        """
        if value is None:
            return cls.model_fields["sample_size"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.SAMPLE_SIZE_MIN:
            raise SEKpiFigureInvalidSampleSize(
                f"Invalid sample_size: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.SAMPLE_SIZE_MIN} or more."
            )
        return value

    @field_validator("enough", mode="before")
    def validate_enough(cls, value: JsonValue) -> JsonValue:
        """Validate ``enough``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The flag, or the default for ``None``.

        Raises:
            SEKpiFigureInvalidEnough: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["enough"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEKpiFigureInvalidEnough(
                f"Invalid enough: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value
