from __future__ import annotations

from decimal import Decimal
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.responses.spend.budget.enums import BudgetState
from erp_models.schema.responses.spend.budget.exceptions import (
    SEBudgetStatusInvalidAmountEur,
    SEBudgetStatusInvalidRequestId,
    SEBudgetStatusInvalidSharePct,
    SEBudgetStatusInvalidSpentEur,
    SEBudgetStatusInvalidState,
    SEBudgetStatusInvalidThresholdsReached,
    SEInvalidBudgetStatusException,
)
from erp_models.schema.responses.spend.budget.status import BudgetStatus


class TestBudgetStatus:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "request_id": 12,
            "amount_eur": "250.00",
            "spent_eur": "214.00",
            "share_pct": "85.6",
            "state": "warned",
            "thresholds_reached": [80],
        }

    def test_defaults(self) -> None:
        status = BudgetStatus.model_validate({"request_id": 12, "spent_eur": "10.00"})
        assert status.request_id == 12
        assert status.amount_eur is None
        assert status.spent_eur == Decimal("10.00")
        assert status.share_pct == Decimal("0")
        assert status.state is BudgetState.WITHIN
        assert status.thresholds_reached == []

    def test_full_valid_construction(self) -> None:
        status = BudgetStatus.model_validate(self.valid_fields())
        assert status.amount_eur == Decimal("250.00")
        assert status.spent_eur == Decimal("214.00")
        assert status.share_pct == Decimal("85.6")
        assert status.state is BudgetState.WARNED
        assert status.thresholds_reached == [80]

    @pytest.mark.parametrize(
        ("field", "default"),
        [
            ("amount_eur", None),
            ("share_pct", Decimal("0")),
            ("state", BudgetState.WITHIN),
            ("thresholds_reached", []),
        ],
    )
    def test_none_becomes_the_default(self, field: str, default: JsonValue) -> None:
        fields = self.valid_fields()
        fields[field] = None
        assert getattr(BudgetStatus.model_validate(fields), field) == default

    @pytest.mark.parametrize(
        ("field", "error"),
        [("request_id", SEBudgetStatusInvalidRequestId), ("spent_eur", SEBudgetStatusInvalidSpentEur)],
    )
    def test_none_is_refused_for_a_required_field(self, field: str, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            BudgetStatus.model_validate(fields)

    @pytest.mark.parametrize("field", ["request_id", "spent_eur"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            BudgetStatus.model_validate(fields)

    @pytest.mark.parametrize("state", list(BudgetState))
    def test_every_state_is_accepted(self, state: BudgetState) -> None:
        fields = self.valid_fields()
        fields["state"] = state.value
        assert BudgetStatus.model_validate(fields).state is state

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request_id", 0, SEBudgetStatusInvalidRequestId),
            ("request_id", True, SEBudgetStatusInvalidRequestId),
            ("request_id", "12", SEBudgetStatusInvalidRequestId),
            ("amount_eur", 0, SEBudgetStatusInvalidAmountEur),
            ("amount_eur", "-1", SEBudgetStatusInvalidAmountEur),
            ("amount_eur", "abc", SEBudgetStatusInvalidAmountEur),
            ("amount_eur", True, SEBudgetStatusInvalidAmountEur),
            ("spent_eur", "-0.01", SEBudgetStatusInvalidSpentEur),
            ("spent_eur", "NaN", SEBudgetStatusInvalidSpentEur),
            ("spent_eur", "abc", SEBudgetStatusInvalidSpentEur),
            ("spent_eur", True, SEBudgetStatusInvalidSpentEur),
            ("share_pct", "-1", SEBudgetStatusInvalidSharePct),
            ("share_pct", "NaN", SEBudgetStatusInvalidSharePct),
            ("share_pct", "abc", SEBudgetStatusInvalidSharePct),
            ("share_pct", True, SEBudgetStatusInvalidSharePct),
            ("state", "over", SEBudgetStatusInvalidState),
            ("state", "", SEBudgetStatusInvalidState),
            ("state", 3, SEBudgetStatusInvalidState),
            ("thresholds_reached", 80, SEBudgetStatusInvalidThresholdsReached),
            ("thresholds_reached", "80", SEBudgetStatusInvalidThresholdsReached),
            ("thresholds_reached", [0], SEBudgetStatusInvalidThresholdsReached),
            ("thresholds_reached", [101], SEBudgetStatusInvalidThresholdsReached),
            ("thresholds_reached", [True], SEBudgetStatusInvalidThresholdsReached),
            ("thresholds_reached", ["80"], SEBudgetStatusInvalidThresholdsReached),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            BudgetStatus.model_validate(fields)

    @pytest.mark.parametrize("value", [True, False])
    def test_a_bool_is_rejected_for_an_amount(self, value: bool) -> None:
        fields = self.valid_fields()
        fields["amount_eur"] = value
        with pytest.raises(SEBudgetStatusInvalidAmountEur):
            BudgetStatus.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SEBudgetStatusInvalidRequestId,
            SEBudgetStatusInvalidAmountEur,
            SEBudgetStatusInvalidSpentEur,
            SEBudgetStatusInvalidSharePct,
            SEBudgetStatusInvalidState,
            SEBudgetStatusInvalidThresholdsReached,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidBudgetStatusException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["extra"] = "x"
        with pytest.raises(ValidationError):
            BudgetStatus.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        status = BudgetStatus.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            status.request_id = 9

    def test_round_trip(self) -> None:
        status = BudgetStatus.model_validate(self.valid_fields())
        assert BudgetStatus.model_validate(status.model_dump()) == status
        assert BudgetStatus.model_validate(status.model_dump(mode="json")) == status
        assert BudgetStatus.model_validate_json(status.model_dump_json()) == status
