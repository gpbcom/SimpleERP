from __future__ import annotations

# Standard library imports
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import ClassVar, Union

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.records.spend.budget.exceptions import (
    SERequestBudgetInvalidAmountEur,
    SERequestBudgetInvalidRequest,
    SERequestBudgetInvalidSetAt,
    SERequestBudgetInvalidSetBy,
)


class RequestBudget(FrozenErpModel):
    """The budget a maintainer sets on one request, in euros (D398, UC-F25-18).

    Attributes:
        request (int): The number of the request the budget is set on.
        amount_eur (Decimal): The budget, in euros.
        set_by (str): The maintainer who set it, as a reference.
        set_at (datetime): When it was set.
        REQUEST_MIN (int): The lowest request number.
        AMOUNT_EUR_MIN (Decimal): The lowest budget, one cent.
        SET_BY_MAX (int): The longest maintainer reference.
        SET_BY_PATTERN (str): The shape of a maintainer reference.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    REQUEST_MIN: ClassVar[int] = 1
    AMOUNT_EUR_MIN: ClassVar[Decimal] = Decimal("0.01")
    SET_BY_MAX: ClassVar[int] = 128
    SET_BY_PATTERN: ClassVar[str] = r"\S+"

    request: int = Field(description="The number of the request the budget is set on.")
    amount_eur: Decimal = Field(description="The budget, in euros, with at most two decimals.")
    set_by: str = Field(description="The maintainer who set the budget, as a reference.")
    set_at: datetime = Field(description="When the budget was set.")

    ##############
    # Validators #
    ##############

    @field_validator("request", mode="before")
    def validate_request(cls, value: JsonValue) -> JsonValue:
        """Validate ``request``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The number, unchanged.

        Raises:
            SERequestBudgetInvalidRequest: When it is not a whole number of at least ``REQUEST_MIN``.
        """
        if isinstance(value, bool) or not isinstance(value, int) or value < cls.REQUEST_MIN:
            raise SERequestBudgetInvalidRequest(
                f"Invalid request: {value!r}. "  # noqa: E501
                f"Must be a whole number of at least {cls.REQUEST_MIN}."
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
            SERequestBudgetInvalidAmountEur: When it is not a finite number of at least ``AMOUNT_EUR_MIN``
                with at most two decimals.
        """
        if isinstance(value, bool) or not isinstance(value, (int, float, str, Decimal)):
            raise SERequestBudgetInvalidAmountEur(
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
            raise SERequestBudgetInvalidAmountEur(
                f"Invalid amount_eur: {value!r}. "  # noqa: E501
                f"Must be a finite number of at least {cls.AMOUNT_EUR_MIN} with at most two decimals."
            ) from error
        return amount

    @field_validator("set_by", mode="before")
    def validate_set_by(cls, value: JsonValue) -> JsonValue:
        """Validate ``set_by``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            JsonValue: The stripped text.

        Raises:
            SERequestBudgetInvalidSetBy: When it is not a text without space of at most ``SET_BY_MAX`` characters.
        """
        if (
            not isinstance(value, str)
            or len(value.strip()) > cls.SET_BY_MAX
            or re.fullmatch(cls.SET_BY_PATTERN, value.strip()) is None
        ):
            raise SERequestBudgetInvalidSetBy(
                f"Invalid set_by: {value!r}. "  # noqa: E501
                f"Must be a text without space of at most {cls.SET_BY_MAX} characters."
            )
        return value.strip()

    @field_validator("set_at", mode="before")
    def validate_set_at(cls, value: JsonValue) -> datetime:
        """Validate ``set_at``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            datetime: The moment, as a ``datetime`` with its time zone.

        Raises:
            SERequestBudgetInvalidSetAt: When it is not a moment in ISO 8601 with a time zone.
        """
        moment: Union[JsonValue, datetime] = value
        if isinstance(value, str):
            try:
                moment = datetime.fromisoformat(value.strip())
            except ValueError as error:
                raise SERequestBudgetInvalidSetAt(
                    f"Invalid set_at: {value!r}. "  # noqa: E501
                    "Must be a moment in ISO 8601 with a time zone."
                ) from error
        if not isinstance(moment, datetime) or moment.tzinfo is None:
            raise SERequestBudgetInvalidSetAt(
                f"Invalid set_at: {value!r}. "  # noqa: E501
                "Must be a moment in ISO 8601 with a time zone."
            )
        return moment
