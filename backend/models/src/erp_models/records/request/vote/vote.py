from __future__ import annotations

# Standard library imports
from datetime import datetime
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.records.request.vote.enums import VoteState
from erp_models.records.request.vote.exceptions import (
    SERequestVoteInvalidCompany,
    SERequestVoteInvalidRequest,
    SERequestVoteInvalidState,
    SERequestVoteInvalidVotedAt,
)


class RequestVote(FrozenErpModel):
    """One company's vote for one request (E-F25-14).

    Attributes:
        REQUEST_MIN (int): The smallest request number.
        request (int): The number of the request.
        company (CompanyId): The voting company, never shown publicly.
        voted_at (datetime): When the company voted, timezone-aware.
        state (VoteState): Whether the vote counts.
    """

    REQUEST_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid", frozen=True)

    request: int = Field(description="The number of the request.")
    company: CompanyId = Field(description="The voting company, never shown publicly.")
    voted_at: datetime = Field(description="When the company voted, timezone-aware.")
    state: VoteState = Field(default=VoteState.COUNTED, description="Whether the vote counts.")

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
            SERequestVoteInvalidRequest: When it is not an integer of ``REQUEST_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERequestVoteInvalidRequest(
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
            SERequestVoteInvalidCompany: When it is not a non-empty text.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SERequestVoteInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return text.strip()

    @field_validator("voted_at", mode="before")
    def validate_voted_at(cls, value: JsonValue) -> JsonValue:
        """Validate ``voted_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The datetime, or the stripped text it is read from.

        Raises:
            SERequestVoteInvalidVotedAt: When it is not an aware datetime or an ISO 8601 text with an offset.
        """
        if isinstance(value, datetime):
            aware = value.tzinfo is not None and value.utcoffset() is not None
        elif isinstance(value, str):
            try:
                parsed = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SERequestVoteInvalidVotedAt(
                    f"Invalid voted_at: {value!r}. "  # noqa: E501
                    "Must be an ISO 8601 text with an offset."
                ) from error
            aware = parsed.tzinfo is not None and parsed.utcoffset() is not None
        else:
            aware = False
        if not aware:
            raise SERequestVoteInvalidVotedAt(
                f"Invalid voted_at: {value!r}. "  # noqa: E501
                "Must be a timezone-aware datetime."
            )
        return value.strip() if isinstance(value, str) else value

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The value, as a ``VoteState`` or its value, or the default when ``None``.

        Raises:
            SERequestVoteInvalidState: When it is not one of the values.
        """
        if value is None:
            return cls.model_fields["state"].get_default(call_default_factory=True)
        if isinstance(value, VoteState):
            return value
        if not isinstance(value, str) or value not in {member.value for member in VoteState}:
            raise SERequestVoteInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                f"Must be one of {sorted(member.value for member in VoteState)}."
            )
        return value
