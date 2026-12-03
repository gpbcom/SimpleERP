from __future__ import annotations

from decimal import Decimal
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_devops.models.run_costs.exceptions.run_cost_exceptions import (
    SEInvalidRunCostException,
    SERunCostInvalidCostEur,
    SERunCostInvalidRequest,
    SERunCostInvalidRunId,
    SERunCostInvalidTurns,
    SERunCostInvalidWorkKind,
)
from erp_devops.models.run_costs.run_cost import RunCost


class TestRunCost:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "run_id": "run-2026-11-03-0001",
            "request": 12,
            "work_kind": "triage",
            "cost_eur": "12.50",
            "turns": 7,
        }

    def test_defaults(self) -> None:
        run = RunCost.model_validate(self.valid_fields())
        assert run.run_id == "run-2026-11-03-0001"
        assert run.request == 12
        assert run.work_kind == "triage"
        assert run.cost_eur == Decimal("12.50")
        assert run.turns == 7

    def test_full_valid_construction(self) -> None:
        run = RunCost(run_id="run-9", request=3, work_kind="fix", cost_eur=Decimal("0.00"), turns=0)
        assert (run.run_id, run.request, run.work_kind, run.turns) == ("run-9", 3, "fix", 0)
        assert run.cost_eur == Decimal("0.00")

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("run_id", SERunCostInvalidRunId),
            ("request", SERunCostInvalidRequest),
            ("work_kind", SERunCostInvalidWorkKind),
            ("cost_eur", SERunCostInvalidCostEur),
            ("turns", SERunCostInvalidTurns),
        ],
    )
    def test_none_becomes_the_default(self, field: str, error: Type[Exception]) -> None:
        """Every field is required, so a None has no default to become and its own exception is raised."""
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            RunCost.model_validate(fields)

    @pytest.mark.parametrize("field", ["run_id", "request", "work_kind", "cost_eur", "turns"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RunCost.model_validate(fields)

    @pytest.mark.parametrize("value", ["12.5", 12, 12.5, Decimal("12.50"), "0"])
    def test_a_cost_is_accepted_as_a_number_or_a_numeric_string(self, value: JsonValue) -> None:
        fields = self.valid_fields()
        fields["cost_eur"] = value
        assert RunCost.model_validate(fields).cost_eur == Decimal(str(value))

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("run_id", "", SERunCostInvalidRunId),
            ("run_id", "run 1", SERunCostInvalidRunId),
            ("run_id", "r" * 129, SERunCostInvalidRunId),
            ("run_id", 4, SERunCostInvalidRunId),
            ("request", 0, SERunCostInvalidRequest),
            ("request", -1, SERunCostInvalidRequest),
            ("request", True, SERunCostInvalidRequest),
            ("request", "12", SERunCostInvalidRequest),
            ("work_kind", "", SERunCostInvalidWorkKind),
            ("work_kind", "two words", SERunCostInvalidWorkKind),
            ("work_kind", "w" * 129, SERunCostInvalidWorkKind),
            ("work_kind", 4, SERunCostInvalidWorkKind),
            ("cost_eur", -0.01, SERunCostInvalidCostEur),
            ("cost_eur", "-1", SERunCostInvalidCostEur),
            ("cost_eur", "NaN", SERunCostInvalidCostEur),
            ("cost_eur", float("nan"), SERunCostInvalidCostEur),
            ("cost_eur", "abc", SERunCostInvalidCostEur),
            ("cost_eur", "1.234", SERunCostInvalidCostEur),
            ("cost_eur", True, SERunCostInvalidCostEur),
            ("cost_eur", False, SERunCostInvalidCostEur),
            ("turns", -1, SERunCostInvalidTurns),
            ("turns", True, SERunCostInvalidTurns),
            ("turns", "4", SERunCostInvalidTurns),
            ("turns", 1.5, SERunCostInvalidTurns),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RunCost.model_validate(fields)

    def test_a_negative_cost_is_refused(self) -> None:
        fields = self.valid_fields()
        fields["cost_eur"] = "-0.01"
        with pytest.raises(SERunCostInvalidCostEur):
            RunCost.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SERunCostInvalidRunId,
            SERunCostInvalidRequest,
            SERunCostInvalidWorkKind,
            SERunCostInvalidCostEur,
            SERunCostInvalidTurns,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRunCostException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["content"] = "free text"
        with pytest.raises(ValidationError):
            RunCost.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        run = RunCost.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            run.turns = 9

    def test_round_trip(self) -> None:
        run = RunCost.model_validate(self.valid_fields())
        assert RunCost.model_validate(run.model_dump()) == run
        assert RunCost.model_validate(run.model_dump(mode="json")) == run
        assert RunCost.model_validate_json(run.model_dump_json()) == run
