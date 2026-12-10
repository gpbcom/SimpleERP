from __future__ import annotations

# Standard library imports
from typing import Dict, Union, cast
from uuid import uuid4

# Third-party imports
from pydantic import Field, JsonValue, ValidationError, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.events.exceptions import (
    SEEventEnvelopeInvalidCompanyId,
    SEEventEnvelopeInvalidEventId,
    SEEventEnvelopeInvalidEventType,
    SEEventEnvelopeInvalidOccurredAt,
    SEEventEnvelopeInvalidPayload,
)
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.times.exceptions import SEUtcTimestampInvalidInstant
from erp_models.times.utc_timestamp import UtcTimestamp


class EventEnvelope(FrozenErpModel):
    """The public contract of an event, what a service publishes through its outbox when something happened.

    Attributes:
        event_id (RecordId): The identifier of the event, a new one by default.
        event_type (str): The type of the event, a non-empty text such as ``audit.entry.appended``.
        company_id (CompanyId): The company the event belongs to.
        occurred_at (UtcTimestamp): When it happened, now in UTC by default.
        payload (Dict[str, JsonValue]): What happened, a JSON object, empty by default.

    Notes:
        - The model is frozen: an event that happened is never changed.
        - The model holds no more than the specifications fix. Routing, versioning and delivery belong to the
          services and to the event bus.
        - The payload is opaque here: its schema belongs to the event type, defined by the service that publishes it.
    """

    event_id: RecordId = Field(
        default_factory=lambda: RecordId(value=uuid4().hex), description="The identifier of the event."
    )
    event_type: str = Field(description="The type of the event, a non-empty text.")
    company_id: CompanyId = Field(description="The company the event belongs to.")
    occurred_at: UtcTimestamp = Field(default_factory=UtcTimestamp.now, description="When it happened, in UTC.")
    payload: Dict[str, JsonValue] = Field(default_factory=dict, description="What happened, a JSON object.")

    @field_validator("event_id", mode="before")
    def validate_event_id(cls, value: Union[JsonValue, RecordId]) -> JsonValue:
        """Validate ``event_id``.

        Args:
            value (Union[JsonValue, RecordId]): The raw input, a text, a mapping or an id.

        Returns:
            JsonValue: The text, stripped, or the default for ``None``.

        Raises:
            SEEventEnvelopeInvalidEventId: When it is not a text, or is empty.
        """
        if value is None:
            return cls.model_fields["event_id"].get_default(call_default_factory=True)
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SEEventEnvelopeInvalidEventId(
                f"Invalid event_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("event_type", mode="before")
    def validate_event_type(cls, value: JsonValue) -> JsonValue:
        """Validate ``event_type``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The text, stripped.

        Raises:
            SEEventEnvelopeInvalidEventType: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEEventEnvelopeInvalidEventType(
                f"Invalid event_type: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("company_id", mode="before")
    def validate_company_id(cls, value: Union[JsonValue, CompanyId]) -> JsonValue:
        """Validate ``company_id``.

        Args:
            value (Union[JsonValue, CompanyId]): The raw input, a text, a mapping or an id.

        Returns:
            JsonValue: The text, stripped.

        Raises:
            SEEventEnvelopeInvalidCompanyId: When it is not a text, or is empty.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SEEventEnvelopeInvalidCompanyId(
                f"Invalid company_id: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("occurred_at", mode="before")
    def validate_occurred_at(cls, value: JsonValue) -> JsonValue:
        """Validate ``occurred_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The timestamp, or the default when None.

        Raises:
            SEEventEnvelopeInvalidOccurredAt: When it is not a UTC timestamp.
        """
        if value is None:
            return cls.model_fields["occurred_at"].get_default(call_default_factory=True)
        if isinstance(value, UtcTimestamp):
            return cast(JsonValue, value)
        if isinstance(value, dict):
            try:
                return cast(JsonValue, UtcTimestamp.model_validate(value))
            except (SEUtcTimestampInvalidInstant, ValidationError) as error:
                raise SEEventEnvelopeInvalidOccurredAt(
                    f"Invalid occurred_at: {value!r}. "  # noqa: E501
                    "Must hold a timezone-aware instant."
                ) from error
        raise SEEventEnvelopeInvalidOccurredAt(
            f"Invalid occurred_at: {value!r}. "  # noqa: E501
            "Must be a UTC timestamp."
        )

    @field_validator("payload", mode="before")
    def validate_payload(cls, value: JsonValue) -> JsonValue:
        """Validate ``payload``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The object, or the default when None.

        Raises:
            SEEventEnvelopeInvalidPayload: When it is not an object.
        """
        if value is None:
            return cls.model_fields["payload"].get_default(call_default_factory=True)
        if not isinstance(value, dict):
            raise SEEventEnvelopeInvalidPayload(
                f"Invalid payload: {value!r}. "  # noqa: E501
                "Must be a JSON object."
            )
        return value
