from __future__ import annotations

# Standard library imports
import re
from decimal import Decimal, InvalidOperation
from typing import ClassVar

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.schema.responses.spend.cost.exceptions import (
    SEKindCostInvalidCostEur,
    SEKindCostInvalidKind,
    SEKindCostInvalidRunCount,
)


class KindCost(BaseModel):
    """What the runs of one kind of work cost a request, in total, as the cost endpoints answer it (UC-F25-18, D587).

    Attributes:
        KIND_MAX (int): The longest kind of work.
        KIND_PATTERN (str): The shape of a kind of work, the one of ``RunCost``.
        RUN_COUNT_MIN (int): The fewest runs.
        COST_EUR_MIN (Decimal): The lowest cost.
        COST_EUR_PLACES (int): The decimals of a cost.
        kind (str): The kind of work.
        cost_eur (Decimal): What the runs cost together, in euros, with two decimals.
        run_count (int): How many runs did this kind of work.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    KIND_MAX: ClassVar[int] = 128
    KIND_PATTERN: ClassVar[str] = r"\S+"
    RUN_COUNT_MIN: ClassVar[int] = 0
    COST_EUR_MIN: ClassVar[Decimal] = Decimal("0")
    COST_EUR_PLACES: ClassVar[int] = 2

    kind: str = Field(description="The kind of work.")
    cost_eur: Decimal = Field(description="What the runs cost together, in euros.")
    run_count: int = Field(description="How many runs did this kind of work.")

    ##############
    # Validators #
    ##############

    @field_validator("kind", mode="before")
    def validate_work_kind(cls, value: JsonValue) -> JsonValue:
        """Validate ``kind``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SEKindCostInvalidKind: When it is not a kind of work without space.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.KIND_MAX
            or re.fullmatch(cls.KIND_PATTERN, value.strip()) is None
        ):
            raise SEKindCostInvalidKind(
                f"Invalid kind: {value!r}. "  # noqa: E501
                f"Must be a kind of work without space of at most {cls.KIND_MAX} characters."
            )
        return value.strip()

    @field_validator("run_count", mode="before")
    def validate_run_count(cls, value: JsonValue) -> JsonValue:
        """Validate ``run_count``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number of runs.

        Raises:
            SEKindCostInvalidRunCount: When it is not an integer of ``RUN_COUNT_MIN`` or more.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.RUN_COUNT_MIN:
            raise SEKindCostInvalidRunCount(
                f"Invalid run_count: {value!r}. "  # noqa: E501
                f"Must be an integer of {cls.RUN_COUNT_MIN} or more."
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
