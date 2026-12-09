from __future__ import annotations

from decimal import Decimal
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.responses.spend.cost.exceptions import (
    SEInvalidKindCostException,
    SEKindCostInvalidCostEur,
    SEKindCostInvalidKind,
    SEKindCostInvalidRunCount,
)
from erp_models.schema.responses.spend.cost.kind import KindCost


class TestKindCost:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"kind": "triage", "run_count": 3, "cost_eur": "40.00"}

    def test_defaults(self) -> None:
        line = KindCost.model_validate(self.valid_fields())
        assert (line.kind, line.run_count, line.cost_eur) == ("triage", 3, Decimal("40.00"))

    def test_full_valid_construction(self) -> None:
        line = KindCost(kind="fix", run_count=0, cost_eur=Decimal("0.00"))
        assert (line.kind, line.run_count, line.cost_eur) == ("fix", 0, Decimal("0.00"))

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("kind", SEKindCostInvalidKind),
            ("run_count", SEKindCostInvalidRunCount),
            ("cost_eur", SEKindCostInvalidCostEur),
        ],
    )
    def test_none_becomes_the_default(self, field: str, error: Type[Exception]) -> None:
        """Every field is required, so a None has no default to become and its own exception is raised."""
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            KindCost.model_validate(fields)

    @pytest.mark.parametrize("field", ["kind", "run_count", "cost_eur"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            KindCost.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("kind", "", SEKindCostInvalidKind),
            ("kind", "two words", SEKindCostInvalidKind),
            ("kind", "w" * 129, SEKindCostInvalidKind),
            ("kind", 4, SEKindCostInvalidKind),
            ("run_count", -1, SEKindCostInvalidRunCount),
            ("run_count", True, SEKindCostInvalidRunCount),
            ("run_count", "3", SEKindCostInvalidRunCount),
            ("run_count", 1.5, SEKindCostInvalidRunCount),
            ("cost_eur", -1, SEKindCostInvalidCostEur),
            ("cost_eur", "NaN", SEKindCostInvalidCostEur),
            ("cost_eur", "abc", SEKindCostInvalidCostEur),
            ("cost_eur", "1.234", SEKindCostInvalidCostEur),
            ("cost_eur", True, SEKindCostInvalidCostEur),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            KindCost.model_validate(fields)

    @pytest.mark.parametrize("error", [SEKindCostInvalidKind, SEKindCostInvalidRunCount, SEKindCostInvalidCostEur])
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidKindCostException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["extra"] = "x"
        with pytest.raises(ValidationError):
            KindCost.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        line = KindCost.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            line.run_count = 9

    def test_round_trip(self) -> None:
        line = KindCost.model_validate(self.valid_fields())
        assert KindCost.model_validate(line.model_dump()) == line
        assert KindCost.model_validate(line.model_dump(mode="json")) == line
        assert KindCost.model_validate_json(line.model_dump_json()) == line
