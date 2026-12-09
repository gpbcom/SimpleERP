from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar, Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.vote import RequestVote
from erp_models.schema.responses.request.vote.exceptions import (
    SERequestVoteReceiptInvalidRequestId,
    SERequestVoteReceiptInvalidState,
    SERequestVoteReceiptInvalidVotedAt,
)


class RequestVoteReceipt(BaseModel):
    """The receipt returned when a company votes for a request or withdraws its vote.

    Attributes:
        REQUEST_ID_MIN (int): The smallest request number.
        request_id (int): The number of the request.
        state (VoteState): Whether the vote counts or is withdrawn.
        voted_at (datetime): When the company voted.
    """

    REQUEST_ID_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid", frozen=True)

    request_id: int = Field(description="The number of the request.")
    state: VoteState = Field(description="Whether the vote counts or is withdrawn.")
    voted_at: datetime = Field(description="When the company voted.")

    ##############
    # Validators #
    ##############

    @field_validator("request_id", mode="before")
    def validate_request_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``request_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number.

        Raises:
            SERequestVoteReceiptInvalidRequestId: When it is not an integer of ``REQUEST_ID_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_ID_MIN:
            raise SERequestVoteReceiptInvalidRequestId(
                f"Invalid request_id: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_ID_MIN} or more."
            )
        return value

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The member or its value.

        Raises:
            SERequestVoteReceiptInvalidState: When it is not a ``VoteState`` or one of its values.
        """
        if isinstance(value, VoteState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in VoteState}:
            raise SERequestVoteReceiptInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in VoteState)}."
            )
        return value

    @field_validator("voted_at", mode="before")
    def validate_voted_at(cls, value: JsonValue) -> Union[JsonValue, datetime]:
        """Validate ``voted_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The datetime.

        Raises:
            SERequestVoteReceiptInvalidVotedAt: When it is not a datetime or an ISO 8601 text.
        """
        if isinstance(value, datetime):
            return value
        if isinstance(value, str):
            try:
                return datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SERequestVoteReceiptInvalidVotedAt(
                    f"Invalid voted_at: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text."
                ) from error
        raise SERequestVoteReceiptInvalidVotedAt(
            f"Invalid voted_at: {value!r}. "  # noqa: E501
            "Must be a datetime or an ISO 8601 text."
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def from_vote(cls, vote: RequestVote) -> RequestVoteReceipt:
        """Build the receipt of one vote.

        Args:
            vote (RequestVote): The vote.

        Returns:
            RequestVoteReceipt: The receipt, copying the request, state and date of the vote.
        """
        return cls(request_id=vote.request, state=vote.state, voted_at=vote.voted_at)
