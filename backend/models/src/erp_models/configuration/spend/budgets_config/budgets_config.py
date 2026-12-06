from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, List, Optional

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.configuration.spend.budgets_config.exceptions.budgets_config_exceptions import (
    SEBudgetsConfigInvalidDefaultTurnLimit,
    SEBudgetsConfigInvalidTurnLimits,
    SEBudgetsConfigInvalidWarningThresholdsPct,
)


class BudgetsConfig(BaseModel):
    """How the agents' budgets warn, then stop (D398, BR-F22-05, BR-F25-11).

    Attributes:
        THRESHOLD_MIN (int): The lower bound of a warning threshold, exclusive.
        THRESHOLD_MAX (int): The upper bound of a warning threshold, exclusive: at 100 per cent the budget stops.
        TURN_LIMIT_MIN (int): The smallest turn limit.
        model_config (ConfigDict): Unknown keys are refused, and defaults are validated.
        warning_thresholds_pct (List[int]): The percentages of a budget at which a warning is raised, ascending.
        turn_limits (Dict[str, int]): The turn limit of each kind of run.
        default_turn_limit (Optional[int]): The turn limit of a kind of run with none of its own, or ``None``.
    """

    THRESHOLD_MIN: ClassVar[int] = 0
    THRESHOLD_MAX: ClassVar[int] = 100
    TURN_LIMIT_MIN: ClassVar[int] = 1

    model_config = ConfigDict(extra="forbid", validate_default=True)

    warning_thresholds_pct: List[int] = Field(
        default_factory=lambda: [80], description="The percentages of a budget at which a warning is raised."
    )
    turn_limits: Dict[str, int] = Field(default_factory=dict, description="The turn limit of each kind of run.")
    default_turn_limit: Optional[int] = Field(
        default=None, description="The turn limit of a kind of run with none of its own."
    )

    @field_validator("warning_thresholds_pct", mode="before")
    def validate_warning_thresholds_pct(cls, value: JsonValue) -> JsonValue:
        """Validate ``warning_thresholds_pct``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The thresholds, or the default when it is ``None``.

        Raises:
            SEBudgetsConfigInvalidWarningThresholdsPct: When it is not a non-empty, strictly ascending list of
                integers above 0 and below 100.
        """
        if value is None:
            return cls.model_fields["warning_thresholds_pct"].get_default(call_default_factory=True)
        items: List[int] = []
        if isinstance(value, list):
            items = [item for item in value if isinstance(item, int) and not isinstance(item, bool)]
        valid = (
            isinstance(value, list)
            and bool(value)
            and len(items) == len(value)
            and all(cls.THRESHOLD_MIN < item < cls.THRESHOLD_MAX for item in items)
            and items == sorted(set(items))
        )
        if not valid:
            raise SEBudgetsConfigInvalidWarningThresholdsPct(
                f"Invalid warning_thresholds_pct: {value!r}. "  # noqa: E501
                f"Must be a non-empty ascending list of integers above {cls.THRESHOLD_MIN} "
                f"and below {cls.THRESHOLD_MAX}."
            )
        return value

    @field_validator("turn_limits", mode="before")
    def validate_turn_limits(cls, value: JsonValue) -> JsonValue:
        """Validate ``turn_limits``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The limits, or the default when it is ``None``.

        Raises:
            SEBudgetsConfigInvalidTurnLimits: When it is not a mapping of non-empty names to positive integers.
        """
        if value is None:
            return cls.model_fields["turn_limits"].get_default(call_default_factory=True)
        if not isinstance(value, dict) or not all(
            bool(name.strip())
            and isinstance(limit, int)
            and not isinstance(limit, bool)
            and limit >= cls.TURN_LIMIT_MIN
            for name, limit in value.items()
        ):
            raise SEBudgetsConfigInvalidTurnLimits(
                f"Invalid turn_limits: {value!r}. "  # noqa: E501
                f"Must map non-empty names to integers of at least {cls.TURN_LIMIT_MIN}."
            )
        return {name.strip(): limit for name, limit in value.items()}

    @field_validator("default_turn_limit", mode="before")
    def validate_default_turn_limit(cls, value: JsonValue) -> JsonValue:
        """Validate ``default_turn_limit``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The limit, or ``None`` for no limit.

        Raises:
            SEBudgetsConfigInvalidDefaultTurnLimit: When it is neither ``None`` nor an integer of at least
                ``TURN_LIMIT_MIN``.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.TURN_LIMIT_MIN:
            raise SEBudgetsConfigInvalidDefaultTurnLimit(
                f"Invalid default_turn_limit: {value!r}. "  # noqa: E501
                f"Must be an integer of at least {cls.TURN_LIMIT_MIN}."
            )
        return value
