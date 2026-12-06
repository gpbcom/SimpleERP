from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.schema.responses.spend.budget_status.budget_status import BudgetStatus
from erp_models.schema.responses.spend.budget_status.exceptions import SEBudgetStatusInvalidSpentEur
from erp_models.schema.responses.spend.run_admission.enums import AdmissionDecision
from erp_models.schema.responses.spend.run_admission.exceptions import (
    SEInvalidRunAdmissionException,
    SERunAdmissionInvalidDecision,
    SERunAdmissionInvalidRequest,
    SERunAdmissionInvalidStatus,
    SERunAdmissionInvalidTurnLimit,
    SERunAdmissionInvalidWorkKind,
)
from erp_models.schema.responses.spend.run_admission.run_admission import RunAdmission


class TestRunAdmission:
    def status_fields(self) -> Dict[str, JsonValue]:
        return {"request": 12, "amount_eur": "250.00", "spent_eur": "250.00", "share_pct": "100", "state": "reached"}

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "request": 12,
            "work_kind": "fix",
            "decision": "stopped",
            "turn_limit": 20,
            "status": self.status_fields(),
        }

    def test_defaults(self) -> None:
        fields = self.valid_fields()
        del fields["turn_limit"]
        built = RunAdmission.model_validate(fields)
        assert built.turn_limit is None

    def test_full_valid_construction(self) -> None:
        built = RunAdmission.model_validate(self.valid_fields())
        assert built.request == 12
        assert built.work_kind == "fix"
        assert built.decision is AdmissionDecision.STOPPED
        assert built.turn_limit == 20
        assert built.status == BudgetStatus.model_validate(self.status_fields())

    def test_none_becomes_the_default(self) -> None:
        fields = self.valid_fields()
        fields["turn_limit"] = None
        assert RunAdmission.model_validate(fields).turn_limit is None

    @pytest.mark.parametrize(
        ("field", "error"),
        [
            ("request", SERunAdmissionInvalidRequest),
            ("work_kind", SERunAdmissionInvalidWorkKind),
            ("decision", SERunAdmissionInvalidDecision),
            ("status", SERunAdmissionInvalidStatus),
        ],
    )
    def test_none_is_refused_for_a_required_field(self, field: str, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(error):
            RunAdmission.model_validate(fields)

    @pytest.mark.parametrize("field", ["request", "work_kind", "decision", "status"])
    def test_a_missing_required_field_is_refused(self, field: str) -> None:
        fields = self.valid_fields()
        del fields[field]
        with pytest.raises(ValidationError):
            RunAdmission.model_validate(fields)

    @pytest.mark.parametrize("decision", list(AdmissionDecision))
    def test_every_decision_is_accepted(self, decision: AdmissionDecision) -> None:
        fields = self.valid_fields()
        fields["decision"] = decision.value
        assert RunAdmission.model_validate(fields).decision is decision

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("request", 0, SERunAdmissionInvalidRequest),
            ("request", True, SERunAdmissionInvalidRequest),
            ("request", "12", SERunAdmissionInvalidRequest),
            ("work_kind", "", SERunAdmissionInvalidWorkKind),
            ("work_kind", "two words", SERunAdmissionInvalidWorkKind),
            ("work_kind", "w" * 129, SERunAdmissionInvalidWorkKind),
            ("work_kind", 4, SERunAdmissionInvalidWorkKind),
            ("decision", "denied", SERunAdmissionInvalidDecision),
            ("decision", "", SERunAdmissionInvalidDecision),
            ("decision", 3, SERunAdmissionInvalidDecision),
            ("turn_limit", 0, SERunAdmissionInvalidTurnLimit),
            ("turn_limit", -1, SERunAdmissionInvalidTurnLimit),
            ("turn_limit", True, SERunAdmissionInvalidTurnLimit),
            ("turn_limit", "20", SERunAdmissionInvalidTurnLimit),
            ("turn_limit", 1.5, SERunAdmissionInvalidTurnLimit),
            ("status", "reached", SERunAdmissionInvalidStatus),
            ("status", 3, SERunAdmissionInvalidStatus),
            ("status", [], SERunAdmissionInvalidStatus),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            RunAdmission.model_validate(fields)

    def test_an_invalid_status_raises_the_status_own_exception(self) -> None:
        fields = self.valid_fields()
        fields["status"] = {"request": 12, "spent_eur": "-1"}
        with pytest.raises(SEBudgetStatusInvalidSpentEur):
            RunAdmission.model_validate(fields)

    @pytest.mark.parametrize(
        "error",
        [
            SERunAdmissionInvalidRequest,
            SERunAdmissionInvalidWorkKind,
            SERunAdmissionInvalidDecision,
            SERunAdmissionInvalidTurnLimit,
            SERunAdmissionInvalidStatus,
        ],
    )
    def test_every_field_exception_shares_the_model_base(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidRunAdmissionException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["extra"] = "x"
        with pytest.raises(ValidationError):
            RunAdmission.model_validate(fields)

    def test_it_is_frozen(self) -> None:
        built = RunAdmission.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            built.turn_limit = 9

    def test_round_trip(self) -> None:
        built = RunAdmission.model_validate(self.valid_fields())
        assert RunAdmission.model_validate(built.model_dump()) == built
        assert RunAdmission.model_validate(built.model_dump(mode="json")) == built
        assert RunAdmission.model_validate_json(built.model_dump_json()) == built
