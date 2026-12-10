from __future__ import annotations

import json
from datetime import UTC, datetime
from typing import Dict, Optional, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.base.opaque_id import OpaqueId
from erp_models.ids.company_id import CompanyId
from erp_models.ids.record_id import RecordId
from erp_models.records.copy.enums import ReadOutcome
from erp_models.records.copy.exceptions import (
    SECopyReadInvalidCompanyId,
    SECopyReadInvalidOutcome,
    SECopyReadInvalidReadAt,
    SECopyReadInvalidReason,
    SECopyReadInvalidRunId,
    SECopyReadInvalidTool,
    SECopyReadRefusalWithoutReason,
    SEInvalidCopyReadException,
)
from erp_models.records.copy.read import CopyRead


class TestCopyRead:
    def minimal_fields(self) -> Dict[str, JsonValue]:
        return {
            "run_id": "run-1",
            "company_id": "co-1",
            "tool": "copy_logs",
            "outcome": "served",
            "read_at": "2026-12-01T10:00:00+00:00",
        }

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {
            "run_id": "run-1",
            "company_id": "co-1",
            "tool": "copy_write_record",
            "outcome": "refused",
            "read_at": "2026-12-01T10:00:00+00:00",
            "reason": "The copy is read only.",
        }

    def test_a_copy_read_is_a_pydantic_model(self) -> None:
        assert issubclass(CopyRead, BaseModel)

    def test_defaults(self) -> None:
        built = CopyRead.model_validate(self.minimal_fields())
        assert built.outcome is ReadOutcome.SERVED
        assert built.read_at == datetime(2026, 12, 1, 10, tzinfo=UTC)
        assert built.reason is None

    def test_full_valid_construction(self) -> None:
        built = CopyRead.model_validate(self.valid_fields())
        assert (built.run_id, built.company_id) == (RecordId(value="run-1"), CompanyId(value="co-1"))
        assert built.tool == "copy_write_record"
        assert built.outcome is ReadOutcome.REFUSED
        assert built.reason == "The copy is read only."

    def test_the_read_is_frozen(self) -> None:
        built = CopyRead.model_validate(self.minimal_fields())
        with pytest.raises(ValidationError):
            built.tool = "copy_status"

    def test_none_becomes_the_default(self) -> None:
        values = self.minimal_fields()
        values["reason"] = None
        assert CopyRead.model_validate(values).reason is None

    def test_a_tool_is_stripped(self) -> None:
        values = self.minimal_fields()
        values["tool"] = "  copy_status "
        assert CopyRead.model_validate(values).tool == "copy_status"

    def test_a_served_read_may_carry_a_reason(self) -> None:
        values = self.minimal_fields()
        values["reason"] = "Because."
        assert CopyRead.model_validate(values).reason == "Because."

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("run_id", "", SECopyReadInvalidRunId),
            ("run_id", 5, SECopyReadInvalidRunId),
            ("company_id", "  ", SECopyReadInvalidCompanyId),
            ("company_id", 5, SECopyReadInvalidCompanyId),
            ("tool", "", SECopyReadInvalidTool),
            ("tool", "   ", SECopyReadInvalidTool),
            ("tool", None, SECopyReadInvalidTool),
            ("tool", 5, SECopyReadInvalidTool),
            ("outcome", "allowed", SECopyReadInvalidOutcome),
            ("outcome", None, SECopyReadInvalidOutcome),
            ("outcome", 3, SECopyReadInvalidOutcome),
            ("read_at", "yesterday", SECopyReadInvalidReadAt),
            ("read_at", "2026-12-01T10:00:00", SECopyReadInvalidReadAt),
            ("read_at", None, SECopyReadInvalidReadAt),
            ("read_at", 5, SECopyReadInvalidReadAt),
            ("reason", "", SECopyReadInvalidReason),
            ("reason", "   ", SECopyReadInvalidReason),
            ("reason", 5, SECopyReadInvalidReason),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(error):
            CopyRead.model_validate(values)

    @pytest.mark.parametrize("reason", [None, "missing"])
    def test_a_refused_read_without_a_reason_is_refused(self, reason: Optional[str]) -> None:
        values = self.valid_fields()
        if reason is None:
            values["reason"] = None
        else:
            del values["reason"]
        with pytest.raises(SECopyReadRefusalWithoutReason):
            CopyRead.model_validate(values)

    @pytest.mark.parametrize(
        "error",
        [
            SECopyReadInvalidRunId,
            SECopyReadInvalidCompanyId,
            SECopyReadInvalidTool,
            SECopyReadInvalidOutcome,
            SECopyReadInvalidReadAt,
            SECopyReadInvalidReason,
            SECopyReadRefusalWithoutReason,
        ],
    )
    def test_every_error_shares_the_base_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidCopyReadException)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            CopyRead.model_validate(values)

    def test_round_trip(self) -> None:
        built = CopyRead.model_validate(self.valid_fields())
        assert CopyRead.model_validate(built.model_dump()) == built
        assert CopyRead.model_validate(built.model_dump(mode="json")) == built
        assert CopyRead.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
            ("company_id", CompanyId),
        ],
    )
    def test_an_id_is_built_from_a_text_a_record_or_an_instance(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        expected = kind(value=text)
        for given in (text, {"value": text}, expected):
            built = CopyRead.model_validate({**self.valid_fields(), field: given})
            assert getattr(built, field) == expected
            assert type(getattr(built, field)) is kind

    @pytest.mark.parametrize(
        ("field", "kind"),
        [
            ("run_id", RecordId),
            ("company_id", CompanyId),
        ],
    )
    def test_an_id_is_written_as_its_text(self, field: str, kind: Type[OpaqueId]) -> None:
        text = self.sample_ids()[field]
        built = CopyRead.model_validate({**self.valid_fields(), field: text})
        assert built.model_dump()[field] == text
        assert built.model_dump(mode="json")[field] == text
        assert json.loads(built.model_dump_json())[field] == text
        assert CopyRead.model_validate_json(built.model_dump_json()) == built

    @pytest.mark.parametrize(
        ("field", "kind", "error"),
        [
            ("run_id", RecordId, SECopyReadInvalidRunId),
            ("company_id", CompanyId, SECopyReadInvalidCompanyId),
        ],
    )
    def test_an_id_of_another_kind_is_refused_with_the_field_exception(
        self, field: str, kind: Type[OpaqueId], error: Type[Exception]
    ) -> None:
        other = RecordId if kind is CompanyId else CompanyId
        with pytest.raises(error):
            CopyRead.model_validate({**self.valid_fields(), field: other(value=self.sample_ids()[field])})

    def sample_ids(self) -> Dict[str, str]:
        return {"run_id": "run-7", "company_id": "C-7"}
