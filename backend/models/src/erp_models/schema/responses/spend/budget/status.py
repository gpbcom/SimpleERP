from __future__ import annotations

# Standard library imports
from decimal import Decimal, InvalidOperation
from typing import ClassVar, List, Optional, Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.schema.responses.spend.budget.enums import BudgetState
from erp_models.schema.responses.spend.budget.exceptions import (
    SEBudgetStatusInvalidAmountEur,
    SEBudgetStatusInvalidRequestId,
    SEBudgetStatusInvalidSharePct,
    SEBudgetStatusInvalidSpentEur,
    SEBudgetStatusInvalidState,
    SEBudgetStatusInvalidThresholdsReached,
)


class BudgetStatus(BaseModel):
    """Where one request stands against its budget, as the budget endpoints answer it (D398, UC-F25-18, D587).

    Attributes:
        request_id (int): The number of the request.
        amount_eur (Optional[Decimal]): The budget, in euros, or ``None`` when none is set.
        spent_eur (Decimal): What the request has cost so far, in euros.
        share_pct (Decimal): The share of the budget spent, in percent.
        state (BudgetState): Whether the request is within its budget, warned or has reached it.
        thresholds_reached (List[int]): The warning thresholds, in percent, already reached.
        REQUEST_ID_MIN (int): The lowest request number.
        AMOUNT_EUR_MIN (Decimal): The lowest budget, one cent.
        SPENT_EUR_MIN (Decimal): The lowest spend.
        SHARE_PCT_MIN (Decimal): The lowest share.
        THRESHOLD_PCT_MIN (int): The lowest threshold.
        THRESHOLD_PCT_MAX (int): The highest threshold.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_ID_MIN: ClassVar[int] = 1
    AMOUNT_EUR_MIN: ClassVar[Decimal] = Decimal("0.01")
    SPENT_EUR_MIN: ClassVar[Decimal] = Decimal("0")
    SHARE_PCT_MIN: ClassVar[Decimal] = Decimal("0")
    THRESHOLD_PCT_MIN: ClassVar[int] = 1
    THRESHOLD_PCT_MAX: ClassVar[int] = 100

    request_id: int = Field(description="The number of the request.")
    amount_eur: Optional[Decimal] = Field(default=None, description="The budget, in euros, or none when none is set.")
    spent_eur: Decimal = Field(description="What the request has cost so far, in euros.")
    share_pct: Decimal = Field(default=Decimal("0"), description="The share of the budget spent, in percent.")
    state: BudgetState = Field(default=BudgetState.WITHIN, description="Where the request stands against its budget.")
    thresholds_reached: List[int] = Field(
        default_factory=list, description="The warning thresholds, in percent, already reached."
    )

    ##############
    # Validators #
    ##############

    @field_validator("request_id", mode="before")
    def validate_request_id(cls, value: JsonValue) -> JsonValue:
        """Validate ``request_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SEBudgetStatusInvalidRequestId: When it is not a whole number of at least ``REQUEST_ID_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_ID_MIN:
            raise SEBudgetStatusInvalidRequestId(
                f"Invalid request_id: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.REQUEST_ID_MIN}."
            )
        return value

    @field_validator("amount_eur", mode="before")
    def validate_amount_eur(cls, value: JsonValue) -> Optional[Decimal]:
        """Validate ``amount_eur``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Optional[Decimal]: The amount, as a ``Decimal``, or ``None`` when none is given.

        Raises:
            SEBudgetStatusInvalidAmountEur: When it is not a finite number of at least ``AMOUNT_EUR_MIN``
                with at most two decimals.
        """
        if value is None:
            return None
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SEBudgetStatusInvalidAmountEur(
                f"Invalid amount_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.AMOUNT_EUR_MIN} with at most two decimals."
            )
        try:
            amount = Decimal(str(value).strip())
            if not amount.is_finite() or amount < cls.AMOUNT_EUR_MIN:
                raise ValueError
            if amount != amount.quantize(Decimal("0.01")):
                raise ValueError
        except (InvalidOperation, ValueError) as error:
            raise SEBudgetStatusInvalidAmountEur(
                f"Invalid amount_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.AMOUNT_EUR_MIN} with at most two decimals."
            ) from error
        return amount

    @field_validator("spent_eur", mode="before")
    def validate_spent_eur(cls, value: JsonValue) -> Decimal:
        """Validate ``spent_eur``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Decimal: The amount, as a ``Decimal``.

        Raises:
            SEBudgetStatusInvalidSpentEur: When it is not a finite number of at least ``SPENT_EUR_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SEBudgetStatusInvalidSpentEur(
                f"Invalid spent_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.SPENT_EUR_MIN}."
            )
        try:
            amount = Decimal(str(value).strip())
            if not amount.is_finite() or amount < cls.SPENT_EUR_MIN:
                raise ValueError
        except (InvalidOperation, ValueError) as error:
            raise SEBudgetStatusInvalidSpentEur(
                f"Invalid spent_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.SPENT_EUR_MIN}."
            ) from error
        return amount

    @field_validator("share_pct", mode="before")
    def validate_share_pct(cls, value: JsonValue) -> Decimal:
        """Validate ``share_pct``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Decimal: The amount, as a ``Decimal``, or zero when none is given.

        Raises:
            SEBudgetStatusInvalidSharePct: When it is not a finite number of at least ``SHARE_PCT_MIN``.
        """
        if value is None:
            return Decimal(0)
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SEBudgetStatusInvalidSharePct(
                f"Invalid share_pct: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.SHARE_PCT_MIN}."
            )
        try:
            amount = Decimal(str(value).strip())
            if not amount.is_finite() or amount < cls.SHARE_PCT_MIN:
                raise ValueError
        except (InvalidOperation, ValueError) as error:
            raise SEBudgetStatusInvalidSharePct(
                f"Invalid share_pct: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.SHARE_PCT_MIN}."
            ) from error
        return amount

    @field_validator("state", mode="before")
    def validate_state(cls, value: JsonValue) -> Union[BudgetState, str]:
        """Validate ``state``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Union[BudgetState, str]: The member or its value, or ``BudgetState.WITHIN`` when none is given.

        Raises:
            SEBudgetStatusInvalidState: When it is not a ``BudgetState``.
        """
        if value is None:
            return BudgetState.WITHIN
        if isinstance(value, BudgetState):
            return value
        if not isinstance(value, str) or value.strip() not in {member.value for member in BudgetState}:
            raise SEBudgetStatusInvalidState(
                f"Invalid state: {value!r}. "  # noqa: E501
                f"Must be one of {[member.value for member in BudgetState]}."
            )
        return value.strip()

    @field_validator("thresholds_reached", mode="before")
    def validate_thresholds_reached(cls, value: JsonValue) -> JsonValue:
        """Validate ``thresholds_reached``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The list, or an empty one when none is given.

        Raises:
            SEBudgetStatusInvalidThresholdsReached: When it is not a list of whole numbers from
                ``THRESHOLD_PCT_MIN`` to ``THRESHOLD_PCT_MAX``.
        """
        if value is None:
            return []
        if not isinstance(value, list) or any(
            isinstance(item, bool)
            or not isinstance(item, int)
            or not cls.THRESHOLD_PCT_MIN <= item <= cls.THRESHOLD_PCT_MAX
            for item in value
        ):
            raise SEBudgetStatusInvalidThresholdsReached(
                f"Invalid thresholds_reached: {value!r}. "  # noqa: E501
                f"Must be a list of whole numbers from {cls.THRESHOLD_PCT_MIN} to {cls.THRESHOLD_PCT_MAX}."
            )
        return value
