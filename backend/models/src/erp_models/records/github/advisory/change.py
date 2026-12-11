from __future__ import annotations

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator, model_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.github.advisory.enums import GithubAdvisoryState
from erp_models.records.github.advisory.exceptions import SEGithubAdvisoryChangeInvalidState


class GithubAdvisoryChange(FrozenErpModel):
    """What the service sends to move a private advisory to another state.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the change is frozen.
        state (GithubAdvisoryState): The state the advisory is moved to.
    """

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    state: GithubAdvisoryState = Field(description="The state the advisory is moved to.")

    @model_validator(mode="before")
    @classmethod
    def validate_state_given(cls, value: JsonValue) -> JsonValue:
        """Make a missing ``state`` reach its own validator.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The input, with ``state`` set to ``None`` when a mapping leaves it out.
        """
        if isinstance(value, dict) and "state" not in value:
            return {**value, "state": None}
        return value

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> JsonValue:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The state, as a member or its text.

        Raises:
            SEGithubAdvisoryChangeInvalidState: When it is not one of the states.
        """
        if not isinstance(value, str) or value not in {member.value for member in GithubAdvisoryState}:
            raise SEGithubAdvisoryChangeInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                "Must be one of closed or published."
            )
        return value
