from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Optional

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.records.request.offer_choice.enums import OfferChoice
from erp_models.schema.responses.request.factory_offer.exceptions import (
    SEFactoryOfferChoiceWithoutDate,
    SEFactoryOfferInvalidChoice,
    SEFactoryOfferInvalidChosenAt,
    SEFactoryOfferInvalidFactoryLink,
    SEFactoryOfferInvalidOfferedAt,
    SEFactoryOfferInvalidRequest,
    SEFactoryOfferInvalidText,
)


class FactoryOffer(BaseModel):
    """The feature-factory offer as the owner reads it (UC-F25-16, S-F25-16).

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        REQUEST_MIN (int): The smallest request number.
        request (int): The number of the request.
        text (str): The offer in plain words, with the AI disclosed.
        offered_at (datetime): When the offer was made, timezone-aware.
        factory_link (Optional[str]): The link to the factory, none until F19 exists.
        choice (Optional[OfferChoice]): The owner's choice, if made.
        chosen_at (Optional[datetime]): When the owner chose, if made.

    Notes:
        - It holds no price: the priced offer of F19 is in P11.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_MIN: ClassVar[int] = 1

    request: int = Field(description="The number of the request.")
    text: str = Field(description="The offer in plain words, with the AI disclosed.")
    offered_at: datetime = Field(description="When the offer was made, timezone-aware.")
    factory_link: Optional[str] = Field(default=None, description="The link to the factory, none until F19 exists.")
    choice: Optional[OfferChoice] = Field(default=None, description="The owner's choice, if made.")
    chosen_at: Optional[datetime] = Field(default=None, description="When the owner chose, if made.")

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
            SEFactoryOfferInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SEFactoryOfferInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_MIN} or more."
            )
        return value

    @field_validator("text", mode="before")
    def validate_text(cls, value: JsonValue) -> JsonValue:
        """Validate ``text``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEFactoryOfferInvalidText: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEFactoryOfferInvalidText(
                f"Invalid text: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("offered_at", mode="before")
    def validate_offered_at(cls, value: JsonValue) -> JsonValue:
        """Validate ``offered_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The datetime, or the stripped text it is read from.

        Raises:
            SEFactoryOfferInvalidOfferedAt: When it is not an aware datetime or an ISO 8601 text with an offset.
        """
        if isinstance(value, datetime):
            aware = value.tzinfo is not None and value.utcoffset() is not None
        elif isinstance(value, str):
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEFactoryOfferInvalidOfferedAt(
                    f"Invalid offered_at: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text with an offset."
                ) from error
            aware = parsed.tzinfo is not None and parsed.utcoffset() is not None
        else:
            aware = False
        if not aware:
            raise SEFactoryOfferInvalidOfferedAt(
                f"Invalid offered_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware datetime."
            )
        return value.strip() if isinstance(value, str) else value

    @field_validator("factory_link", mode="before")
    def validate_factory_link(cls, value: JsonValue) -> JsonValue:
        """Validate ``factory_link``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SEFactoryOfferInvalidFactoryLink: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["factory_link"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEFactoryOfferInvalidFactoryLink(
                f"Invalid factory_link: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("choice", mode="before")
    def validate_choice(cls, value: JsonValue) -> JsonValue:
        """Validate ``choice``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, as an ``OfferChoice`` or its value, or the default when ``None``.

        Raises:
            SEFactoryOfferInvalidChoice: When it is not one of the values.
        """
        if value is None:
            return cls.model_fields["choice"].get_default(call_default_factory=True)
        if isinstance(value, OfferChoice):
            return value
        if not isinstance(value, str) or value not in {member.value for member in OfferChoice}:
            raise SEFactoryOfferInvalidChoice(
                f"Invalid choice: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in OfferChoice)}."
            )
        return value

    @field_validator("chosen_at", mode="before")
    def validate_chosen_at(cls, value: JsonValue) -> JsonValue:
        """Validate ``chosen_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The datetime, the stripped text it is read from, or the default when ``None``.

        Raises:
            SEFactoryOfferInvalidChosenAt: When it is not an aware datetime or an ISO 8601 text with an offset.
        """
        if value is None:
            return cls.model_fields["chosen_at"].get_default(call_default_factory=True)
        if isinstance(value, datetime):
            aware = value.tzinfo is not None and value.utcoffset() is not None
        elif isinstance(value, str):
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEFactoryOfferInvalidChosenAt(
                    f"Invalid chosen_at: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text with an offset."
                ) from error
            aware = parsed.tzinfo is not None and parsed.utcoffset() is not None
        else:
            aware = False
        if not aware:
            raise SEFactoryOfferInvalidChosenAt(
                f"Invalid chosen_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware datetime."
            )
        return value.strip() if isinstance(value, str) else value

    @model_validator(mode="after")
    def validate_choice_with_date(self) -> FactoryOffer:
        """Check that ``choice`` and ``chosen_at`` come together.

        Returns:
            FactoryOffer: The same offer.

        Raises:
            SEFactoryOfferChoiceWithoutDate: When only one of them is given.
        """
        if (self.choice is None) != (self.chosen_at is None):
            raise SEFactoryOfferChoiceWithoutDate(
                f"Invalid choice: {self.choice!r} with chosen_at {self.chosen_at!r}. "  # noqa: E501
                "Must give both or neither."
            )
        return self
