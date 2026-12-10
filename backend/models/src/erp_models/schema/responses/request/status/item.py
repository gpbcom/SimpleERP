from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Optional, Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestKind, RequestState
from erp_models.records.request.status import RequestStatus
from erp_models.schema.responses.request.status.exceptions import (
    SERequestStatusItemInvalidChangedAt,
    SERequestStatusItemInvalidKind,
    SERequestStatusItemInvalidReason,
    SERequestStatusItemInvalidReference,
    SERequestStatusItemInvalidRelease,
    SERequestStatusItemInvalidRequest,
    SERequestStatusItemInvalidStatus,
)


class RequestStatusItem(BaseModel):
    """One of a customer's own requests with its status (UC-F25-14).

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        REQUEST_MIN (int): The smallest USER ticket number.
        reference (RecordId): The submission identifier.
        request (Optional[int]): The USER ticket number, None until it is filed.
        kind (RequestKind): Whether it is a bug or a feature.
        status (RequestState): Where the request stands.
        release (Optional[str]): The release that shipped the request.
        reason (Optional[str]): The reason the request was declined.
        changed_at (Optional[datetime]): When the status last changed, with a time zone.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_MIN: ClassVar[int] = 1

    reference: RecordId = Field(description="The submission identifier.")
    request: Optional[int] = Field(default=None, description="The USER ticket number, None until it is filed.")
    kind: RequestKind = Field(description="Whether it is a bug or a feature.")
    status: RequestState = Field(description="Where the request stands.")
    release: Optional[str] = Field(default=None, description="The release that shipped the request.")
    reason: Optional[str] = Field(default=None, description="The reason the request was declined.")
    changed_at: Optional[datetime] = Field(default=None, description="When the status last changed, with a time zone.")

    ##############
    # Validators #
    ##############

    @field_validator("reference", mode="before")
    def validate_reference(cls, value: JsonValue) -> JsonValue:
        """Validate ``reference``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The reference.

        Raises:
            SERequestStatusItemInvalidReference: When it is not a text that is not empty.
        """
        text = RecordId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestStatusItemInvalidReference(
                f"Invalid reference: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return text.strip()

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The request, or its default for ``None``.

        Raises:
            SERequestStatusItemInvalidRequest: When it is not an integer of the minimum or more.
        """
        if value is None:
            return cls.model_fields["request"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERequestStatusItemInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_MIN} or more."
            )
        return value

    @field_validator("kind", mode="before")
    def validate_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The kind.

        Raises:
            SERequestStatusItemInvalidKind: When it is not one of the RequestKind values.
        """
        if isinstance(value, RequestKind):
            return value
        if not isinstance(value, str) or value not in {member.value for member in RequestKind}:
            raise SERequestStatusItemInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in RequestKind)}."
            )
        return value

    @field_validator("status", mode="before")
    def validate_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The status.

        Raises:
            SERequestStatusItemInvalidStatus: When it is not one of the RequestState values.
        """
        if isinstance(value, RequestState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in RequestState}:
            raise SERequestStatusItemInvalidStatus(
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
            JsonValue: The release, or its default for ``None``.

        Raises:
            SERequestStatusItemInvalidRelease: When it is not three numbers separated by dots.
        """
        if value is None:
            return cls.model_fields["release"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not RequestStatus.RELEASE_PATTERN.fullmatch(value.strip()):
            raise SERequestStatusItemInvalidRelease(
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
            JsonValue: The reason, or its default for ``None``.

        Raises:
            SERequestStatusItemInvalidReason: When it is not a text that is not empty.
        """
        if value is None:
            return cls.model_fields["reason"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SERequestStatusItemInvalidReason(
                f"Invalid reason: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("changed_at", mode="before")
    def validate_changed_at(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``changed_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The changed at, or its default for ``None``.

        Raises:
            SERequestStatusItemInvalidChangedAt: When it is not a moment with a time zone.
        """
        if value is None:
            return cls.model_fields["changed_at"].get_default(call_default_factory=True)
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SERequestStatusItemInvalidChangedAt(
                    f"Invalid changed_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SERequestStatusItemInvalidChangedAt(
                f"Invalid changed_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment
