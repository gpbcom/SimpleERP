from __future__ import annotations

# Standard library imports
import re
from datetime import datetime
from typing import ClassVar, Optional

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.enums import RequestState
from erp_models.records.request.exceptions import (
    SERequestStatusDeclinedWithoutReason,
    SERequestStatusInvalidChangedAt,
    SERequestStatusInvalidReason,
    SERequestStatusInvalidRelease,
    SERequestStatusInvalidRequest,
    SERequestStatusInvalidStatus,
    SERequestStatusInvalidTitle,
    SERequestStatusPlannedWithoutRelease,
    SERequestStatusShippedWithoutRelease,
)


class RequestStatus(FrozenErpModel):
    """What the customer is told about the progress of their request (E-F25-09).

    Attributes:
        RELEASE_PATTERN (re.Pattern[str]): The shape of a release, ``digits.digits.digits``.
        REQUEST_MIN (int): The smallest request number.
        REASON_LENGTH_MAX (int): The longest reason.
        TITLE_LENGTH_MAX (int): The longest title.
        request (int): The number of the request.
        status (RequestState): Where the request stands.
        release (Optional[str]): The release that ships the request, once shipped.
        reason (Optional[str]): The reason the request is declined, in plain words.
        title (Optional[str]): The sanitised title of the user ticket.
        changed_at (datetime): When the status last changed, timezone-aware.
    """

    RELEASE_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
    REQUEST_MIN: ClassVar[int] = 1
    REASON_LENGTH_MAX: ClassVar[int] = 500
    TITLE_LENGTH_MAX: ClassVar[int] = 200

    model_config = ConfigDict(extra="forbid", frozen=True)

    request: int = Field(description="The number of the request.")
    status: RequestState = Field(description="Where the request stands.")
    release: Optional[str] = Field(default=None, description="The release that ships the request, once shipped.")
    reason: Optional[str] = Field(default=None, description="The reason the request is declined, in plain words.")
    title: Optional[str] = Field(default=None, description="The sanitised title of the user ticket.")
    changed_at: datetime = Field(description="When the status last changed, timezone-aware.")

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
            SERequestStatusInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERequestStatusInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_MIN} or more."
            )
        return value

    @field_validator("status", mode="before")
    def validate_status(cls, value: JsonValue) -> JsonValue:
        """Validate ``status``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, as a ``RequestState`` or its value.

        Raises:
            SERequestStatusInvalidStatus: When it is not one of the values.
        """
        if isinstance(value, RequestState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in RequestState}:
            raise SERequestStatusInvalidStatus(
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
            SERequestStatusInvalidRelease: When it is not made of three numbers separated by dots.
        """
        if value is None:
            return cls.model_fields["release"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not cls.RELEASE_PATTERN.fullmatch(value.strip()):
            raise SERequestStatusInvalidRelease(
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
            SERequestStatusInvalidReason: When it is not a non-empty text of ``REASON_LENGTH_MAX`` characters or fewer.
        """
        if value is None:
            return cls.model_fields["reason"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > cls.REASON_LENGTH_MAX:
            raise SERequestStatusInvalidReason(
                f"Invalid reason: {value!r}. "  # noqa: E501
                f"Must be a non-empty text of {cls.REASON_LENGTH_MAX} characters or fewer."
            )
        return value.strip()

    @field_validator("title", mode="before")
    def validate_title(cls, value: JsonValue) -> JsonValue:
        """Validate ``title``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text, or the default when ``None``.

        Raises:
            SERequestStatusInvalidTitle: When it is not a non-empty text of ``TITLE_LENGTH_MAX`` characters or fewer.
        """
        if value is None:
            return cls.model_fields["title"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > cls.TITLE_LENGTH_MAX:
            raise SERequestStatusInvalidTitle(
                f"Invalid title: {value!r}. "  # noqa: E501
                f"Must be a non-empty text of {cls.TITLE_LENGTH_MAX} characters or fewer."
            )
        return value.strip()

    @field_validator("changed_at", mode="before")
    def validate_changed_at(cls, value: JsonValue) -> JsonValue:
        """Validate ``changed_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The datetime, or the stripped text it is read from.

        Raises:
            SERequestStatusInvalidChangedAt: When it is not an aware datetime or an ISO 8601 text with an offset.
        """
        if isinstance(value, datetime):
            aware = value.tzinfo is not None and value.utcoffset() is not None
        elif isinstance(value, str):
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SERequestStatusInvalidChangedAt(
                    f"Invalid changed_at: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text with an offset."
                ) from error
            aware = parsed.tzinfo is not None and parsed.utcoffset() is not None
        else:
            aware = False
        if not aware:
            raise SERequestStatusInvalidChangedAt(
                f"Invalid changed_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware datetime."
            )
        return value.strip() if isinstance(value, str) else value

    @model_validator(mode="after")
    def validate_state_details(self) -> RequestStatus:
        """Check that a shipped or planned request names its release and a declined one its reason.

        Returns:
            RequestStatus: The same model.

        Raises:
            SERequestStatusShippedWithoutRelease: When the status is shipped and there is no release.
            SERequestStatusPlannedWithoutRelease: When the status is planned and there is no release.
            SERequestStatusDeclinedWithoutReason: When the status is declined and there is no reason.
        """
        if self.status is RequestState.SHIPPED and self.release is None:
            raise SERequestStatusShippedWithoutRelease(
                f"Invalid release: {self.release!r}. "  # noqa: E501
                "Must be set when the status is shipped."
            )
        if self.status is RequestState.PLANNED and self.release is None:
            raise SERequestStatusPlannedWithoutRelease(
                f"Invalid release: {self.release!r}. "  # noqa: E501
                "Must be set when the status is planned."
            )
        if self.status is RequestState.DECLINED and self.reason is None:
            raise SERequestStatusDeclinedWithoutReason(
                f"Invalid reason: {self.reason!r}. "  # noqa: E501
                "Must be set when the status is declined."
            )
        return self
