from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.enums import RequestState
from erp_models.records.request.status import RequestStatus
from erp_models.records.request.webhook.enums import WebhookEvent
from erp_models.records.request.webhook.exceptions import (
    SERequestWebhookInvalidCompany,
    SERequestWebhookInvalidEvent,
    SERequestWebhookInvalidOccurredAt,
    SERequestWebhookInvalidReason,
    SERequestWebhookInvalidRelease,
    SERequestWebhookInvalidRequest,
    SERequestWebhookInvalidStatus,
)


class RequestWebhook(FrozenErpModel):
    """One request status changed event for one reporting company (integrations page).

    Attributes:
        REQUEST_MIN (int): The smallest request number.
        event (WebhookEvent): What the webhook tells.
        request (int): The number of the request.
        company (CompanyId): The reporting company.
        status (RequestState): The new status.
        release (Optional[str]): The release that ships the request.
        reason (Optional[str]): The reason, in plain words.
        occurred_at (datetime): When the status changed, timezone-aware.
    """

    REQUEST_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid", frozen=True)

    event: WebhookEvent = Field(default=WebhookEvent.REQUEST_STATUS_CHANGED, description="What the webhook tells.")
    request: int = Field(description="The number of the request.")
    company: CompanyId = Field(description="The reporting company.")
    status: RequestState = Field(description="The new status.")
    release: Optional[str] = Field(default=None, description="The release that ships the request.")
    reason: Optional[str] = Field(default=None, description="The reason, in plain words.")
    occurred_at: datetime = Field(description="When the status changed, timezone-aware.")

    ##############
    # Validators #
    ##############

    @field_validator("event", mode="before")
    def validate_event(cls, value: JsonValue) -> JsonValue:
        """Validate ``event``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, as a ``WebhookEvent`` or its value, or the default when ``None``.

        Raises:
            SERequestWebhookInvalidEvent: When it is not one of the values.
        """
        if value is None:
            return cls.model_fields["event"].get_default(call_default_factory=True)
        if isinstance(value, WebhookEvent):
            return value
        if not isinstance(value, str) or value not in {member.value for member in WebhookEvent}:
            raise SERequestWebhookInvalidEvent(
                f"Invalid event: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in WebhookEvent)}."
            )
        return value

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The same number.

        Raises:
            SERequestWebhookInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERequestWebhookInvalidRequest(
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
            SERequestWebhookInvalidCompany: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestWebhookInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("status", mode="before")
    def validate_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, as a ``RequestState`` or its value.

        Raises:
            SERequestWebhookInvalidStatus: When it is not one of the values.
        """
        if isinstance(value, RequestState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in RequestState}:
            raise SERequestWebhookInvalidStatus(
                f"Invalid status: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in RequestState)}."
            )
        return value

    @field_validator("release", mode="before")
    def validate_release(cls, value: JsonValue) -> JsonValue:
        """Validate ``release``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped release, or the default when ``None``.

        Raises:
            SERequestWebhookInvalidRelease: When it is not made of three numbers separated by dots.
        """
        if value is None:
            return cls.model_fields["release"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not RequestStatus.RELEASE_PATTERN.fullmatch(value.strip()):
            raise SERequestWebhookInvalidRelease(
                f"Invalid release: {value!r}. "  # noqa: E501
                "Must be three numbers separated by dots, such as 3.4.0."
            )
        return value.strip()

    @field_validator("reason", mode="before")
    def validate_reason(cls, value: JsonValue) -> JsonValue:
        """Validate ``reason``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestWebhookInvalidReason: When it is not a non-empty text.
        """
        if value is None:
            return cls.model_fields["reason"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestWebhookInvalidReason(
                f"Invalid reason: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("occurred_at", mode="before")
    def validate_occurred_at(cls, value: JsonValue) -> JsonValue:
        """Validate ``occurred_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The datetime, or the stripped text it is read from.

        Raises:
            SERequestWebhookInvalidOccurredAt: When it is not an aware datetime or an ISO 8601 text with an offset.
        """
        if isinstance(value, datetime):
            aware = value.tzinfo is not None and value.utcoffset() is not None
        elif isinstance(value, str):
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SERequestWebhookInvalidOccurredAt(
                    f"Invalid occurred_at: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text with an offset."
                ) from error
            aware = parsed.tzinfo is not None and parsed.utcoffset() is not None
        else:
            aware = False
        if not aware:
            raise SERequestWebhookInvalidOccurredAt(
                f"Invalid occurred_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware datetime."
            )
        return value.strip() if isinstance(value, str) else value
