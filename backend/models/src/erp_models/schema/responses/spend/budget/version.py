from __future__ import annotations

# Standard library imports
from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import ClassVar, Union

# Third-party imports
from pydantic import BaseModel, ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.records.spend.budget.request import RequestBudget
from erp_models.schema.responses.spend.budget.exceptions import (
    SEBudgetVersionInvalidAmountEur,
    SEBudgetVersionInvalidRequestId,
    SEBudgetVersionInvalidSetAt,
    SEBudgetVersionInvalidSetBy,
)


class BudgetVersion(BaseModel):
    """One version of the budget of a request, as the budget endpoints answer it (D398, D587).

    Attributes:
        request_id (int): The number of the request the budget is set on.
        amount_eur (Decimal): The budget, in euros.
        set_by (str): The maintainer who set it, as a reference.
        set_at (datetime): When it was set.
        REQUEST_ID_MIN (int): The lowest request number.
        AMOUNT_EUR_MIN (Decimal): The lowest budget, one cent.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_ID_MIN: ClassVar[int] = 1
    AMOUNT_EUR_MIN: ClassVar[Decimal] = Decimal("0.01")

    request_id: int = Field(description="The number of the request the budget is set on.")
    amount_eur: Decimal = Field(description="The budget, in euros.")
    set_by: str = Field(description="The maintainer who set the budget, as a reference.")
    set_at: datetime = Field(description="When the budget was set.")

    ##############
    # Validators #
    ##############

    @field_validator("request_id", mode="before")
    def validate_request_id(cls, value: JsonValue) -> int:
        """Validate ``request_id``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            int: The number, unchanged.

        Raises:
            SEBudgetVersionInvalidRequestId: When it is not a whole number in range.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_ID_MIN:
            raise SEBudgetVersionInvalidRequestId(
                f"Invalid request_id: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.REQUEST_ID_MIN}."
            )
        return value

    @field_validator("amount_eur", mode="before")
    def validate_amount_eur(cls, value: JsonValue) -> Decimal:
        """Validate ``amount_eur``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Decimal: The amount, as a ``Decimal``.

        Raises:
            SEBudgetVersionInvalidAmountEur: When it is not a finite number of at least ``AMOUNT_EUR_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SEBudgetVersionInvalidAmountEur(
                f"Invalid amount_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.AMOUNT_EUR_MIN}."
            )
        try:
            amount = Decimal(str(value).strip())
            if not amount.is_finite() or amount < cls.AMOUNT_EUR_MIN:
                raise ValueError
        except (InvalidOperation, ValueError) as error:
            raise SEBudgetVersionInvalidAmountEur(
                f"Invalid amount_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.AMOUNT_EUR_MIN}."
            ) from error
        return amount

    @field_validator("set_by", mode="before")
    def validate_set_by(cls, value: JsonValue) -> str:
        """Validate ``set_by``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            str: The text, stripped.

        Raises:
            SEBudgetVersionInvalidSetBy: When it is not a non-empty text.
        """
        if not isinstance(value, str) or not value.strip():
            raise SEBudgetVersionInvalidSetBy(
                f"Invalid set_by: {value!r}. "  # noqa: E501
                "Must be a non-empty text."
            )
        return value.strip()

    @field_validator("set_at", mode="before")
    def validate_set_at(cls, value: JsonValue) -> datetime:
        """Validate ``set_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            datetime: The moment, as a ``datetime``.

        Raises:
            SEBudgetVersionInvalidSetAt: When it is not a moment in ISO 8601.
        """
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SEBudgetVersionInvalidSetAt(
                    f"Invalid set_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601."
                ) from error
        if not isinstance(moment, datetime):
            raise SEBudgetVersionInvalidSetAt(
                f"Invalid set_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601."
            )
        return moment

    ############################
    # Publicly Exposed Methods #
    ############################

    @classmethod
    def from_budget(cls, budget: RequestBudget) -> BudgetVersion:
        """Build the version from a stored budget.

        Args:
            budget (RequestBudget): The stored budget.

        Returns:
            BudgetVersion: The version, with ``request`` renamed ``request_id``.
        """
        return cls(request_id=budget.request, amount_eur=budget.amount_eur, set_by=budget.set_by, set_at=budget.set_at)
