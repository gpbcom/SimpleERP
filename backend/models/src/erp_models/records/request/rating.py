from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.exceptions import (
    SERequestRatingInvalidCompany,
    SERequestRatingInvalidRatedAt,
    SERequestRatingInvalidRating,
    SERequestRatingInvalidRequest,
)


class RequestRating(FrozenErpModel):
    """One company's rating of one shipped request (UC-F25-15).

    Attributes:
        REQUEST_MIN (int): The smallest request number.
        RATING_MIN (int): The lowest rating.
        RATING_MAX (int): The highest rating.
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        request (int): The number of the request.
        company (CompanyId): The rating company.
        rating (int): The rating given.
        rated_at (datetime): When the rating was given, timezone-aware.
    """

    REQUEST_MIN: ClassVar[int] = 1
    RATING_MIN: ClassVar[int] = 1
    RATING_MAX: ClassVar[int] = 5

    model_config = ConfigDict(extra="forbid", frozen=True)

    request: int = Field(description="The number of the request.")
    company: CompanyId = Field(description="The rating company.")
    rating: int = Field(description="The rating given.")
    rated_at: datetime = Field(description="When the rating was given, timezone-aware.")

    ##############
    # Validators #
    ##############

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The same number.

        Raises:
            SERequestRatingInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERequestRatingInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_MIN} or more."
            )
        return value

    @field_validator("company", mode="before")
    def validate_company(cls, value: JsonValue) -> JsonValue:
        """Validate ``company``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERequestRatingInvalidCompany: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestRatingInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("rating", mode="before")
    def validate_rating(cls, value: JsonValue) -> JsonValue:
        """Validate ``rating``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The same number.

        Raises:
            SERequestRatingInvalidRating: When it is not an integer from ``RATING_MIN`` to ``RATING_MAX``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or not cls.RATING_MIN <= value <= cls.RATING_MAX:
            raise SERequestRatingInvalidRating(
                f"Invalid rating: {value!r}. "  # noqa: E501
                f"Must be an integer from {cls.RATING_MIN} to {cls.RATING_MAX}."
            )
        return value

    @field_validator("rated_at", mode="before")
    def validate_rated_at(cls, value: JsonValue) -> JsonValue:
        """Validate ``rated_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The datetime, or the stripped text it is read from.

        Raises:
            SERequestRatingInvalidRatedAt: When it is not an aware datetime or an ISO 8601 text with an offset.
        """
        if isinstance(value, datetime):
            aware = value.tzinfo is not None and value.utcoffset() is not None
        elif isinstance(value, str):
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SERequestRatingInvalidRatedAt(
                    f"Invalid rated_at: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text with an offset."
                ) from error
            aware = parsed.tzinfo is not None and parsed.utcoffset() is not None
        else:
            aware = False
        if not aware:
            raise SERequestRatingInvalidRatedAt(
                f"Invalid rated_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware datetime."
            )
        return value.strip() if isinstance(value, str) else value
