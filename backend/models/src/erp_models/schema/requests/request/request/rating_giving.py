from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.schema.requests.request.request.exceptions import (
    SERatingGivingInvalidRating,
)


class RatingGiving(FrozenErpModel):
    """The body of a rating given to one shipped request.

    Attributes:
        RATING_MIN (int): The lowest rating.
        RATING_MAX (int): The highest rating.
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        rating (int): The rating given.
    """

    RATING_MIN: ClassVar[int] = 1
    RATING_MAX: ClassVar[int] = 5

    model_config = ConfigDict(extra="forbid", frozen=True)

    rating: int = Field(description="The rating given.")

    ##############
    # Validators #
    ##############

    @field_validator("rating", mode="before")
    def validate_rating(cls, value: JsonValue) -> JsonValue:
        """Validate ``rating``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The same number.

        Raises:
            SERatingGivingInvalidRating: When it is not an integer from ``RATING_MIN`` to ``RATING_MAX``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or not cls.RATING_MIN <= value <= cls.RATING_MAX:
            raise SERatingGivingInvalidRating(
                f"Invalid rating: {value!r}. "  # noqa: E501
                f"Must be an integer from {cls.RATING_MIN} to {cls.RATING_MAX}."
            )
        return value
