from __future__ import annotations

import json
from decimal import Decimal
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.spend.cost.exceptions import (
    SEInvalidRunCostException,
    SERunCostInvalidCostEur,
    SERunCostInvalidKind,
    SERunCostInvalidRequestId,
    SERunCostInvalidRunId,
    SERunCostInvalidTurns,
)
from erp_models.records.spend.cost.run import RunCost


class TestRunCost:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "run_id": "run-2026-11-03-0001",
            "request_id": 12,
            "kind": "triage",
            "cost_eur": "12.50",
            "turns": 7,
        }

    def test_defaults(self) -> None:
        run = RunCost.model_validate(self.valid_fields())
        assert run.run_id == RecordId(value="run-2026-11-03-0001")
        assert run.request_id == 12
        assert run.kind == "triage"
        assert run.cost_eur == Decimal("12.50")
        assert run.turns == 7

    def test_full_valid_construction(self) -> None:
        run = RunCost(run_id="run-9", request_id=3, kind="fix", cost_eur=Decimal("0.00"), turns=0)
        assert (str(run.run_id), run.request_id, run.kind, run.turns) == ("run-9", 3, "fix", 0)
        assert run.cost_eur == Decimal("0.00")

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("run_id", SERunCostInvalidRunId),
            ("request_id", SERunCostInvalidRequestId),
            ("kind", SERunCostInvalidKind),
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

    @pytest.mark.parametrize("field", ["run_id", "request_id", "kind", "cost_eur", "turns"])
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
            ("request_id", 0, SERunCostInvalidRequestId),
            ("request_id", -1, SERunCostInvalidRequestId),
            ("request_id", True, SERunCostInvalidRequestId),
            ("request_id", "12", SERunCostInvalidRequestId),
            ("kind", "", SERunCostInvalidKind),
            ("kind", "two words", SERunCostInvalidKind),
            ("kind", "w" * 129, SERunCostInvalidKind),
            ("kind", 4, SERunCostInvalidKind),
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
            SERunCostInvalidRequestId,
            SERunCostInvalidKind,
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

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = RunCost.model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = RunCost.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert RunCost.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("run_id", RecordId, SERunCostInvalidRunId),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            RunCost.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"run_id": "run-7"}
