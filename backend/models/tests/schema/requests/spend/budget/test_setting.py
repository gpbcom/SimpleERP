from __future__ import annotations

from decimal import Decimal

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.requests.spend.budget.exceptions import (
    SEBudgetSettingInvalidAmountEur,
    SEInvalidBudgetSettingException,
)
from erp_models.schema.requests.spend.budget.setting import BudgetSetting


class TestBudgetSetting:
    def test_defaults(self) -> None:
        assert BudgetSetting.model_fields["amount_eur"].is_required()

    def test_full_valid_construction(self) -> None:
        built = BudgetSetting.model_validate({"amount_eur": 12})
        assert built.amount_eur == Decimal("12")
        assert isinstance(built.amount_eur, Decimal)

    @pytest.mark.parametrize(
        ("value", "expected"),
        [(12, Decimal("12")), ("12.50", Decimal("12.50")), (" 7 ", Decimal("7"))],
    )
    def test_an_int_or_a_text_is_parsed_as_a_decimal(self, value: JsonValue, expected: Decimal) -> None:
        built = BudgetSetting.model_validate({"amount_eur": value})
        assert built.amount_eur == expected
        assert isinstance(built.amount_eur, Decimal)

    def test_none_is_refused_as_there_is_no_default(self) -> None:
        with pytest.raises(SEBudgetSettingInvalidAmountEur):
            BudgetSetting.model_validate({"amount_eur": None})

    @pytest.mark.parametrize("value", [True, 1.5, "abc", None, [1]])
    def test_rejects_bad_values(self, value: JsonValue) -> None:
        with pytest.raises(SEBudgetSettingInvalidAmountEur):
            BudgetSetting.model_validate({"amount_eur": value})

    def test_the_field_error_shares_the_base_exception(self) -> None:
        assert issubclass(SEBudgetSettingInvalidAmountEur, SEInvalidBudgetSettingException)
        assert issubclass(SEInvalidBudgetSettingException, Exception)

    def test_rejects_unknown_keys(self) -> None:
        with pytest.raises(ValidationError):
            BudgetSetting.model_validate({"amount_eur": 12, "other": 1})

    def test_round_trip(self) -> None:
        built = BudgetSetting.model_validate({"amount_eur": "12.50"})
        assert BudgetSetting.model_validate(built.model_dump()) == built
        assert BudgetSetting.model_validate_json(built.model_dump_json()) == built
