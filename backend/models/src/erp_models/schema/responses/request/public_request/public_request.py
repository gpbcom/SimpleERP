from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Optional, Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.schema.responses.request.public_request.exceptions import (
    SEPublicRequestInvalidDeclinedAt,
    SEPublicRequestInvalidReason,
    SEPublicRequestInvalidRequest,
    SEPublicRequestInvalidTitle,
    SEPublicRequestInvalidVoted,
    SEPublicRequestInvalidVotes,
)


class PublicRequest(BaseModel):
    """A declined request in the public list, with no company or person name (BR-F25-17).

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        REQUEST_MIN (int): The smallest issue number.
        VOTES_MIN (int): The smallest number of votes.
        request (int): The issue number of the declined request.
        title (Optional[str]): The issue's title.
        reason (str): The maintainer's reason for declining.
        votes (int): The number of companies that voted.
        voted (bool): Whether the caller's company voted.
        declined_at (datetime): When the request was declined, with a time zone.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_MIN: ClassVar[int] = 1
    VOTES_MIN: ClassVar[int] = 0

    request: int = Field(description="The issue number of the declined request.")
    title: Optional[str] = Field(default=None, description="The issue's title.")
    reason: str = Field(description="The maintainer's reason for declining.")
    votes: int = Field(description="The number of companies that voted.")
    voted: bool = Field(default=False, description="Whether the caller's company voted.")
    declined_at: datetime = Field(description="When the request was declined, with a time zone.")

    ##############
    # Validators #
    ##############

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The request.

        Raises:
            SEPublicRequestInvalidRequest: When it is not an integer of the minimum or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SEPublicRequestInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_MIN} or more."
            )
        return value

    @field_validator("title", mode="before")
    def validate_title(cls, value: JsonValue) -> JsonValue:
        """Validate ``title``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The title, or its default for ``None``.

        Raises:
            SEPublicRequestInvalidTitle: When it is not a text that is not empty.
        """
        if value is None:
            return cls.model_fields["title"].get_default(call_default_factory=True)
        if not isinstance(value, str) or not value.strip():
            raise SEPublicRequestInvalidTitle(
                f"Invalid title: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("reason", mode="before")
    def validate_reason(cls, value: JsonValue) -> JsonValue:
        """Validate ``reason``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The reason.

        Raises:
            SEPublicRequestInvalidReason: When it is not a text that is not empty.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEPublicRequestInvalidReason(
                f"Invalid reason: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return value.strip()

    @field_validator("votes", mode="before")
    def validate_votes(cls, value: JsonValue) -> JsonValue:
        """Validate ``votes``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The votes.

        Raises:
            SEPublicRequestInvalidVotes: When it is not an integer of the minimum or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.VOTES_MIN:
            raise SEPublicRequestInvalidVotes(
                f"Invalid votes: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.VOTES_MIN} or more."
            )
        return value

    @field_validator("voted", mode="before")
    def validate_voted(cls, value: JsonValue) -> JsonValue:
        """Validate ``voted``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The voted, or its default for ``None``.

        Raises:
            SEPublicRequestInvalidVoted: When it is not a bool.
        """
        if value is None:
            return cls.model_fields["voted"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SEPublicRequestInvalidVoted(
                f"Invalid voted: {value!r}. "  # noqa: E501
                "Must be true or false."
            )
        return value

    @field_validator("declined_at", mode="before")
    def validate_declined_at(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``declined_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[JsonValue, datetime]: The declined at.

        Raises:
            SEPublicRequestInvalidDeclinedAt: When it is not a moment with a time zone.
        """
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEPublicRequestInvalidDeclinedAt(
                    f"Invalid declined_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SEPublicRequestInvalidDeclinedAt(
                f"Invalid declined_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment
