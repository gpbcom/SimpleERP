from __future__ import annotations

# Standard library imports
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.agent.quality_config.exceptions.quality_config_exceptions import (
    SEQualityConfigInvalidMinRuns,
)


class QualityConfig(BaseModel):
    """How the quality of the agents' work is measured (UC-F25-19).

    Attributes:
        MIN_RUNS_MIN (int): The smallest accepted ``min_runs``.
        model_config (ConfigDict): Unknown keys are refused, and defaults are validated.
        min_runs (int): The number of runs below which a quality figure is not reliable.
    """

    MIN_RUNS_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid", validate_default=True)

    min_runs: int = Field(default=10, description="The number of runs below which a quality figure is not reliable.")

    @field_validator("min_runs", mode="before")
    def validate_min_runs(cls, value: JsonValue) -> JsonValue:
        """Validate ``min_runs``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, or the default when it is ``None``.

        Raises:
            SEQualityConfigInvalidMinRuns: When it is not an integer of at least ``MIN_RUNS_MIN``.
        """
        if value is None:
            return cls.model_fields["min_runs"].get_default(call_default_factory=True)
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.MIN_RUNS_MIN:
            raise SEQualityConfigInvalidMinRuns(
                f"Invalid min_runs: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.MIN_RUNS_MIN}."
            )
        return value
