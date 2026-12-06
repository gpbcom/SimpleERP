from __future__ import annotations

from decimal import Decimal
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.responses.spend.kind_cost.exceptions import (
    SEInvalidKindCostException,
    SEKindCostInvalidCostEur,
    SEKindCostInvalidRuns,
    SEKindCostInvalidWorkKind,
)
from erp_models.schema.responses.spend.kind_cost.kind_cost import KindCost


class TestKindCost:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"work_kind": "triage", "runs": 3, "cost_eur": "40.00"}

    def test_defaults(self) -> None:
        line = KindCost.model_validate(self.valid_fields())
        assert (line.work_kind, line.runs, line.cost_eur) == ("triage", 3, Decimal("40.00"))

    def test_full_valid_construction(self) -> None:
        line = KindCost(work_kind="fix", runs=0, cost_eur=Decimal("0.00"))
        assert (line.work_kind, line.runs, line.cost_eur) == ("fix", 0, Decimal("0.00"))

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("work_kind", SEKindCostInvalidWorkKind),
            ("runs", SEKindCostInvalidRuns),
            ("cost_eur", SEKindCostInvalidCostEur),
        ],
    )
    def test_none_becomes_the_default(self, field: str, error: Type[Exception]) -> None:
        """Every field is required, so a None has no default to become and its own exception is raised."""
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            KindCost.model_validate(fields)

    @pytest.mark.parametrize("field", ["work_kind", "runs", "cost_eur"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            KindCost.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("work_kind", "", SEKindCostInvalidWorkKind),
            ("work_kind", "two words", SEKindCostInvalidWorkKind),
            ("work_kind", "w" * 129, SEKindCostInvalidWorkKind),
            ("work_kind", 4, SEKindCostInvalidWorkKind),
            ("runs", -1, SEKindCostInvalidRuns),
            ("runs", True, SEKindCostInvalidRuns),
            ("runs", "3", SEKindCostInvalidRuns),
            ("runs", 1.5, SEKindCostInvalidRuns),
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

    @pytest.mark.parametrize("error", [SEKindCostInvalidWorkKind, SEKindCostInvalidRuns, SEKindCostInvalidCostEur])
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
            line.runs = 9

    def test_round_trip(self) -> None:
        line = KindCost.model_validate(self.valid_fields())
        assert KindCost.model_validate(line.model_dump()) == line
        assert KindCost.model_validate(line.model_dump(mode="json")) == line
        assert KindCost.model_validate_json(line.model_dump_json()) == line
