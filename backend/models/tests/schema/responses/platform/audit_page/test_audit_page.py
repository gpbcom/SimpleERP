from __future__ import annotations

from typing import Dict, Type

import pytest
from pydantic import BaseModel, JsonValue, ValidationError

from erp_models.records.platform.audit_entry.audit_entry import AuditEntry
from erp_models.schema.responses.platform.audit_page.audit_page import AuditPage
from erp_models.schema.responses.platform.audit_page.exceptions import (
    SEAuditPageInvalidEntries,
    SEAuditPageInvalidLimit,
    SEAuditPageInvalidOffset,
    SEAuditPageInvalidTotal,
    SEInvalidAuditPageException,
)


class TestAuditPage:
    def entry_fields(self) -> Dict[str, JsonValue]:
        return {
            "entry_id": "0123456789abcdef0123456789abcdef",
            "at": "2026-12-01T10:00:00+00:00",
            "kind": "read",
            "run_id": "run-1",
            "subject": "issue/5",
        }

    def valid_fields(self) -> Dict[str, JsonValue]:
        return {"entries": [self.entry_fields()], "total": 51, "offset": 50, "limit": 25}

    def test_an_audit_page_is_a_pydantic_model(self) -> None:
        assert issubclass(AuditPage, BaseModel)

    def test_defaults(self) -> None:
        built = AuditPage.model_validate({})
        assert built.entries == []
        assert (built.total, built.offset, built.limit) == (0, 0, 50)

    def test_full_valid_construction(self) -> None:
        built = AuditPage.model_validate(self.valid_fields())
        assert built.entries == [AuditEntry.model_validate(self.entry_fields())]
        assert (built.total, built.offset, built.limit) == (51, 50, 25)

    def test_the_page_is_frozen(self) -> None:
        built = AuditPage.model_validate({})
        with pytest.raises(ValidationError):
            built.total = 3

    @pytest.mark.parametrize(("name", "default"), [("entries", []), ("total", 0), ("offset", 0), ("limit", 50)])
    def test_none_becomes_the_default(self, name: str, default: JsonValue) -> None:
        values = self.valid_fields()
        values[name] = None
        assert getattr(AuditPage.model_validate(values), name) == default

    @pytest.mark.parametrize(
        ("name", "value", "error"),
        [
            ("entries", "read", SEAuditPageInvalidEntries),
            ("entries", {}, SEAuditPageInvalidEntries),
            ("entries", [3], SEAuditPageInvalidEntries),
            ("total", -1, SEAuditPageInvalidTotal),
            ("total", True, SEAuditPageInvalidTotal),
            ("total", "3", SEAuditPageInvalidTotal),
            ("total", 1.5, SEAuditPageInvalidTotal),
            ("offset", -1, SEAuditPageInvalidOffset),
            ("offset", False, SEAuditPageInvalidOffset),
            ("offset", "0", SEAuditPageInvalidOffset),
            ("limit", 0, SEAuditPageInvalidLimit),
            ("limit", -5, SEAuditPageInvalidLimit),
            ("limit", True, SEAuditPageInvalidLimit),
            ("limit", "50", SEAuditPageInvalidLimit),
        ],
    )
    def test_rejects_bad_values(self, name: str, value: JsonValue, error: Type[Exception]) -> None:
        values = self.valid_fields()
        values[name] = value
        with pytest.raises(error):
            AuditPage.model_validate(values)

    @pytest.mark.parametrize(
        "error",
        [SEAuditPageInvalidEntries, SEAuditPageInvalidTotal, SEAuditPageInvalidOffset, SEAuditPageInvalidLimit],
    )
    def test_every_field_error_shares_the_base_exception(self, error: Type[Exception]) -> None:
        assert issubclass(error, SEInvalidAuditPageException)

    def test_rejects_unknown_keys(self) -> None:
        values = self.valid_fields()
        values["extra"] = "x"
        with pytest.raises(ValidationError):
            AuditPage.model_validate(values)

    def test_round_trip(self) -> None:
        built = AuditPage.model_validate(self.valid_fields())
        assert AuditPage.model_validate(built.model_dump()) == built
        assert AuditPage.model_validate(built.model_dump(mode="json")) == built
        assert AuditPage.model_validate_json(built.model_dump_json()) == built
