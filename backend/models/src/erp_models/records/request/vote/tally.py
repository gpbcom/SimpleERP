from __future__ import annotations

# Third-party imports
from pydantic import Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.vote.exceptions import (
    SERequestVoteTallyInvalidRequest,
    SERequestVoteTallyInvalidVoted,
    SERequestVoteTallyInvalidVotes,
)


class RequestVoteTally(FrozenErpModel):
    """The votes one request holds, counted by the database (E-F25-14).

    Attributes:
        request (int): The number of the request.
        votes (int): How many counted votes it holds.
        voted (bool): Whether the asking company voted for it.

    Notes:
        The database counts them, so that no row is read to build them (D593).
    """

    request: int = Field(description="The number of the request.")
    votes: int = Field(default=0, description="How many counted votes it holds.")
    voted: bool = Field(default=False, description="Whether the asking company voted for it.")

    ##############
    # Validators #
    ##############

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number.

        Raises:
            SERequestVoteTallyInvalidRequest: When it is not an integer of 1 or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise SERequestVoteTallyInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                "Must be an integer of 1 or more."
            )
        return value

    @field_validator("votes", mode="before")
    def validate_votes(cls, value: JsonValue) -> JsonValue:
        """Validate ``votes``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when ``None``.

        Raises:
            SERequestVoteTallyInvalidVotes: When it is not an integer of 0 or more.
        """
        if value is None:
            return cls.model_fields["votes"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise SERequestVoteTallyInvalidVotes(
                f"Invalid votes: {value!r}. "  # noqa: E501
                "Must be an integer of 0 or more."
            )
        return value

    @field_validator("voted", mode="before")
    def validate_voted(cls, value: JsonValue) -> JsonValue:
        """Validate ``voted``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The boolean, or the default when ``None``.

        Raises:
            SERequestVoteTallyInvalidVoted: When it is not a boolean.
        """
        if value is None:
            return cls.model_fields["voted"].get_default(call_default_factory=True)
        if not isinstance(value, bool):
            raise SERequestVoteTallyInvalidVoted(
                f"Invalid voted: {value!r}. "  # noqa: E501
                "Must be a boolean."
            )
        return value
