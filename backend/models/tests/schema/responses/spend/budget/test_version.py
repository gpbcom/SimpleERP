from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.spend.budget.request import RequestBudget
from erp_models.schema.responses.spend.budget.exceptions import (
    SEBudgetVersionInvalidAmountEur,
    SEBudgetVersionInvalidRequestId,
    SEBudgetVersionInvalidSetAt,
    SEBudgetVersionInvalidSetBy,
    SEInvalidBudgetVersionException,
)
from erp_models.schema.responses.spend.budget.version import BudgetVersion


class TestBudgetVersion:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "request_id": 12,
            "amount_eur": "250.00",
            "set_by": "alice",
            "set_at": "2026-12-01T10:00:00+00:00",
        }

    def test_defaults(self) -> None:
        version = BudgetVersion.model_validate(self.valid_fields())
        assert version.request_id == 12
        assert version.set_by == "alice"

    def test_full_valid_construction(self) -> None:
        version = BudgetVersion.model_validate(self.valid_fields())
        assert version.amount_eur == Decimal("250.00")
        assert version.set_at == datetime(2026, 12, 1, 10, 0, tzinfo=UTC)

    def test_a_naive_moment_is_accepted(self) -> None:
        fields = self.valid_fields()
        fields["set_at"] = "2026-12-01T10:00:00"
        assert BudgetVersion.model_validate(fields).set_at == datetime(2026, 12, 1, 10, 0)

    def test_an_amount_is_kept_without_rounding(self) -> None:
        fields = self.valid_fields()
        fields["amount_eur"] = " 250.123 "
        assert BudgetVersion.model_validate(fields).amount_eur == Decimal("250.123")

    def test_a_text_is_stripped(self) -> None:
        fields = self.valid_fields()
        fields["set_by"] = "  alice  "
        assert BudgetVersion.model_validate(fields).set_by == "alice"

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("request_id", SEBudgetVersionInvalidRequestId),
            ("amount_eur", SEBudgetVersionInvalidAmountEur),
            ("set_by", SEBudgetVersionInvalidSetBy),
            ("set_at", SEBudgetVersionInvalidSetAt),
        ],
    )
    def test_none_becomes_the_default(self, field: str, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            BudgetVersion.model_validate(fields)

    @pytest.mark.parametrize("field", ["request_id", "amount_eur", "set_by", "set_at"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            BudgetVersion.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request_id", 0, SEBudgetVersionInvalidRequestId),
            ("request_id", True, SEBudgetVersionInvalidRequestId),
            ("request_id", 1.5, SEBudgetVersionInvalidRequestId),
            ("request_id", "12", SEBudgetVersionInvalidRequestId),
            ("amount_eur", 0, SEBudgetVersionInvalidAmountEur),
            ("amount_eur", "0.009", SEBudgetVersionInvalidAmountEur),
            ("amount_eur", "NaN", SEBudgetVersionInvalidAmountEur),
            ("amount_eur", "abc", SEBudgetVersionInvalidAmountEur),
            ("amount_eur", True, SEBudgetVersionInvalidAmountEur),
            ("set_by", "", SEBudgetVersionInvalidSetBy),
            ("set_by", "   ", SEBudgetVersionInvalidSetBy),
            ("set_by", 3, SEBudgetVersionInvalidSetBy),
            ("set_at", "yesterday", SEBudgetVersionInvalidSetAt),
            ("set_at", 3, SEBudgetVersionInvalidSetAt),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            BudgetVersion.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SEBudgetVersionInvalidRequestId,
            SEBudgetVersionInvalidAmountEur,
            SEBudgetVersionInvalidSetBy,
            SEBudgetVersionInvalidSetAt,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidBudgetVersionException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["extra"] = "x"
        with pytest.raises(ValidationError):
            BudgetVersion.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        version = BudgetVersion.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            version.request_id = 9

    def test_round_trip(self) -> None:
        version = BudgetVersion.model_validate(self.valid_fields())
        assert BudgetVersion.model_validate(version.model_dump()) == version
        assert BudgetVersion.model_validate(version.model_dump(mode="json")) == version
        assert BudgetVersion.model_validate_json(version.model_dump_json()) == version

    def test_it_is_built_from_a_budget(self) -> None:
        budget = RequestBudget(
            request=7,
            amount_eur=Decimal("90.50"),
            set_by="bob",
            set_at=datetime(2026, 12, 2, 8, 30, tzinfo=UTC),
        )
        version = BudgetVersion.from_budget(budget)
        assert version.request_id == 7
        assert version.amount_eur == Decimal("90.50")
        assert version.set_by == "bob"
        assert version.set_at == budget.set_at
