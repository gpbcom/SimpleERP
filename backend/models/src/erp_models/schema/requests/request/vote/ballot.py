from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.schema.requests.request.vote.exceptions import SEVoteBallotInvalidRequestId


class VoteBallot(FrozenErpModel):
    """The body of the request to vote on a declined request.

    Attributes:
        REQUEST_ID_MIN (int): The smallest issue number.
        model_config (ConfigDict): Unknown keys are refused and the body is frozen.
        request_id (int): The issue number of the declined request.
    """

    REQUEST_ID_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    request_id: int = Field(description="The issue number of the declined request.")

    @field_validator("request_id", mode="before")
    def validate_request_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``request_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The issue number.

        Raises:
            SEVoteBallotInvalidRequestId: When it is not an integer of the minimum or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_ID_MIN:
            raise SEVoteBallotInvalidRequestId(
                f"Invalid request_id: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.REQUEST_ID_MIN} or more."
            )
        return value
