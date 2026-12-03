from __future__ import annotations

# Standard library imports
import re
from decimal import Decimal, InvalidOperation
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_devops.models.kind_costs.exceptions.kind_cost_exceptions import (
    SEKindCostInvalidCostEur,
    SEKindCostInvalidRuns,
    SEKindCostInvalidWorkKind,
)


class KindCost(BaseModel):
    """What the runs of one kind of work cost a request, in total (UC-F25-18).

    Attributes:
        WORK_KIND_MAX (int): The longest kind of work.
        WORK_KIND_PATTERN (str): The shape of a kind of work, the one of ``RunCost``.
        RUNS_MIN (int): The fewest runs.
        COST_EUR_MIN (Decimal): The lowest cost.
        COST_EUR_PLACES (int): The decimals of a cost.
        work_kind (str): The kind of work.
        runs (int): How many runs did this kind of work.
        cost_eur (Decimal): What these runs cost together, in euros.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    WORK_KIND_MAX: ClassVar[int] = 128
    WORK_KIND_PATTERN: ClassVar[str] = r"\S+"
    RUNS_MIN: ClassVar[int] = 0
    COST_EUR_MIN: ClassVar[Decimal] = Decimal("0")
    COST_EUR_PLACES: ClassVar[int] = 2

    work_kind: str = Field(description="The kind of work.")
    runs: int = Field(description="How many runs did this kind of work.")
    cost_eur: Decimal = Field(description="What these runs cost together, in euros, with two decimals.")

    ##############
    # Validators #
    ##############

    @field_validator("work_kind", mode="before")
    def validate_work_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``work_kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEKindCostInvalidWorkKind: When it is not a kind of work without space.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.WORK_KIND_MAX
            or re.fullmatch(cls.WORK_KIND_PATTERN, value.strip()) is None
        ):
            raise SEKindCostInvalidWorkKind(
                f"Invalid work_kind: {value!r}. "  # noqa: E501
                f"Must be a kind of work without space of at most {cls.WORK_KIND_MAX} characters."
            )
        return value.strip()

    @field_validator("runs", mode="before")
    def validate_runs(cls, value: JsonValue) -> JsonValue:
        """Validate ``runs``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number of runs.

        Raises:
            SEKindCostInvalidRuns: When it is not an integer of ``RUNS_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.RUNS_MIN:
            raise SEKindCostInvalidRuns(
                f"Invalid runs: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.RUNS_MIN} or more."
            )
        return value

    @field_validator("cost_eur", mode="before")
    def validate_cost_eur(cls, value: JsonValue) -> Decimal:
        """Validate ``cost_eur``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Decimal: The cost, as a ``Decimal``.

        Raises:
            SEKindCostInvalidCostEur: When it is not a finite amount of ``COST_EUR_MIN`` or more, with at most
                ``COST_EUR_PLACES`` decimals.
        """
        message = (
            f"Invalid cost_eur: {value!r}. "  # noqa: E501
            f"Must be a finite amount of {cls.COST_EUR_MIN} or more with at most {cls.COST_EUR_PLACES} decimals."
        )
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SEKindCostInvalidCostEur(message)
        try:
            cost = Decimal(str(value).strip())
        except InvalidOperation as error:
            raise SEKindCostInvalidCostEur(message) from error
        if not cost.is_finite() or cost < cls.COST_EUR_MIN or cost != round(cost, cls.COST_EUR_PLACES):
            raise SEKindCostInvalidCostEur(message)
        return cost
