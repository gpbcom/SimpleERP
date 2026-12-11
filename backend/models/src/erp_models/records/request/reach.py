from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.request.exceptions import (
    SEReachInvalidCompanies,
    SEReachInvalidUsers,
    SEReachInvalidVotes,
)


class Reach(FrozenErpModel):
    """The companies and users a USER ticket affects, and its votes.

    Attributes:
        COMPANIES_MIN (int): The smallest number of companies.
        USERS_MIN (int): The smallest number of users.
        VOTES_MIN (int): The smallest number of votes.
        model_config (ConfigDict): Pydantic configuration, which refuses unknown keys and assignment.
        companies (int): The number of companies the ticket affects.
        users (int): The number of users the ticket affects.
        votes (int): The number of votes the ticket received.

    Notes:
        The priority of a ticket is computed from its reach (BR-F25-14).
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    COMPANIES_MIN: ClassVar[int] = 0
    USERS_MIN: ClassVar[int] = 0
    VOTES_MIN: ClassVar[int] = 0

    companies: int = Field(default=0, description="The number of companies the ticket affects.")
    users: int = Field(default=0, description="The number of users the ticket affects.")
    votes: int = Field(default=0, description="The number of votes the ticket received.")

    @field_validator("companies", mode="before")
    def validate_companies(cls, value: JsonValue) -> JsonValue:
        """Validate ``companies``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number of companies.

        Raises:
            SEReachInvalidCompanies: When it is not an integer of at least ``COMPANIES_MIN``.
        """
        if value is None:
            return cls.model_fields["companies"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.COMPANIES_MIN:
            raise SEReachInvalidCompanies(
                f"Invalid companies: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.COMPANIES_MIN}."
            )
        return value

    @field_validator("users", mode="before")
    def validate_users(cls, value: JsonValue) -> JsonValue:
        """Validate ``users``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number of users.

        Raises:
            SEReachInvalidUsers: When it is not an integer of at least ``USERS_MIN``.
        """
        if value is None:
            return cls.model_fields["users"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.USERS_MIN:
            raise SEReachInvalidUsers(
                f"Invalid users: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.USERS_MIN}."
            )
        return value

    @field_validator("votes", mode="before")
    def validate_votes(cls, value: JsonValue) -> JsonValue:
        """Validate ``votes``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number of votes.

        Raises:
            SEReachInvalidVotes: When it is not an integer of at least ``VOTES_MIN``.
        """
        if value is None:
            return cls.model_fields["votes"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.VOTES_MIN:
            raise SEReachInvalidVotes(
                f"Invalid votes: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.VOTES_MIN}."
            )
        return value
