from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.screenshot.exceptions import (
    SEMaskRegionInvalidHeightPx,
    SEMaskRegionInvalidWidthPx,
    SEMaskRegionInvalidXPx,
    SEMaskRegionInvalidYPx,
)


class MaskRegion(FrozenErpModel):
    """One rectangle of a screenshot that was painted over before it left the browser (BR-F25-13).

    Attributes:
        OFFSET_MIN (int): The smallest offset of a corner.
        SIZE_MIN (int): The smallest width or height.
        x_px (int): The left edge, in pixels.
        y_px (int): The top edge, in pixels.
        width_px (int): The width, in pixels.
        height_px (int): The height, in pixels.
    """

    OFFSET_MIN: ClassVar[int] = 0
    SIZE_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid", frozen=True)

    x_px: int = Field(description="The left edge of the region, in pixels.")
    y_px: int = Field(description="The top edge of the region, in pixels.")
    width_px: int = Field(description="The width of the region, in pixels.")
    height_px: int = Field(description="The height of the region, in pixels.")

    ##############
    # Validators #
    ##############

    @field_validator("x_px", mode="before")
    def validate_x_px(cls, value: JsonValue) -> JsonValue:
        """Validate ``x_px``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The same number.

        Raises:
            SEMaskRegionInvalidXPx: When it is not an integer of ``OFFSET_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.OFFSET_MIN:
            raise SEMaskRegionInvalidXPx(
                f"Invalid x_px: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.OFFSET_MIN} or more."
            )
        return value

    @field_validator("y_px", mode="before")
    def validate_y_px(cls, value: JsonValue) -> JsonValue:
        """Validate ``y_px``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The same number.

        Raises:
            SEMaskRegionInvalidYPx: When it is not an integer of ``OFFSET_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.OFFSET_MIN:
            raise SEMaskRegionInvalidYPx(
                f"Invalid y_px: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.OFFSET_MIN} or more."
            )
        return value

    @field_validator("width_px", mode="before")
    def validate_width_px(cls, value: JsonValue) -> JsonValue:
        """Validate ``width_px``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The same number.

        Raises:
            SEMaskRegionInvalidWidthPx: When it is not an integer of ``SIZE_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.SIZE_MIN:
            raise SEMaskRegionInvalidWidthPx(
                f"Invalid width_px: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.SIZE_MIN} or more."
            )
        return value

    @field_validator("height_px", mode="before")
    def validate_height_px(cls, value: JsonValue) -> JsonValue:
        """Validate ``height_px``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The same number.

        Raises:
            SEMaskRegionInvalidHeightPx: When it is not an integer of ``SIZE_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.SIZE_MIN:
            raise SEMaskRegionInvalidHeightPx(
                f"Invalid height_px: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.SIZE_MIN} or more."
            )
        return value
