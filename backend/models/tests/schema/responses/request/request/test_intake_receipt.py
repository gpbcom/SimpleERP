from __future__ import annotations

import json
from typing import Dict, Type

import pytest
from pydantic import JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.request.enums import RequestState
from erp_models.schema.responses.request.request.exceptions import (
    SEIntakeReceiptInvalidReference,
    SEIntakeReceiptInvalidStatus,
    SEInvalidIntakeReceiptException,
)
from erp_models.schema.responses.request.request.intake_receipt import IntakeReceipt


class TestIntakeReceipt:
    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"reference": "sub-0001", "status": "received"}

    def test_defaults(self) -> None:
        receipt = IntakeReceipt.model_validate(self.valid_fields())
        assert receipt.reference == RecordId(value="sub-0001")
        assert receipt.status == RequestState.RECEIVED

    def test_full_valid_construction(self) -> None:
        receipt = IntakeReceipt(reference="abc-9", status=RequestState.RECEIVED)
        assert receipt.reference == RecordId(value="abc-9")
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

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("reference", RecordId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = IntakeReceipt.model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("reference", RecordId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = IntakeReceipt.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert IntakeReceipt.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("reference", RecordId, SEIntakeReceiptInvalidReference),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            IntakeReceipt.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"reference": "sub-0007"}
