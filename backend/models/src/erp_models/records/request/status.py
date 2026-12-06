from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Optional

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.records.request.enums import RequestState
from erp_models.records.request.exceptions import (
    SERequestStatusInvalidRelease,
    SERequestStatusInvalidRequest,
    SERequestStatusInvalidStatus,
    SERequestStatusShippedWithoutRelease,
)


class RequestStatus(BaseModel):
    """What the customer is told about the progress of their request (E-F25-09).

    Attributes:
        RELEASE_PATTERN (re.Pattern[str]): The shape of a release, ``digits.digits.digits``.
        REQUEST_MIN (int): The smallest request number.
        request (int): The number of the request.
        status (RequestState): Where the request stands.
        release (Optional[str]): The release that ships it, set once it is shipped.

    Notes:
        - The customer is told in plain words (BR-F25-09).
        - **A shipped request always names its release.**
    """

    RELEASE_PATTERN: ClassVar[re.Pattern[str]] = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
    REQUEST_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid")

    request: int = Field(description="The number of the request.")
    status: RequestState = Field(description="Where the request stands.")
    release: Optional[str] = Field(default=None, description="The release that ships the request, once shipped.")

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
            JsonValue: The state, as a ``RequestState`` or its value.

        Raises:
            SERequestStatusInvalidStatus: When it is not one of the states.
        """
        if isinstance(value, RequestState):
            return value
        if not isinstance(value, str) or value not in {state.value for state in RequestState}:
            raise SERequestStatusInvalidStatus(
                f"Invalid status: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(state.value for state in RequestState)}."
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

    @model_validator(mode="after")
    def validate_shipped_has_release(self) -> RequestStatus:
        """Check that a shipped request names its release.

        Returns:
            RequestStatus: The same model.

        Raises:
            SERequestStatusShippedWithoutRelease: When the status is shipped and there is no release.
        """
        if self.status is RequestState.SHIPPED and self.release is None:
            raise SERequestStatusShippedWithoutRelease(
                f"Invalid release: {self.release!r}. "  # noqa: E501
                "Must be set when the status is shipped."
            )
        return self
