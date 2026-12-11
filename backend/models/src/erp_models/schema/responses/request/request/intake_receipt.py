from __future__ import annotations

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestState
from erp_models.schema.responses.request.request.exceptions import (
    SEIntakeReceiptInvalidReference,
    SEIntakeReceiptInvalidStatus,
)


class IntakeReceipt(BaseModel):
    """What the intake API answers once it has taken a submission in (E-F25-09, BR-F25-09).

    Attributes:
        reference (RecordId): The reference the customer quotes to follow the request.
        status (RequestState): Where the request stands, always ``received`` at intake.

    Notes:
        The customer is told in plain words, and nothing is studied yet when the receipt is made.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    reference: RecordId = Field(description="The reference the customer quotes to follow the request.")
    status: RequestState = Field(description="Where the request stands, always received at intake.")

    ##############
    # Validators #
    ##############

    @field_validator("reference", mode="before")
    def validate_reference(cls, value: JsonValue) -> JsonValue:
        """Validate ``reference``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEIntakeReceiptInvalidReference: When it is not a non-empty text.
        """
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SEIntakeReceiptInvalidReference(
                f"Invalid reference: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("status", mode="before")
    def validate_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The state, as a ``RequestState`` or its value.

        Raises:
            SEIntakeReceiptInvalidStatus: When it is not ``received``.
        """
        if not isinstance(value, str) or value != RequestState.RECEIVED.value:
            raise SEIntakeReceiptInvalidStatus(
                f"Invalid status: {value!r}. "  # noqa: E501
                f"Must be {RequestState.RECEIVED.value!r}."
            )
        return value
