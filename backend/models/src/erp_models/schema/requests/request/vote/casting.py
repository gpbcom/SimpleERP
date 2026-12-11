from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.ids.company_id import CompanyId
from erp_models.schema.requests.request.vote.exceptions import (
    SEVoteCastingInvalidCompany,
    SEVoteCastingInvalidRequest,
)


class VoteCasting(FrozenErpModel):
    """What a vote takes to record one company's vote on a declined request.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused and the model is frozen.
        REQUEST_MIN (int): The smallest issue number.
        request (int): The issue number of the declined request.
        company (CompanyId): The voting company, from the caller's context.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_MIN: ClassVar[int] = 1

    request: int = Field(description="The issue number of the declined request.")
    company: CompanyId = Field(description="The voting company, from the caller's context.")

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
            SEVoteCastingInvalidRequest: When it is not an integer of the minimum or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SEVoteCastingInvalidRequest(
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
            JsonValue: The company.

        Raises:
            SEVoteCastingInvalidCompany: When it is not a text that is not empty.
        """
        text = CompanyId.text_of(value)
        if not isinstance(text, str) or not text.strip():
            raise SEVoteCastingInvalidCompany(
                f"Invalid company: {value!r}. "  # noqa: E501
                "Must be a text that is not empty."
            )
        return text.strip()
