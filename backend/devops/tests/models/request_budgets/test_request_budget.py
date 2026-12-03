from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.request_budgets.exceptions.request_budget_exceptions import (
    SEInvalidRequestBudgetException,
    SERequestBudgetInvalidAmountEur,
    SERequestBudgetInvalidRequest,
    SERequestBudgetInvalidSetAt,
    SERequestBudgetInvalidSetBy,
)
from erp_devops.models.request_budgets.request_budget import RequestBudget


class TestRequestBudget:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "request": 12,
            "amount_eur": "250.00",
            "set_by": "maintainer-1",
            "set_at": "2026-11-03T09:30:00+00:00",
        }

    def test_defaults(self) -> None:
        budget = RequestBudget.model_validate(self.valid_fields())
        assert budget.request == 12
        assert budget.amount_eur == Decimal("250.00")
        assert budget.set_by == "maintainer-1"
        assert budget.set_at == datetime(2026, 11, 3, 9, 30, tzinfo=UTC)

    def test_full_valid_construction(self) -> None:
        budget = RequestBudget(
            request=3,
            amount_eur=Decimal("0.01"),
            set_by="hosting-engineer",
            set_at=datetime(2026, 12, 1, 10, 0, tzinfo=UTC),
        )
        assert (budget.request, budget.amount_eur, budget.set_by) == (3, Decimal("0.01"), "hosting-engineer")

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("request", SERequestBudgetInvalidRequest),
            ("amount_eur", SERequestBudgetInvalidAmountEur),
            ("set_by", SERequestBudgetInvalidSetBy),
            ("set_at", SERequestBudgetInvalidSetAt),
        ],
    )
    def test_none_becomes_the_default(self, field: str, error: Type[Exception]) -> None:
        """Every field is required, so a None has no default to become and its own exception is raised."""
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            RequestBudget.model_validate(fields)

    @pytest.mark.parametrize("field", ["request", "amount_eur", "set_by", "set_at"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RequestBudget.model_validate(fields)

    @pytest.mark.parametrize("value", ["250", 250, 250.5, Decimal("0.01")])
    def test_an_amount_is_accepted_as_a_number_or_a_numeric_string(self, value: JsonValue) -> None:
        fields = self.valid_fields()
        fields["amount_eur"] = value
        assert RequestBudget.model_validate(fields).amount_eur == Decimal(str(value))

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request", 0, SERequestBudgetInvalidRequest),
            ("request", -1, SERequestBudgetInvalidRequest),
            ("request", True, SERequestBudgetInvalidRequest),
            ("request", "12", SERequestBudgetInvalidRequest),
            ("amount_eur", 0, SERequestBudgetInvalidAmountEur),
            ("amount_eur", "0.00", SERequestBudgetInvalidAmountEur),
            ("amount_eur", "-1", SERequestBudgetInvalidAmountEur),
            ("amount_eur", "NaN", SERequestBudgetInvalidAmountEur),
            ("amount_eur", float("nan"), SERequestBudgetInvalidAmountEur),
            ("amount_eur", "abc", SERequestBudgetInvalidAmountEur),
            ("amount_eur", "1.234", SERequestBudgetInvalidAmountEur),
            ("set_by", "", SERequestBudgetInvalidSetBy),
            ("set_by", "Jane Doe", SERequestBudgetInvalidSetBy),
            ("set_by", "u" * 129, SERequestBudgetInvalidSetBy),
            ("set_by", 4, SERequestBudgetInvalidSetBy),
            ("set_at", "yesterday", SERequestBudgetInvalidSetAt),
            ("set_at", "2026-11-03T09:30:00", SERequestBudgetInvalidSetAt),
            ("set_at", 5, SERequestBudgetInvalidSetAt),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RequestBudget.model_validate(fields)

    @pytest.mark.parametrize("value", [True, False])
    def test_a_bool_is_rejected_for_an_amount(self, value: bool) -> None:
        fields = self.valid_fields()
        fields["amount_eur"] = value
        with pytest.raises(SERequestBudgetInvalidAmountEur):
            RequestBudget.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SERequestBudgetInvalidRequest,
            SERequestBudgetInvalidAmountEur,
            SERequestBudgetInvalidSetBy,
            SERequestBudgetInvalidSetAt,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestBudgetException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["extra"] = "x"
        with pytest.raises(ValidationError):
            RequestBudget.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        budget = RequestBudget.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            budget.request = 9

    def test_round_trip(self) -> None:
        budget = RequestBudget.model_validate(self.valid_fields())
        assert RequestBudget.model_validate(budget.model_dump()) == budget
        assert RequestBudget.model_validate(budget.model_dump(mode="json")) == budget
        assert RequestBudget.model_validate_json(budget.model_dump_json()) == budget
