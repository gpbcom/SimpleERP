from __future__ import annotations

# Standard library imports
from decimal import Decimal, InvalidOperation

# Third-party imports
from pydantic import ConfigDict, Field, JsonValue, field_validator

# First-party imports
from erp_models.base.frozen_erp_model import FrozenErpModel
from erp_models.schema.requests.spend.budget.exceptions import SEBudgetSettingInvalidAmountEur


class BudgetSetting(FrozenErpModel):
    """The body of the request to set the monthly budget.

    Attributes:
        model_config (ConfigDict): Unknown keys are refused, defaults are validated and the body is frozen.
        amount_eur (Decimal): The monthly budget, in euros.
    """

    model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)

    amount_eur: Decimal = Field(description="The monthly budget, in euros.")

    @field_validator("amount_eur", mode="before")
    def validate_amount_eur(cls, value: JsonValue) -> Decimal:
        """Validate ``amount_eur``.

        Args:
            value (JsonValue): The raw input.

        Returns:
            Decimal: The amount.

        Raises:
            SEBudgetSettingInvalidAmountEur: When it is not an integer or a text holding a decimal number.
        """
        if isinstance(value, bool) or not isinstance(value, (int, str, Decimal)):
            raise SEBudgetSettingInvalidAmountEur(
                f"Invalid amount_eur: {value!r}. "  # noqa: E501
                "Must be an integer, a decimal or a text holding a decimal number."
            )
        try:
            return Decimal(value.strip() if isinstance(value, str) else value)
        except InvalidOperation as error:
            raise SEBudgetSettingInvalidAmountEur(
                f"Invalid amount_eur: {value!r}. "  # noqa: E501
                "Must be an integer, a decimal or a text holding a decimal number."
            ) from error
