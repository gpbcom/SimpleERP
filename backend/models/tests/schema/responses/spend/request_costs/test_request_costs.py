from __future__ import annotations

from decimal import Decimal
from typing import Dict, List, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.spend.run_cost.run_cost import RunCost
from erp_models.schema.responses.spend.kind_cost.kind_cost import KindCost
from erp_models.schema.responses.spend.request_costs.exceptions import (
    SEInvalidRequestCostsException,
    SERequestCostsInvalidKinds,
    SERequestCostsInvalidRequest,
    SERequestCostsInvalidRuns,
    SERequestCostsInvalidTotalEur,
    SERequestCostsTotalMismatch,
)
from erp_models.schema.responses.spend.request_costs.request_costs import RequestCosts


class TestRequestCosts:
    def run_fields(self, run_id: str, work_kind: str, cost_eur: str) -> Dict[str, JsonValue]:
        return {"run_id": run_id, "request": 12, "work_kind": work_kind, "cost_eur": cost_eur, "turns": 5}

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "request": 12,
            "total_eur": "50.00",
            "kinds": [{"work_kind": "triage", "runs": 2, "cost_eur": "50.00"}],
            "runs": [self.run_fields("run-1", "triage", "20.00"), self.run_fields("run-2", "triage", "30.00")],
        }

    def november_fields(self) -> Dict[str, JsonValue]:
        """The example of UC-F25-18: 214.00 EUR for a request, read per kind of work."""
        return {
            "request": 12,
            "total_eur": "214.00",
            "kinds": [
                {"work_kind": "triage", "runs": 2, "cost_eur": "40.00"},
                {"work_kind": "fix", "runs": 2, "cost_eur": "120.00"},
                {"work_kind": "review", "runs": 1, "cost_eur": "54.00"},
            ],
            "runs": [
                self.run_fields("run-1", "triage", "15.00"),
                self.run_fields("run-2", "triage", "25.00"),
                self.run_fields("run-3", "fix", "70.00"),
                self.run_fields("run-4", "fix", "50.00"),
                self.run_fields("run-5", "review", "54.00"),
            ],
        }

    def test_defaults(self) -> None:
        costs = RequestCosts.model_validate({"request": 12, "total_eur": "0.00"})
        assert costs.request == 12
        assert costs.total_eur == Decimal("0.00")
        assert costs.kinds == []
        assert costs.runs == []

    def test_full_valid_construction(self) -> None:
        costs = RequestCosts(
            request=12,
            total_eur=Decimal("50.00"),
            kinds=[KindCost(work_kind="triage", runs=1, cost_eur=Decimal("50.00"))],
            runs=[RunCost(run_id="run-1", request=12, work_kind="triage", cost_eur=Decimal("50.00"), turns=3)],
        )
        assert costs.kinds[0].work_kind == "triage"
        assert costs.runs[0].run_id == "run-1"

    @pytest.mark.parametrize("field", ["kinds", "runs"])
    def test_none_becomes_the_default(self, field: str) -> None:
        fields: Dict[str, JsonValue] = {"request": 12, "total_eur": "0.00", field: None}
        assert getattr(RequestCosts.model_validate(fields), field) == []

    @pytest.mark.parametrize(
        ("field", "error"),
        [("request", SERequestCostsInvalidRequest), ("total_eur", SERequestCostsInvalidTotalEur)],
    )
    def test_none_is_refused_for_a_required_field(self, field: str, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            RequestCosts.model_validate(fields)

    @pytest.mark.parametrize("field", ["request", "total_eur"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RequestCosts.model_validate(fields)

    def test_kinds_and_runs_are_validated_from_dictionaries(self) -> None:
        costs = RequestCosts.model_validate(self.valid_fields())
        assert costs.kinds == [KindCost(work_kind="triage", runs=2, cost_eur=Decimal("50.00"))]
        assert [run.run_id for run in costs.runs] == ["run-1", "run-2"]

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request", 0, SERequestCostsInvalidRequest),
            ("request", -1, SERequestCostsInvalidRequest),
            ("request", True, SERequestCostsInvalidRequest),
            ("request", "12", SERequestCostsInvalidRequest),
            ("total_eur", "-1", SERequestCostsInvalidTotalEur),
            ("total_eur", "NaN", SERequestCostsInvalidTotalEur),
            ("total_eur", "abc", SERequestCostsInvalidTotalEur),
            ("total_eur", "1.234", SERequestCostsInvalidTotalEur),
            ("total_eur", True, SERequestCostsInvalidTotalEur),
            ("kinds", "triage", SERequestCostsInvalidKinds),
            ("kinds", {}, SERequestCostsInvalidKinds),
            ("kinds", [3], SERequestCostsInvalidKinds),
            ("runs", "run-1", SERequestCostsInvalidRuns),
            ("runs", {}, SERequestCostsInvalidRuns),
            ("runs", [3], SERequestCostsInvalidRuns),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RequestCosts.model_validate(fields)

    @pytest.mark.parametrize("total", ["49.99", "50.01", "0.00", "100.00"])
    def test_a_total_that_differs_from_the_sum_of_the_runs_is_refused(self, total: str) -> None:
        fields = self.valid_fields()
        fields["total_eur"] = total
        with pytest.raises(SERequestCostsTotalMismatch):
            RequestCosts.model_validate(fields)

    def test_a_total_equal_to_the_sum_of_the_runs_is_accepted(self) -> None:
        assert RequestCosts.model_validate(self.valid_fields()).total_eur == Decimal("50.00")

    def test_the_example_of_uc_f25_18_holds_214_eur_split_per_kind(self) -> None:
        costs = RequestCosts.model_validate(self.november_fields())
        assert costs.total_eur == Decimal("214.00")
        per_kind = {line.work_kind: line.cost_eur for line in costs.kinds}
        assert per_kind == {"triage": Decimal("40.00"), "fix": Decimal("120.00"), "review": Decimal("54.00")}
        assert sum(per_kind.values()) == costs.total_eur
        assert sum(run.cost_eur for run in costs.runs) == Decimal("214.00")

    def test_the_example_of_uc_f25_18_is_refused_when_a_run_is_missing(self) -> None:
        fields = self.november_fields()
        runs: List[JsonValue] = [
            self.run_fields("run-1", "triage", "15.00"),
            self.run_fields("run-2", "triage", "25.00"),
            self.run_fields("run-3", "fix", "70.00"),
            self.run_fields("run-4", "fix", "50.00"),
        ]
        fields["runs"] = runs
        with pytest.raises(SERequestCostsTotalMismatch):
            RequestCosts.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SERequestCostsInvalidRequest,
            SERequestCostsInvalidTotalEur,
            SERequestCostsInvalidKinds,
            SERequestCostsInvalidRuns,
            SERequestCostsTotalMismatch,
        ],
    )
    def test_every_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRequestCostsException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["extra"] = "x"
        with pytest.raises(ValidationError):
            RequestCosts.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        costs = RequestCosts.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            costs.request = 9

    def test_round_trip(self) -> None:
        costs = RequestCosts.model_validate(self.november_fields())
        assert RequestCosts.model_validate(costs.model_dump()) == costs
        assert RequestCosts.model_validate(costs.model_dump(mode="json")) == costs
        assert RequestCosts.model_validate_json(costs.model_dump_json()) == costs
