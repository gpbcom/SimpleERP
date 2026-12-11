from __future__ import annotations

# Standard library imports
from typing import Union

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.record_id import RecordId
from erp_models.schema.metering.exceptions.reservation_exceptions import SEReservationInvalidReservationId


class Reservation(FrozenErpModel):
    """The reservation of a paid call's estimated cost, granted by the metering server.

    Attributes:
        reservation_id (RecordId): The identifier to give back when the call is settled.
    """

    reservation_id: RecordId = Field(description="The identifier of the reservation, a non-empty text.")

    @field_validator("reservation_id", mode="before")
    def validate_reservation_id(cls, value: Union[JsonValue, RecordId]) -> JsonValue:
        """Validate ``reservation_id``.

        Args:
            value (Union[JsonValue, RecordId]): The raw input, a text, a mapping or an id.

        Returns:
            JsonValue: The text, stripped.

        Raises:
            SEReservationInvalidReservationId: When it is not a text, or is empty.
        """
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SEReservationInvalidReservationId(
                f"Invalid reservation_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()
