from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.records.request.enums import RequestState
from erp_models.schema.responses.request.intake_receipt.exceptions import (
    SEIntakeReceiptInvalidReference,
    SEIntakeReceiptInvalidStatus,
    SEInvalidIntakeReceiptException,
)
from erp_models.schema.responses.request.intake_receipt.intake_receipt import IntakeReceipt


class TestIntakeReceipt:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"reference": "sub-0001", "status": "received"}

    def test_defaults(self) -> None:
        receipt = IntakeReceipt.model_validate(self.valid_fields())
        assert receipt.reference == "sub-0001"
        assert receipt.status == RequestState.RECEIVED

    def test_full_valid_construction(self) -> None:
        receipt = IntakeReceipt(reference="abc-9", status=RequestState.RECEIVED)
        assert receipt.reference == "abc-9"
        assert receipt.status is RequestState.RECEIVED

    def test_the_receipt_is_frozen(self) -> None:
        receipt = IntakeReceipt.model_validate(self.valid_fields())
        with pytest.raises(ValidationError):
            receipt.reference = "other"

    @pytest.mark.parametrize("field", ["reference", "status"])
    def test_none_is_refused_because_no_field_has_a_default(self, field: str) -> None:
        fields = self.valid_fields()
        fields[field] = None
        with pytest.raises(SEInvalidIntakeReceiptException):
            IntakeReceipt.model_validate(fields)

    @pytest.mark.parametrize(
        ("field", "value", "error"),
        [
            ("reference", "", SEIntakeReceiptInvalidReference),
            ("reference", "   ", SEIntakeReceiptInvalidReference),
            ("reference", 12, SEIntakeReceiptInvalidReference),
            ("reference", True, SEIntakeReceiptInvalidReference),
            ("status", "studied", SEIntakeReceiptInvalidStatus),
            ("status", "planned", SEIntakeReceiptInvalidStatus),
            ("status", "shipped", SEIntakeReceiptInvalidStatus),
            ("status", "declined", SEIntakeReceiptInvalidStatus),
            ("status", RequestState.SHIPPED, SEIntakeReceiptInvalidStatus),
            ("status", "unknown", SEIntakeReceiptInvalidStatus),
            ("status", 1, SEIntakeReceiptInvalidStatus),
            ("status", False, SEIntakeReceiptInvalidStatus),
        ],
    )
    def test_rejects_bad_values(self, field: str, value: JsonValue, error: Type[Exception]) -> None:
        fields = self.valid_fields()
        fields[field] = value
        with pytest.raises(error):
            IntakeReceipt.model_validate(fields)

    @pytest.mark.parametrize("error", [SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus])
    def test_each_field_exception_is_a_model_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidIntakeReceiptException)

    def test_rejects_unknown_keys(self) -> None:
        fields = self.valid_fields()
        fields["eta"] = "tomorrow"
        with pytest.raises(ValidationError):
            IntakeReceipt.model_validate(fields)

    def test_round_trip(self) -> None:
        receipt = IntakeReceipt.model_validate(self.valid_fields())
        dumped = receipt.model_dump(mode="json")
        assert dumped["status"] == "received"
        assert IntakeReceipt.model_validate(dumped) == receipt
