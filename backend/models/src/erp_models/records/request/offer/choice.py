from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.offer.enums import OfferChoice
from erp_models.records.request.offer.exceptions import (
    SERequestOfferChoiceInvalidChoice,
    SERequestOfferChoiceInvalidChosenAt,
    SERequestOfferChoiceInvalidCompany,
    SERequestOfferChoiceInvalidRequest,
)


class RequestOfferChoice(FrozenErpModel):
    """The owner's choice on the feature-factory offer of one request (UC-F25-16, BR-F25-10).

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        REQUEST_MIN (int): The smallest request number.
        request (int): The number of the request.
        company (CompanyId): The company that chose.
        choice (OfferChoice): Whether the offer is accepted or declined.
        chosen_at (datetime): When the company chose, timezone-aware.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_MIN: ClassVar[int] = 1

    request: int = Field(description="The number of the request.")
    company: CompanyId = Field(description="The company that chose.")
    choice: OfferChoice = Field(description="Whether the offer is accepted or declined.")
    chosen_at: datetime = Field(description="When the company chose, timezone-aware.")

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
            SERequestOfferChoiceInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERequestOfferChoiceInvalidRequest(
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
            SERequestOfferChoiceInvalidCompany: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestOfferChoiceInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("choice", mode="before")
    def validate_choice(cls, value: JsonValue) -> JsonValue:
        """Validate ``choice``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, as an ``OfferChoice`` or its value.

        Raises:
            SERequestOfferChoiceInvalidChoice: When it is not one of the values.
        """
        if isinstance(value, OfferChoice):
            return value
        if not isinstance(value, str) or value not in {member.value for member in OfferChoice}:
            raise SERequestOfferChoiceInvalidChoice(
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
            JsonValue: The datetime, or the stripped text it is read from.

        Raises:
            SERequestOfferChoiceInvalidChosenAt: When it is not an aware datetime or an ISO 8601 text with an offset.
        """
        if isinstance(value, datetime):
            aware = value.tzinfo is not None and value.utcoffset() is not None
        elif isinstance(value, str):
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SERequestOfferChoiceInvalidChosenAt(
                    f"Invalid chosen_at: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text with an offset."
                ) from error
            aware = parsed.tzinfo is not None and parsed.utcoffset() is not None
        else:
            aware = False
        if not aware:
            raise SERequestOfferChoiceInvalidChosenAt(
                f"Invalid chosen_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware datetime."
            )
        return value.strip() if isinstance(value, str) else value
