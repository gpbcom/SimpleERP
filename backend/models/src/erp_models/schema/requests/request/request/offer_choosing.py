from __future__ import annotations

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.offer.enums import OfferChoice
from erp_models.schema.requests.request.request.exceptions import SEOfferChoosingInvalidChoice


class OfferChoosing(FrozenErpModel):
    """What the owner sends to accept or decline the feature-factory offer.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        choice (OfferChoice): Whether the offer is accepted or declined.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    choice: OfferChoice = Field(description="Whether the offer is accepted or declined.")

    ##############
    # Validators #
    ##############

    @field_validator("choice", mode="before")
    def validate_choice(cls, value: JsonValue) -> JsonValue:
        """Validate ``choice``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, as an ``OfferChoice`` or its value.

        Raises:
            SEOfferChoosingInvalidChoice: When it is not one of the values.
        """
        if isinstance(value, OfferChoice):
            return value
        if not isinstance(value, str) or value not in {member.value for member in OfferChoice}:
            raise SEOfferChoosingInvalidChoice(
                f"Invalid choice: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in OfferChoice)}."
            )
        return value
